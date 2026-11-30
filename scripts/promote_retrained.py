"""Promote validation-approved models and rebuild the dependent intake policy."""
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
os.environ.setdefault('LLM_PROVIDER','off')
os.environ.setdefault('GRAPH_BACKEND','sqlite')
import numpy as np
from sklearn.metrics import balanced_accuracy_score, f1_score, roc_auc_score
from app import models, intake
from app.intake import BINS, FIELDS, FINISH, MIN_ANSWERS, QUESTION_COST, IntakeAgent, MaskedPredictor, legal_actions, state_id, outside_confidence_band
from app.models import CLASS_FIELDS, Predictor
from scripts.retrain_demo import OUT, dataset, write


def candidate_model(name):
    module=intake if name=='masked_classifier' else models
    before=module.ARTIFACTS;module.ARTIFACTS=OUT/'candidate_artifacts'
    try:return MaskedPredictor() if name=='masked_classifier' else Predictor(name)
    finally:module.ARTIFACTS=before


def train_policy(model,x,y,split):
    agent=IntakeAgent();agent.model=model
    all_known=np.zeros((256,16))
    for mask in range(256):
        for i,field in enumerate(FIELDS):all_known[mask,CLASS_FIELDS.index(field)]=bool(mask&(1<<i))
    scores=model.scores(np.repeat(x,256,axis=0),np.tile(all_known,(len(x),1))).reshape(len(x),256)
    threshold=model.meta['threshold']
    def terminal(row,mask):
        return 1. if bool(scores[row,mask]>=threshold)==bool(y[row]) else (-1. if y[row] else -.25)
    q=np.zeros((256*BINS,FINISH+1));visits=np.zeros_like(q,dtype=np.int64);rng=np.random.default_rng(123);history=[]
    for episode in range(40000):
        row=int(rng.choice(split['train']));mask=0;total=0.;epsilon=max(.05,.6*(1-episode/40000))
        for _ in range(9):
            state=state_id(mask,scores[row,mask]);legal=legal_actions(mask)
            action=int(rng.choice(legal)) if rng.random()<epsilon else max(legal,key=lambda a:(q[state,a],-a))
            visits[state,action]+=1
            if action==FINISH:reward=target=terminal(row,mask)
            else:
                next_mask=mask|(1<<action);next_state=state_id(next_mask,scores[row,next_mask])
                reward=-QUESTION_COST;target=reward+max(q[next_state,a] for a in legal_actions(next_mask))
            q[state,action]+=(target-q[state,action])/visits[state,action]**.6;total+=reward
            if action==FINISH:break
            mask=next_mask
        if episode%2000==0:history.append({'episode':episode,'reward':total})
    agent.q=q;agent.visits=visits
    def rollout(row,strategy,bounds,age_first=False):
        features={};asked=[]
        agent.confidence_bounds=bounds
        for _ in range(9):
            decision=agent.run_available(features,strategy) if age_first else agent.run(features,strategy)
            if decision['action']=='finish':break
            assert decision['action']=='ask' and decision['field'] not in asked
            f=decision['field'];asked.append(f);features[f]=float(x[row,CLASS_FIELDS.index(f)])
        else:raise AssertionError('Policy did not terminate')
        pred=model.predict(features);correct=pred['label']==int(y[row]);reward=(1. if correct else -1. if y[row] else -.25)-QUESTION_COST*len(asked)
        return {'row':int(row),'fields':asked,'questions':len(asked),'truth':int(y[row]),'label':pred['label'],'score':pred['score'],'reward':reward}
    grid=[(lo,hi) for lo in [.1,.15,.2,.25] for hi in [.65,.75,.85,.9]]
    bounds=max(grid,key=lambda b:np.mean([rollout(row,'confidence',b,True)['reward'] for row in split['validation']]))
    def evaluation(age_first):
        result={}
        for strategy in ['rl','fixed','confidence']:
            rows=[rollout(row,strategy,bounds,age_first) for row in split['test']]
            result[strategy]={'n':len(rows),'mean_questions':float(np.mean([r['questions'] for r in rows])),
                'mean_reward':float(np.mean([r['reward'] for r in rows])),
                'balanced_accuracy':float(balanced_accuracy_score([r['truth'] for r in rows],[r['label'] for r in rows])),
                'f1':float(f1_score([r['truth'] for r in rows],[r['label'] for r in rows])),
                'auc':float(roc_auc_score([r['truth'] for r in rows],[r['score'] for r in rows])), 'cases':rows}
        return result
    np.save(OUT/'candidate_artifacts/intake_qtable.npy',q);np.save(OUT/'candidate_artifacts/intake_visits.npy',visits)
    record={'seed':42,'training_release':'retraining_20261130','model_version':model.version,'episodes':40000,
            'states':2048,'actions':9,'minimum_answers':MIN_ANSWERS,'question_cost':QUESTION_COST,
            'fields':FIELDS,'threshold':threshold,'train_n':len(split['train']),'validation_n':len(split['validation']),'test_n':len(split['test']),
            'baseline_confidence_validation_selected':list(bounds),'history':history,
            'limitation':'Rewards simulated from train labels only; validation sets confidence band; previously exposed test regression benchmark.',
            'evaluation':evaluation(False)}
    write(OUT/'intake_metrics.json',record)
    write(OUT/'chat_metrics.json',dict(record,evaluation=evaluation(True),conditions='Age first for all policies; empty initial profile; all questions counted; all values known in public evaluation.'))
    return record


