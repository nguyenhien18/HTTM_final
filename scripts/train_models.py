"""Train on real datasets, retain split indices and evaluate only after selection."""
import sqlite3
import sys, json, hashlib, copy, platform, warnings
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import pandas as pd
import sklearn
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier, MLPRegressor
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix, mean_absolute_error, mean_squared_error, r2_score
from app.settings import DATA, ARTIFACTS, RESULTS
from app.models import CLASS_FIELDS, REG_FIELDS, Predictor

warnings.filterwarnings('ignore', category=UserWarning)
ARTIFACTS.mkdir(exist_ok=True); RESULTS.mkdir(exist_ok=True)
def write(p, v): p.write_text(json.dumps(v, ensure_ascii=False, indent=2), encoding='utf-8')

def split(n, y, seed, classification):
    ix = np.arange(n)
    tr, rem = train_test_split(ix, test_size=.3, random_state=seed, stratify=y if classification else None)
    va, te = train_test_split(rem, test_size=.5, random_state=seed, stratify=y[rem] if classification else None)
    return tr, va, te

def metrics(y, score, threshold=.5):
    pred = score >= threshold
    return {'accuracy': float(accuracy_score(y,pred)), 'precision': float(precision_score(y,pred,zero_division=0)),
            'recall': float(recall_score(y,pred,zero_division=0)), 'f1': float(f1_score(y,pred,zero_division=0)),
            'auc': float(roc_auc_score(y,score)), 'confusion': confusion_matrix(y,pred).tolist()}

def train(task, X, y, fields, seed):
    cl = task == 'classifier'; tr,va,te = split(len(y),y,seed,cl)
    scaler = StandardScaler().fit(X[tr]); z = scaler.transform(X)
    ym,ys = (0.,1.) if cl else (float(y[tr].mean()),float(y[tr].std()))
    yt=(y-ym)/ys
    cls=MLPClassifier if cl else MLPRegressor
    net=cls(hidden_layer_sizes=(32,16),activation='relu',solver='adam',learning_rate_init=.003,
            alpha=.001,batch_size=32,random_state=seed,max_iter=1,shuffle=True)
    best=-np.inf; patience=0; hist=[]
    for epoch in range(1,601):
        if cl:net.partial_fit(z[tr],yt[tr],classes=[0,1])
        else:net.partial_fit(z[tr],yt[tr])
        pv=net.predict_proba(z[va])[:,1] if cl else net.predict(z[va])
        v=float(roc_auc_score(y[va],pv)) if cl else -float(mean_squared_error(yt[va],pv))
        hist.append({'epoch':epoch,'train_loss':float(net.loss_),'validation_metric':v})
        if v>best+1e-7:
            best=v; state=copy.deepcopy(net); best_epoch=epoch;patience=0
        else:patience+=1
        if patience>=50:break
    net=state
    if cl:
        pv=net.predict_proba(z[va])[:,1]
        grid=np.arange(.1,.901,.025)
        # F1 selected only on validation; tie nearest 0.5.
        threshold=float(max(grid,key=lambda t:(f1_score(y[va],pv>=t),-abs(t-.5))))
        scores=net.predict_proba(z[te])[:,1];m=metrics(y[te],scores,threshold)
        bases={}
        for name,base in [('LogisticRegression',LogisticRegression(max_iter=2000,random_state=seed)),
                          ('RandomForest',RandomForestClassifier(n_estimators=150,random_state=seed))]:
            base.fit(z[tr],y[tr]);bv=base.predict_proba(z[va])[:,1]
            bt=float(max(grid,key=lambda t:(f1_score(y[va],bv>=t),-abs(t-.5))))
            bases[name]={'threshold':bt,**metrics(y[te],base.predict_proba(z[te])[:,1],bt)}
        majority=int(np.mean(y[tr])>=.5);p=np.full(len(te),majority)
        bases['Majority']={'accuracy':float(accuracy_score(y[te],p)),'f1':float(f1_score(y[te],p,zero_division=0))}
    else:
        threshold=None;scores=net.predict(z[te])*ys+ym
        def rm(y,p):return {'mae':float(mean_absolute_error(y,p)),'rmse':float(np.sqrt(mean_squared_error(y,p))),'r2':float(r2_score(y,p))}
        m=rm(y[te],scores);base=Ridge(alpha=10).fit(z[tr],y[tr])
        bases={'Ridge':rm(y[te],base.predict(z[te])),'Mean':rm(y[te],np.full(len(te),ym))}
    out={'seed':seed,'train_n':len(tr),'validation_n':len(va),'test_n':len(te),
         'best_epoch':best_epoch,'epochs_run':epoch,'threshold':threshold,'mlp':m,'baselines':bases}
    if seed==42:
        arr={'mean':scaler.mean_,'scale':scaler.scale_}
        for i,(w,b) in enumerate(zip(net.coefs_,net.intercepts_)):arr[f'w{i}']=w;arr[f'b{i}']=b
        np.savez_compressed(ARTIFACTS/f'{task}.npz',**arr)
        write(ARTIFACTS/f'{task}.json',{'fields':fields,'threshold':threshold,'target_mean':ym,'target_std':ys,'seed':seed,
                                      'best_epoch':best_epoch,'parameters':sum(a.size for a in net.coefs_+net.intercepts_)})
        write(RESULTS/f'{task}_history.json',hist)
        write(RESULTS/f'{task}_split.json',{'train':tr.tolist(),'validation':va.tolist(),'test':te.tolist()})
        write(RESULTS/f'{task}_predictions.json',[{'id':int(i),'truth':float(y[i]),'prediction':float(p)} for i,p in zip(te,scores)])
        examples=[{'features':dict(zip(fields,map(float,X[i]))),'truth':float(y[i]),'test_id':int(i)} for i in te[:5]]
        write(DATA/f'{task}_examples.json',examples)
        # NPZ forward must match the trained sklearn network on every test row.
        loaded=Predictor(task)
        p2=[loaded.predict(dict(zip(fields,map(float,X[i]))))['score' if cl else 'prediction'] for i in te]
        assert np.max(np.abs(np.array(p2)-scores)) < (1e-5 if cl else .0011)
    return out

