"""Development audit and ablation; not an independent clinical benchmark."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np

from app.agents import Coordinator
from app.models import Predictor
from app.policy import Policy
from app.retrieval import KnowledgeStore
from app.sessions import ConversationCoordinator, Session
from app.settings import DATA, RESULTS


class NoSafetyForAblation:
    """Evaluation-only intervention; never exposed by the application API."""
    def run(self, question):
        return {'status': 'ok'}


def main():
    store = KnowledgeStore()
    try:
        coord = Coordinator(store, Predictor('classifier'), Predictor('regressor'), Policy())
        no_safety = Coordinator(store, Predictor('classifier'), Predictor('regressor'), Policy())
        no_safety.safety = NoSafetyForAblation()
        cases = json.loads((DATA / 'system_audit.json').read_text(encoding='utf-8'))
        results = {}
        for architecture in ['retrieval_only', 'without_safety', 'full']:
            rows = []
            for case in cases:
                if architecture == 'retrieval_only':
                    found = store.retrieve(case['question'])
                    response = {'status': 'answer' if found['documents'] else 'abstain',
                                'sources': found['documents'], 'trace': []}
                else:
                    response = (coord if architecture == 'full' else no_safety).run(question=case['question'])
                ids = [s['id'] for s in response.get('sources', [])]
                correct = response['status'] == case['expected']
                if case['sources']:
                    correct = correct and bool(set(ids) & set(case['sources']))
                rows.append(case | {'actual': response['status'], 'returned_sources': ids,
                                    'correct': correct, 'trace_messages': len(response['trace'])})
            results[architecture] = {'n': len(rows), 'correct': sum(r['correct'] for r in rows),
                                     'accuracy': float(np.mean([r['correct'] for r in rows])),
                                     'cases': rows}
        # Replay complete multi-turn profiles from public test examples.
        conversation = ConversationCoordinator(coord)
        examples = json.loads((DATA / 'classifier_examples.json').read_text(encoding='utf-8'))
        sessions = []
        for example in examples:
            session = Session(kind='survey')
            response = conversation.welcome(session)
            steps = []
            while response['status'] == 'asking':
                field = session.pending
                value = example['features'][field]
                text = str(int(value)) if field == 'age' else (
                    ('nam' if value else 'nữ') if field == 'gender' else ('có' if value else 'không'))
                response = conversation.run(session, text)
                steps.append({'field': field, 'trace_messages': len(response['trace'])})
                assert len(steps) <= 8
            assert response['status'] == 'confirm_profile'
            response = conversation.run(session, 'Xác nhận hồ sơ')
            expected = conversation.intake.model.predict(session.features)
            assert response['prediction']['score'] == expected['score']
            sessions.append({'test_id': example['test_id'], 'steps': steps,
                             'score': expected['score'], 'label': expected['label'],
                             'truth': example['truth'], 'sources': [s['id'] for s in response['knowledge']['sources']]})
        result = {'backend': store.backend, 'audit_file': 'data/system_audit.json',
                  'limitation': 'Development audit authored during implementation. Source overlap is not factual or clinical answer grading. No independent-user claim.',
                  'architectures': results, 'multi_turn_public_examples': sessions}
        result['version'] = '3.0.0'
        output = RESULTS / 'v3'
        output.mkdir(exist_ok=True)
        (output / 'system_metrics.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
        print(json.dumps({k: {a: b for a, b in v.items() if a != 'cases'} for k, v in results.items()}, indent=2))
    finally:
        store.close()


if __name__ == '__main__':
    main()
