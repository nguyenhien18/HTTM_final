"""Age-first v3 policies on identical held-out rows; historical metrics untouched."""
import json
import platform
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
from sklearn.metrics import balanced_accuracy_score, f1_score, roc_auc_score
from app.intake import IntakeAgent, QUESTION_COST
from app.models import CLASS_FIELDS
from app.settings import RESULTS
from scripts.train_intake import dataset


def main():
    x, y, split = dataset()
    agent = IntakeAgent()
    evaluation = {}
    for strategy in ['rl', 'fixed', 'confidence']:
        rows = []
        for row in split['test']:
            features, asked = {}, []
            for _ in range(9):
                decision = agent.run_available(features, strategy)
                if decision['action'] == 'finish':
                    break
                if decision['action'] != 'ask' or decision['field'] in asked:
                    raise AssertionError('Invalid trajectory')
                field = decision['field']
                asked.append(field)
                features[field] = float(x[row, CLASS_FIELDS.index(field)])
            else:
                raise AssertionError('Survey did not stop')
            prediction = agent.model.predict(features)
            correct = prediction['label'] == int(y[row])
            terminal = 1. if correct else (-1. if y[row] else -.25)
            rows.append({'row': int(row), 'fields': asked, 'questions': len(asked),
                         'truth': int(y[row]), 'label': prediction['label'], 'score': prediction['score'],
                         'reward': terminal - QUESTION_COST * len(asked), 'features': features})
        truth, predicted = [r['truth'] for r in rows], [r['label'] for r in rows]
        evaluation[strategy] = {'n':len(rows), 'mean_questions':float(np.mean([r['questions'] for r in rows])),
                                'mean_reward':float(np.mean([r['reward'] for r in rows])),
                                'balanced_accuracy':float(balanced_accuracy_score(truth,predicted)),
                                'f1':float(f1_score(truth,predicted)),
                                'auc':float(roc_auc_score(truth,[r['score'] for r in rows])), 'cases':rows}
    output = {'version':'3.0.0', 'checked_at':datetime.now(ZoneInfo('Asia/Bangkok')).isoformat(),
              'python':platform.python_version(), 'seed':42, 'model_version':agent.model.version,
              'conditions':'Empty profile; age asked first for every strategy; same 38 held-out rows; all values known in this benchmark. Each actually asked field costs 0.025 including age. Confirmation is not a medical-data question.',
              'historical_reference':'results/intake_metrics.json (original artifacts); current policy uses metadata from current_intake_metrics.json when present',
              'reward':'correct +1, false negative -1, false positive -0.25, question -0.025',
              'limitations':'Development evaluation, public Sylhet survey, one small split. No clinical, calibration or independent-user claim. Policies were not retrained or selected on test.',
              'evaluation':evaluation}
    target = RESULTS / 'v3'; target.mkdir(exist_ok=True)
    (target/'chat_metrics.json').write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:{a:b for a,b in v.items() if a!='cases'} for k,v in evaluation.items()},indent=2))


if __name__ == '__main__':
    main()