def main():
    if (OUT/'release.json').exists():raise SystemExit('Release already promoted; do not repeat.')
    frozen=json.loads((OUT/'frozen_selection.json').read_text(encoding='utf-8'))
    ensemble=json.loads((OUT/'ensemble/serving_evaluation.json').read_text(encoding='utf-8'))
    report=json.loads((OUT/'evaluation.json').read_text(encoding='utf-8'))
    approvals={'classifier':ensemble['promoted'],'regressor':frozen['regressor']['promote'],'masked_classifier':frozen['masked_classifier']['promote']}
    # Validate all exports and exact saved reference predictions before promotion.
    x,y,split=dataset()
    for name,approved in approvals.items():
        if approved:candidate_model(name)
    if approvals['classifier']:
        model=candidate_model('classifier')
        for row in ensemble['test_predictions']:
            prediction=model.predict(dict(zip(CLASS_FIELDS,x[row['id']])))
            assert abs(prediction['score']-row['prediction'])<1.1e-6
    policy=train_policy(candidate_model('masked_classifier'),x,y,split) if approvals['masked_classifier'] else None
    # Keep original five-seed metrics historical; expose a separately versioned
    # serving record with the same API shape for the UI.
    historical=json.loads((ROOT/'results/model_metrics.json').read_text(encoding='utf-8'))
    serving={}
    for task in ['classifier','regressor']:
        previous=copy.deepcopy(historical[task][0]);meta=json.loads((OUT/f'candidate_artifacts/{task}.json').read_text(encoding='utf-8'))
        if approvals[task]:
            previous.update(mlp=ensemble['test'] if task=='classifier' else report['models'][task]['test'],threshold=meta['threshold'],
                training_release='retraining_20261130',model=meta.get('model','MLP 10–32–16–1'),model_version=hashlib.sha256((OUT/f'candidate_artifacts/{task}.npz').read_bytes()).hexdigest()[:16],
                seed=42,seeds=meta.get('seeds',[42]),selection=meta['selection'],
                epochs_run=meta['iterations'],iterations=meta['iterations'],best_epoch=None)
        serving[task]=[previous]
    write(OUT/'serving_metrics.json',serving)
    promoted=[]
    for name,approved in approvals.items():
        if approved:
            for suffix in ['.npz','.json']:
                source=OUT/'candidate_artifacts'/(name+suffix);target=ROOT/'artifacts'/(name+suffix)
                shutil.copy2(source,target);promoted.append(target.relative_to(ROOT).as_posix())
    if policy:
        (ROOT/'results/v3').mkdir(parents=True,exist_ok=True)
        for name in ['intake_qtable.npy','intake_visits.npy']:
            shutil.copy2(OUT/'candidate_artifacts'/name,ROOT/'artifacts'/name);promoted.append('artifacts/'+name)
        shutil.copy2(OUT/'intake_metrics.json',ROOT/'results/current_intake_metrics.json')
        shutil.copy2(OUT/'chat_metrics.json',ROOT/'results/v3/chat_metrics.json')
    shutil.copy2(OUT/'serving_metrics.json',ROOT/'results/current_model_metrics.json')
    paths=promoted+['results/current_model_metrics.json']+(['results/current_intake_metrics.json'] if policy else [])
    release={'name':'retraining_20261130','approvals':approvals,'files':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in paths},
             'backup':'results/retraining_20261130/before','evidence':'results/retraining_20261130/evaluation.json',
             'classifier_evidence':'results/retraining_20261130/ensemble/serving_evaluation.json',
             'test_scope':'Previously exposed regression holdout, not independent clinical validation.'}
    write(OUT/'release.json',release);write(ROOT/'artifacts/release.json',release)
    print(json.dumps({'promoted':approvals,'current_metrics':serving,'intake':{k:{a:b for a,b in v.items() if a!='cases'} for k,v in (policy['evaluation'] if policy else {}).items()}},indent=2))


if __name__=='__main__':main()
