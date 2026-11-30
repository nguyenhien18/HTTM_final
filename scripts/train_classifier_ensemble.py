"""Validation-rejected single classifier follow-up; seeds fixed before fitting."""
import copy
import json
import sys
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo

import numpy as np
from sklearn.model_selection import StratifiedKFold
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.retrain_demo import OUT, classification, choose_threshold, dataset, export_network, write
from app.models import CLASS_FIELDS, Predictor


def train_members(x,y,config):
    members=[]
    for seed in [42,11,22,33,44]:
        net=MLPClassifier(hidden_layer_sizes=(32,16),activation='relu',solver='adam',random_state=seed,
                          batch_size=32,max_iter=config['epochs'],learning_rate_init=config['lr'],alpha=config['alpha'],tol=0,n_iter_no_change=10000)
        net.fit(x,y)
        members.append(net)
    return members


def main():
    target=OUT/'ensemble'
    if target.exists():raise SystemExit('Follow-up already exists; do not rerun against test.')
    target.mkdir()
    protocol={'created_at':datetime.now(ZoneInfo('Asia/Bangkok')).isoformat(),'reason':'Single MLP rejected by the preregistered validation gate, not by its test score.',
              'seeds':[42,11,22,33,44],'architecture':'5 fixed MLP 16-32-16-1, average sigmoid outputs',
              'selection':'4-fold train-only OOF balanced accuracy/AUC. Choose threshold on OOF; compare validation gate before any follow-up test.',
              'test_caveat':'Previously exposed regression holdout, not independent; no claim of a fresh unbiased test.',
              'configs':[{'alpha':a,'lr':lr,'epochs':ep} for a,lr,ep in [(.01,.001,150),(.1,.001,150),(.1,.003,100),(1.,.001,200)]]}
    write(target/'protocol.json',protocol)
    x,y,split=dataset();tr=np.array(split['train']);va=np.array(split['validation']);te=np.array(split['test'])
    folds=list(StratifiedKFold(4,shuffle=True,random_state=42).split(x[tr],y[tr]))
    rows=[]
    for config in protocol['configs']:
        oof=np.zeros(len(tr))
        for a,b in folds:
            scaler=StandardScaler().fit(x[tr[a]])
            members=train_members(scaler.transform(x[tr[a]]),y[tr[a]],config)
            oof[b]=np.mean([m.predict_proba(scaler.transform(x[tr[b]]))[:,1] for m in members],axis=0)
        threshold=choose_threshold(y[tr],oof)
        metric=classification(y[tr],oof,threshold)
        rows.append({'config':config,'threshold':threshold,'oof_metrics':metric})
        print('ensemble',config,metric['balanced_accuracy'],flush=True)
    selected=max(rows,key=lambda row:(row['oof_metrics']['balanced_accuracy'],row['oof_metrics']['auc'],-row['oof_metrics']['log_loss']))
    scaler=StandardScaler().fit(x[tr]);members=train_members(scaler.transform(x[tr]),y[tr],selected['config'])
    val_score=np.mean([m.predict_proba(scaler.transform(x[va]))[:,1] for m in members],axis=0)
    old=Predictor('classifier');oldval=np.array([old.predict(dict(zip(CLASS_FIELDS,row)))['score'] for row in x[va]])
    metric=classification(y[va],val_score,selected['threshold']);oldmetric=classification(y[va],oldval,old.meta['threshold'])
    promote=metric['balanced_accuracy']>oldmetric['balanced_accuracy']+1e-6 and metric['recall']>=oldmetric['recall']-.10
    write(target/'frozen_selection.json',{'rows':rows,'selected':selected,'validation':metric,'old_validation':oldmetric,'promote':bool(promote)})
    # Keep first member keys for older consumers; runtime uses all members when
    # metadata says ensemble. No pickle or opaque estimator is deployed.
    arrays=export_network('classifier',members[0],scaler,selected['threshold'],config=selected['config'])
    for i in range(3):
        arrays[f'ensemble_w{i}']=np.stack([m.coefs_[i] for m in members]);arrays[f'ensemble_b{i}']=np.stack([m.intercepts_[i] for m in members])
    np.savez_compressed(OUT/'candidate_artifacts/classifier.npz',**arrays)
    meta=json.loads((OUT/'candidate_artifacts/classifier.json').read_text(encoding='utf-8'))
    meta.update(ensemble_members=5,seeds=protocol['seeds'],model='MLP ensemble 5 × (16–32–16–1)',parameters=1089*5,selection='Fixed-seed ensemble; four-fold train-only OOF; validation promotion gate; see ensemble/protocol.json')
    write(OUT/'candidate_artifacts/classifier.json',meta)
    test_score=np.mean([m.predict_proba(scaler.transform(x[te]))[:,1] for m in members],axis=0)
    test=classification(y[te],test_score,selected['threshold'])
    evaluation={'promoted':bool(promote),'selected':selected,'validation':metric,'old_validation':oldmetric,'test':test,
                'test_predictions':[{'id':int(i),'truth':float(y[i]),'prediction':float(p)} for i,p in zip(te,test_score)]}
    write(target/'evaluation.json',evaluation)
    print(json.dumps(evaluation,indent=2),flush=True)


if __name__=='__main__':main()
