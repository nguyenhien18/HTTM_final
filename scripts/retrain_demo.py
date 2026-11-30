"""Reproducible MLP selection without test-driven tuning; versioned rollback bundle."""
import copy
from datetime import datetime
import hashlib
import itertools
import json
import os
from pathlib import Path
import platform
import shutil
import sys
import warnings
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ.setdefault('LLM_PROVIDER', 'off')
os.environ.setdefault('GRAPH_BACKEND', 'sqlite')
import numpy as np
import sklearn
from sklearn.datasets import load_diabetes
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import (accuracy_score, balanced_accuracy_score, brier_score_loss, confusion_matrix,
    f1_score, log_loss, mean_absolute_error, mean_squared_error, precision_score, recall_score, roc_auc_score, r2_score)
from sklearn.model_selection import KFold, StratifiedKFold
from sklearn.neural_network import MLPClassifier, MLPRegressor
from sklearn.preprocessing import StandardScaler
from app.intake import BINS, FIELDS, FINISH, QUESTION_COST, MaskedPredictor, legal_actions, state_id, outside_confidence_band
from app.models import CLASS_FIELDS, REG_FIELDS, Predictor
from app import settings
from scripts.train_intake import dataset, masks

OUT = ROOT / 'results' / 'retraining_20261130'
SEED = 42


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def classification(y, score, threshold):
    pred = np.asarray(score) >= threshold
    tn, fp, fn, tp = confusion_matrix(y, pred, labels=[0,1]).ravel()
    return {'accuracy':float(accuracy_score(y,pred)), 'balanced_accuracy':float(balanced_accuracy_score(y,pred)),
            'precision':float(precision_score(y,pred,zero_division=0)), 'recall':float(recall_score(y,pred,zero_division=0)),
            'specificity':float(tn/(tn+fp)), 'f1':float(f1_score(y,pred,zero_division=0)),
            'auc':float(roc_auc_score(y,score)), 'log_loss':float(log_loss(y,score)),
            'brier':float(brier_score_loss(y,score)), 'confusion':[[int(tn),int(fp)],[int(fn),int(tp)]]}


def regression(y, pred):
    return {'mae':float(mean_absolute_error(y,pred)), 'rmse':float(np.sqrt(mean_squared_error(y,pred))), 'r2':float(r2_score(y,pred))}


def choose_threshold(y, score):
    # Balanced accuracy explicitly values both classes; threshold is not clinical.
    return float(max(np.linspace(.1,.9,33), key=lambda t:(balanced_accuracy_score(y,score>=t),f1_score(y,score>=t),-abs(t-.5))))


def export_network(name, net, scaler, threshold=None, ym=0., ys=1., masked=False, config=None):
    arrays={'mean':scaler.mean_, 'scale':scaler.scale_}
    for i,(w,b) in enumerate(zip(net.coefs_,net.intercepts_)):
        arrays[f'w{i}'],arrays[f'b{i}']=w,b
    path=OUT/'candidate_artifacts'/f'{name}.npz'
    path.parent.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(path,**arrays)
    meta={'fields':REG_FIELDS if name=='regressor' else CLASS_FIELDS, 'threshold':threshold,
          'target_mean':ym,'target_std':ys,'seed':SEED,'parameters':sum(a.size for a in net.coefs_+net.intercepts_),
          'training_release':'retraining_20261130','selection':'train-only four-fold CV; validation promotion gate; no test selection',
          'config':config,'iterations':int(net.n_iter_), 'architecture':[32 if masked else (10 if name=='regressor' else 16),32,16,1]}
    if masked:
        meta.update(input='16 standardized values multiplied by mask + 16 mask flags',scaler_fit='train only',
                    split_file='results/classifier_split.json',selection='validation mean balanced accuracy across 2/4/6/8 known questionnaire fields',
                    iterations=config['best_epoch'],iteration_unit='epochs (partial_fit calls)')
    write(path.with_suffix('.json'),meta)
    return arrays


def forward(arrays, x, masked=None, classifier=True, ym=0, ys=1):
    a=(x-arrays['mean'])/arrays['scale']
    if masked is not None:
        a=np.concatenate([a*masked,masked],axis=1)
    for i in range(3):
        a=a@arrays[f'w{i}']+arrays[f'b{i}']
        if i<2:a=np.maximum(a,0)
    values=a[:,0]
    return 1/(1+np.exp(-np.clip(values,-700,700))) if classifier else values*ys+ym