def main():
    if (ARTIFACTS/'release.json').exists():
        raise SystemExit('A trained demo release is active. This legacy experiment must run in an isolated output directory through tools/verify_notebooks.py; see docs/MODEL_TRAINING.md.')
    with sqlite3.connect(DATA/'datasets.sqlite') as db:
        pd.read_csv(DATA/'early_stage.csv').to_sql('early_stage',db,if_exists='replace',index=False)
        df=pd.read_sql_query('SELECT * FROM early_stage',db)
    raw=len(df);df=df.drop_duplicates().reset_index(drop=True);duplicates=raw-len(df);underage=int((df.Age<18).sum())
    conflicts=df.groupby(list(df.columns[:-1]))['class'].nunique().gt(1).sum()
    assert conflicts==0
    df=df[df.Age>=18].reset_index(drop=True)
    X=df.iloc[:,:-1].copy();X['Gender']=X.Gender.map({'Male':1,'Female':0})
    for c in X.columns[2:]:X[c]=X[c].map({'Yes':1,'No':0})
    assert not X.isna().any().any()
    y=df['class'].map({'Positive':1,'Negative':0}).to_numpy()
    reg=load_diabetes(scaled=False)
    with sqlite3.connect(DATA/'datasets.sqlite') as db:
        pd.DataFrame(reg.data,columns=REG_FIELDS).assign(target=reg.target).to_sql('progression',db,if_exists='replace',index=False)
        rd=pd.read_sql_query('SELECT * FROM progression',db)
    rx=rd[REG_FIELDS].to_numpy();ry=rd.target.to_numpy()
    pd.DataFrame(rx,columns=REG_FIELDS).assign(target=ry).to_csv(DATA/'progression.csv',index=False)
    write(DATA/'provenance.json',{'classification':{'source':'https://archive.ics.uci.edu/dataset/529/early+stage+diabetes+risk+prediction+dataset',
        'doi':'10.24432/C5VG8H','license':'CC BY 4.0','raw_rows':raw,'duplicate_rows_removed':duplicates,'underage_rows_removed':underage,'unique_rows':len(df),
        'positives':int(y.sum()),'negatives':int((1-y).sum()),'conflicting_labels':int(conflicts),
        'sha256':hashlib.sha256((DATA/'early_stage.csv').read_bytes()).hexdigest()},
        'regression':{'source':'sklearn.datasets.load_diabetes(scaled=False)','rows':len(ry),'target':'Quantitative disease progression one year after baseline','description':reg.DESCR},
        'environment':{'python':platform.python_version(),'numpy':np.__version__,'sklearn':sklearn.__version__}})
    results={'classifier':[],'regressor':[]}
    for seed in [42,11,22,33,44]:
        results['classifier'].append(train('classifier',X.to_numpy(float),y,CLASS_FIELDS,seed))
        results['regressor'].append(train('regressor',rx,ry,REG_FIELDS,seed))
        print('trained seed',seed,flush=True)
    write(RESULTS/'model_metrics.json',results)
    print(json.dumps({k:v[0] for k,v in results.items()},indent=2))

if __name__=='__main__':main()
