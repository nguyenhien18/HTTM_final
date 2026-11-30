"""Apply the existing recall guardrail while choosing an ensemble threshold on validation."""
from pathlib import Path
import json
import sys

import numpy as np
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from app import models
from app.models import CLASS_FIELDS, Predictor
from scripts.retrain_demo import OUT, write, classification, dataset


def main():
    target=OUT/'ensemble/validation_threshold.json'
    if target.exists():raise SystemExit('Validation threshold already frozen.')
    x,y,split=dataset();va=np.array(split['validation']);te=np.array(split['test'])
    old=Predictor('classifier')
    oldmetric=classification(y[va],np.array([old.predict(dict(zip(CLASS_FIELDS,row)))['score'] for row in x[va]]),old.meta['threshold'])
    protocol={'reason':'OOF threshold fails the validation recall guardrail. Fix weights and choose threshold on validation subject to the SAME pre-existing guardrail; never change coefficients/seeds or gate using test.',
              'objective':'Maximum validation balanced accuracy among thresholds with recall >= incumbent recall - 0.10; threshold grid .1 to .9 step .025.',
              'caveat':'Small validation and already exposed regression test; development model selection, no independent clinical evidence.'}
    write(OUT/'ensemble/threshold_protocol.json',protocol)
    original=models.ARTIFACTS;models.ARTIFACTS=OUT/'candidate_artifacts'
    try:new=Predictor('classifier')
    finally:models.ARTIFACTS=original
    scores=np.array([new.predict(dict(zip(CLASS_FIELDS,row)))['score'] for row in x[va]])
    rows=[{'threshold':float(t),'validation':classification(y[va],scores,t)} for t in np.linspace(.1,.9,33)]
    legal=[r for r in rows if r['validation']['recall']>=oldmetric['recall']-.1]
    chosen=max(legal,key=lambda r:(r['validation']['balanced_accuracy'],r['validation']['f1'],-abs(r['threshold']-.5)))
    promote=chosen['validation']['balanced_accuracy']>oldmetric['balanced_accuracy']+1e-6
    write(target,{'protocol':protocol,'rows':rows,'selected':chosen,'old_validation':oldmetric,'promote':bool(promote)})
    # Selection is frozen before the test score is calculated.
    scores=np.array([new.predict(dict(zip(CLASS_FIELDS,row)))['score'] for row in x[te]])
    result={'promoted':bool(promote),'threshold':chosen['threshold'],'validation':chosen['validation'],'old_validation':oldmetric,
            'test':classification(y[te],scores,chosen['threshold']),
            'test_predictions':[{'id':int(i),'truth':float(y[i]),'prediction':float(p)} for i,p in zip(te,scores)]}
    meta=json.loads((OUT/'candidate_artifacts/classifier.json').read_text(encoding='utf-8'))
    meta.update(threshold=chosen['threshold'],selection='Weights/config chosen by train-only CV. Threshold chosen by validation balanced accuracy subject to fixed recall guardrail. See ensemble/threshold_protocol.json.')
    write(OUT/'candidate_artifacts/classifier.json',meta)
    write(OUT/'ensemble/serving_evaluation.json',result)
    print(json.dumps({k:v for k,v in result.items() if k!='test_predictions'},indent=2))


if __name__=='__main__':main()