def full_selection(task, x, y, split):
    train=np.array(split['train']); val=np.array(split['validation'])
    is_class=task=='classifier'
    folds=list((StratifiedKFold(4,shuffle=True,random_state=SEED) if is_class else KFold(4,shuffle=True,random_state=SEED)).split(x[train], y[train]))
    # Fixed search space and seed. Never search for a seed with a nice test score.
    configs=[{'solver':'lbfgs','alpha':a} for a in [.01,.1,1.,10.,100.]]
    configs += [{'solver':'adam','alpha':a,'learning_rate_init':lr} for a,lr in [(0.1,.001),(1.,.001),(.1,.003)]]
    rows=[]
    for config in configs:
        oof=np.zeros(len(train)); warning_count=0
        for fit,held in folds:
            scaler=StandardScaler().fit(x[train[fit]])
            ym,ys=(0.,1.) if is_class else (float(y[train[fit]].mean()),float(y[train[fit]].std()))
            cls=MLPClassifier if is_class else MLPRegressor
            net=cls(hidden_layer_sizes=(32,16),activation='relu',random_state=SEED,max_iter=600,
                    max_fun=18000,tol=1e-5,batch_size=32,**config)
            with warnings.catch_warnings(record=True) as caught:
                warnings.simplefilter('always',ConvergenceWarning)
                net.fit(scaler.transform(x[train[fit]]),(y[train[fit]]-ym)/ys)
            warning_count+=sum(issubclass(w.category,ConvergenceWarning) for w in caught)
            pred=net.predict_proba(scaler.transform(x[train[held]]))[:,1] if is_class else net.predict(scaler.transform(x[train[held]]))*ys+ym
            oof[held]=pred
        threshold=choose_threshold(y[train],oof) if is_class else None
        metric=classification(y[train],oof,threshold) if is_class else regression(y[train],oof)
        rows.append({'config':config,'threshold':threshold,'oof_metrics':metric,'convergence_warnings':warning_count})
        print(task,config,metric['balanced_accuracy' if is_class else 'rmse'],flush=True)
    selected=max(rows,key=lambda r:(r['oof_metrics']['balanced_accuracy'],r['oof_metrics']['auc'],-r['oof_metrics']['log_loss'])) if is_class else min(rows,key=lambda r:r['oof_metrics']['rmse'])
    scaler=StandardScaler().fit(x[train]); ym,ys=(0.,1.) if is_class else (float(y[train].mean()),float(y[train].std()))
    cls=MLPClassifier if is_class else MLPRegressor
    net=cls(hidden_layer_sizes=(32,16),activation='relu',random_state=SEED,max_iter=600,max_fun=18000,
            tol=1e-5,batch_size=32,**selected['config'])
    with warnings.catch_warnings(record=True) as caught:
        net.fit(scaler.transform(x[train]),(y[train]-ym)/ys)
    raw_val=net.predict_proba(scaler.transform(x[val]))[:,1] if is_class else net.predict(scaler.transform(x[val]))*ys+ym
    threshold=selected['threshold']
    metric=classification(y[val],raw_val,threshold) if is_class else regression(y[val],raw_val)
    old=Predictor(task)
    old_values=np.array([old.predict(dict(zip(CLASS_FIELDS if is_class else REG_FIELDS,map(float,row))))['score' if is_class else 'prediction'] for row in x[val]])
    old_metric=classification(y[val],old_values,old.meta['threshold']) if is_class else regression(y[val],old_values)
    promote=(metric['balanced_accuracy']>old_metric['balanced_accuracy']+1e-6 and metric['recall']>=old_metric['recall']-.10) if is_class else metric['rmse']<old_metric['rmse']
    arrays=export_network(task,net,scaler,threshold,ym,ys,config=selected['config'])
    # Verify exported NumPy inference before touching serving files.
    assert np.allclose(forward(arrays,x[val],classifier=is_class,ym=ym,ys=ys),raw_val,atol=1e-10)
    write(OUT/f'{task}_selection.json',{'cv':rows,'selected':selected,'validation':metric,'old_validation':old_metric,'promote':promote})
    return {'task':task,'arrays':arrays,'net':net,'threshold':threshold,'ym':ym,'ys':ys,
            'selection':selected,'validation':metric,'old_validation':old_metric,'promote':bool(promote),'old':old}


def mask_cases(x, y, indices):
    groups={}
    for count in [2,4,6,8]:
        known=[]
        for combination in itertools.combinations(FIELDS,count):
            row=np.zeros(16)
            for field in combination:row[CLASS_FIELDS.index(field)]=1
            known.append(row)
        known=np.asarray(known)
        groups[count]=(np.repeat(x[indices],len(known),axis=0),np.tile(known,(len(indices),1)),np.repeat(y[indices],len(known)))
    return groups


def masked_metric(groups, arrays, threshold):
    scores={str(count):classification(ys,forward(arrays,xs,masked=known),threshold) for count,(xs,known,ys) in groups.items()}
    return {'mean_balanced_accuracy':float(np.mean([m['balanced_accuracy'] for m in scores.values()])),
            'mean_auc':float(np.mean([m['auc'] for m in scores.values()])), 'by_known_count':scores}


def masked_selection(x,y,split):
    tr=np.array(split['train']);va=np.array(split['validation']);scaler=StandardScaler().fit(x[tr])
    old=MaskedPredictor(); groups=mask_cases(x,y,va)
    old_metric=masked_metric(groups,old.weights,old.meta['threshold'])
    candidates=[];best=None
    for alpha,lr in [(.01,.001),(.1,.001),(.1,.003)]:
        rng=np.random.default_rng(SEED); repeats=24
        values=np.repeat(scaler.transform(x[tr]),repeats,axis=0); truth=np.repeat(y[tr],repeats)
        net=MLPClassifier(hidden_layer_sizes=(32,16),random_state=SEED,batch_size=64,learning_rate_init=lr,alpha=alpha)
        history=[];checkpoint=None;best_auc=-1;patience=0
        for epoch in range(1,151):
            known=masks(rng,len(tr),repeats)
            # Half the masks follow the actual 8-question product; the other half
            # covers all 16 fields and full inputs. Labels never cross subjects.
            questionnaire=np.zeros_like(known[1::2]);columns=[CLASS_FIELDS.index(f) for f in FIELDS]
            questionnaire[:,columns]=known[1::2][:,columns];known[1::2]=questionnaire
            net.partial_fit(np.concatenate([values*known,known],axis=1),truth,classes=[0,1])
            arrays={'mean':scaler.mean_,'scale':scaler.scale_}
            for i,(w,b) in enumerate(zip(net.coefs_,net.intercepts_)):arrays[f'w{i}'],arrays[f'b{i}']=w,b
            auc=float(np.mean([roc_auc_score(ys,forward(arrays,xs,masked=mask)) for xs,mask,ys in groups.values()]))
            history.append({'epoch':epoch,'train_loss':float(net.loss_),'validation_mean_auc':auc})
            if auc>best_auc+1e-5:best_auc=auc;checkpoint=copy.deepcopy(net);patience=0;best_epoch=epoch
            else:patience+=1
            if patience>=20:break
        net=checkpoint;arrays={'mean':scaler.mean_,'scale':scaler.scale_}
        for i,(w,b) in enumerate(zip(net.coefs_,net.intercepts_)):arrays[f'w{i}'],arrays[f'b{i}']=w,b
        # Equal weight per known-count group, rather than over-weighting the 70
        # four-field subsets. All validation masks from one person stay together.
        threshold=max(np.linspace(.1,.9,33),key=lambda t:(masked_metric(groups,arrays,t)['mean_balanced_accuracy'],-abs(t-.5)))
        metric=masked_metric(groups,arrays,threshold)
        row={'alpha':alpha,'learning_rate_init':lr,'best_epoch':best_epoch,'threshold':float(threshold),'validation':metric}
        candidates.append(row);print('masked',alpha,lr,metric['mean_balanced_accuracy'],flush=True)
        if best is None or metric['mean_balanced_accuracy']>best['validation']['mean_balanced_accuracy']:
            best=dict(row,net=copy.deepcopy(net),arrays=copy.deepcopy(arrays),history=history)
    promote=best['validation']['mean_balanced_accuracy']>old_metric['mean_balanced_accuracy']+1e-4
    export_network('masked_classifier',best['net'],scaler,best['threshold'],masked=True,
                   config={k:best[k] for k in ['alpha','learning_rate_init','best_epoch']})
    write(OUT/'masked_selection.json',{'candidates':candidates,'old_validation':old_metric,'selected':{k:v for k,v in best.items() if k not in {'net','arrays','history'}},'promote':bool(promote)})
    write(OUT/'masked_history.json',best['history'])
    return dict(best,promote=bool(promote),old_validation=old_metric,old=old)


def main():
    if OUT.exists():
        raise SystemExit('Training release already exists. Do not rerun/tune against its test results; archive explicitly before a new preregistered experiment.')
    OUT.mkdir(parents=True)
    # Backup before selection. Historical artifacts remain available for rollback.
    for folder,names in {'artifacts':['classifier.npz','classifier.json','regressor.npz','regressor.json','masked_classifier.npz','masked_classifier.json','intake_qtable.npy','intake_visits.npy'],
                         'results':['model_metrics.json','intake_metrics.json','classifier_history.json','regressor_history.json','masked_history.json','classifier_predictions.json','regressor_predictions.json']}.items():
        for name in names:
            target=OUT/'before'/folder/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/folder/name,target)
    x,y,split=dataset(); rx,ry=load_diabetes(scaled=False,return_X_y=True)
    regsplit=json.loads((ROOT/'results/regressor_split.json').read_text(encoding='utf-8'))
    protocol={'seed':SEED,'created_at':datetime.now(ZoneInfo('Asia/Bangkok')).isoformat(),'python':platform.python_version(),'sklearn':sklearn.__version__,
              'split':'Existing seed42 indices retained; 4 folds inside train only; preprocessing refitted inside every fold.',
              'classifier_selection':'OOF balanced accuracy, AUC tie break; OOF threshold. Validation gate must improve balanced accuracy and recall loss <= 0.10.',
              'regressor_selection':'Lowest train OOF RMSE; validation RMSE must improve incumbent.',
              'masked_selection':'Fixed three Adam configs; mean validation AUC checkpoint; balanced threshold across 2/4/6/8 known fields; promote on mean balanced accuracy.',
              'test_use':'Only after all selection and promotion decisions are frozen. This test has been published in prior project iterations, so it is a regression holdout, not a new independent benchmark.',
              'data_hashes':{name:hashlib.sha256((ROOT/'data'/name).read_bytes()).hexdigest() for name in ['early_stage.csv','progression.csv']}}
    write(OUT/'protocol.json',protocol)
    classifier=full_selection('classifier',x,y,split)
    regressor=full_selection('regressor',rx,ry,regsplit)
    masked=masked_selection(x,y,split)
    frozen={name:{'promote':row['promote'],'threshold':row['threshold'],'validation':row['validation']} for name,row in [('classifier',classifier),('regressor',regressor),('masked_classifier',masked)]}
    write(OUT/'frozen_selection.json',frozen)
    report={'protocol':protocol,'selection_frozen':True,'models':{}}
    for task,chosen,xx,yy,ss in [('classifier',classifier,x,y,split),('regressor',regressor,rx,ry,regsplit)]:
        te=np.array(ss['test']);is_class=task=='classifier'
        pred=forward(chosen['arrays'],xx[te],classifier=is_class,ym=chosen['ym'],ys=chosen['ys'])
        oldpred=np.array([chosen['old'].predict(dict(zip(CLASS_FIELDS if is_class else REG_FIELDS,map(float,row))))['score' if is_class else 'prediction'] for row in xx[te]])
        metric=classification(yy[te],pred,chosen['threshold']) if is_class else regression(yy[te],pred)
        old_metric=classification(yy[te],oldpred,chosen['old'].meta['threshold']) if is_class else regression(yy[te],oldpred)
        report['models'][task]={'promoted':chosen['promote'],'validation':chosen['validation'],'old_validation':chosen['old_validation'],
                                'test':metric,'old_test':old_metric,'cv':chosen['selection'],'train_n':len(ss['train']),'validation_n':len(ss['validation']),'test_n':len(te)}
        write(OUT/f'{task}_test_predictions.json',[{'id':int(i),'truth':float(yy[i]),'prediction':float(p)} for i,p in zip(te,pred)])
    te=np.array(split['test'])
    report['models']['masked_classifier']={'promoted':masked['promote'],'validation':masked['validation'],'old_validation':masked['old_validation'],
        'test':masked_metric(mask_cases(x,y,te),masked['arrays'],masked['threshold']),
        'old_test':masked_metric(mask_cases(x,y,te),masked['old'].weights,masked['old'].meta['threshold'])}
    write(OUT/'evaluation.json',report)
    print('Frozen evaluation:',json.dumps({name:{'promoted':v['promoted'],'test':v['test'],'old_test':v['old_test']} for name,v in report['models'].items()},indent=2),flush=True)
    # Promotion is deliberately separate: review validation gate and integration
    # before running promote_retrained.py. Never change decisions after seeing test.


if __name__=='__main__':
    main()
