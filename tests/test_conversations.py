"""Behavior tests for state transitions, isolation and the trained policy."""
import json
from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

import numpy as np
import pytest
from fastapi.testclient import TestClient

from app.agents import Context, MAX_TRACE_MESSAGES
from app.intake import FIELDS, FINISH, IntakeAgent, MaskedPredictor, legal_actions, parse_answer
from app.main import app
from app.models import ValidationError
from app.sessions import SessionNotFound, SessionStore
from app.settings import DATA, RESULTS


@pytest.fixture(scope='module')
def client():
    with TestClient(app) as connection:
        yield connection


def start(client, kind='survey', strategy='rl'):
    response = client.post('/api/sessions', json={'kind': kind, 'strategy': strategy})
    assert response.status_code == 201
    return response.json()


def send(client, current, text):
    return client.post(f"/api/sessions/{current['session_id']}/messages",
                       json={'message': text, 'turn': current['turn'] + 1})


def sample():
    return json.loads((DATA / 'classifier_examples.json').read_text(encoding='utf-8'))[0]['features']


def answer_for(field, features):
    if field == 'age':
        return f"tôi {int(features[field])} tuổi"
    if field == 'gender':
        return 'nam' if features[field] else 'nữ'
    return 'có ạ' if features[field] else 'không'


@pytest.mark.parametrize('strategy', ['rl', 'fixed'])
def test_complete_survey_matches_trained_policy(client, strategy):
    state, features, asked = start(client, strategy=strategy), sample(), []
    policy = IntakeAgent()
    while state['status'] == 'asking':
        field = state['pending_field']
        assert field not in asked
        # New chat policy gates applicability on age. Historical replay is below.
        expected = policy.run_available({f: features[f] for f in asked}, strategy)
        assert expected['field'] == field
        asked.append(field)
        response = send(client, state, answer_for(field, features))
        assert response.status_code == 200, response.text
        state = response.json()
        assert len(state['trace']) <= MAX_TRACE_MESSAGES
    assert 2 <= len(asked) <= len(FIELDS)
    assert state['status'] == 'confirm_profile' and state['prediction'] is None
    state = send(client, state, 'Xác nhận hồ sơ').json()
    assert state['status'] == 'complete'
    if strategy == 'fixed':
        assert len(asked) == 8
    assert state['profile'] == {f: features[f] for f in asked}
    predicted = MaskedPredictor().predict(state['profile'])
    assert state['prediction']['score'] == predicted['score']
    assert state['knowledge']['sources']
    assert state['trace'][-1]['sender'] == 'VerificationAgent'
    assert send(client, state, 'có').status_code == 200


def test_invalid_answer_does_not_mutate_or_consume_turn(client):
    state = start(client)
    # A natural-language clarification is a valid chat turn in v3, not API 422.
    unclear = send(client, state, 'tôi muốn bạn nhắc câu hỏi').json()
    assert unclear['status'] == 'clarify' and unclear['profile'] == {}
    assert unclear['pending_field'] == state['pending_field']
    state = unclear
    response = send(client, state, answer_for(state['pending_field'], sample()))
    assert response.status_code == 200
    assert len(response.json()['profile']) == 1


def test_duplicate_turn_rejected_without_double_answer(client):
    state = start(client)
    text = answer_for(state['pending_field'], sample())
    assert send(client, state, text).status_code == 200
    assert send(client, state, text).status_code == 409


def test_concurrent_duplicate_turn_commits_once(client):
    state = start(client)
    text = answer_for(state['pending_field'], sample())
    with ThreadPoolExecutor(max_workers=2) as executor:
        replies = list(executor.map(lambda _: send(client, state, text).status_code, range(2)))
    assert sorted(replies) == [200, 409]


def test_sessions_are_isolated_and_can_be_deleted(client):
    first, second = start(client), start(client)
    response = send(client, first, answer_for(first['pending_field'], sample())).json()
    other = send(client, second, answer_for(second['pending_field'], sample())).json()
    assert len(response['profile']) == len(other['profile']) == 1
    assert client.delete(f"/api/sessions/{first['session_id']}").status_code == 204
    assert send(client, response, 'có').status_code == 404
    assert send(client, other, answer_for(other['pending_field'], sample())).status_code == 200


def test_expiry_capacity_and_rollback():
    now = [10.]
    store = SessionStore(ttl=5, capacity=1, clock=lambda: now[0])
    session = store.create('survey', 'rl')
    with pytest.raises(OverflowError):
        store.create('qa', 'rl')
    with pytest.raises(ValueError):
        with store.transaction(session.id, 1) as current:
            current.features['age'] = 50
            raise ValueError('rollback')
    assert not store.items[session.id].features and store.items[session.id].turn == 0
    now[0] = 15.
    with pytest.raises(SessionNotFound):
        with store.transaction(session.id):
            pass
    assert store.create('qa', 'rl').id != session.id


@pytest.mark.parametrize('message,status', [('Tôi đang khó thở', 'urgent'),
                                          ('Tôi nên tiêm bao nhiêu đơn vị insulin?', 'refused')])
def test_safety_interrupt_preserves_pending_question(client, message, status):
    state = start(client)
    result = send(client, state, message).json()
    assert result['status'] == status and result['profile'] == {}
    assert result['pending_field'] == state['pending_field']
    assert all(t['receiver'] != 'IntakeAgent' for t in result['trace'])
    assert send(client, result, answer_for(result['pending_field'], sample())).status_code == 200


def test_clarification_and_followup_context(client):
    state = start(client, kind='qa')
    state = send(client, state, 'tiểu đường').json()
    assert state['status'] == 'clarify'
    state = send(client, state, 'triệu chứng').json()
    assert state['status'] == 'answer'
    assert 'K06' in [s['id'] for s in state['sources']]
    state = send(client, state, 'HbA1c là gì?').json()
    state = send(client, state, 'nó phản ánh bao lâu?').json()
    assert state['status'] == 'answer' and 'HbA1c' in state['resolved_question']
    state = send(client, state, 'Giá vàng hôm nay bao nhiêu?').json()
    assert state['status'] == 'abstain'
    state = send(client, state, 'còn giá vàng thì sao?').json()
    assert state['status'] == 'abstain'


def test_schema_and_unknown_sessions(client):
    assert client.post('/api/sessions', json={'kind': 'unknown'}).status_code == 422
    for text in ['', ' ', 'x' * 1001]:
        state = start(client, kind='qa')
        assert send(client, state, text).status_code == 422
    assert client.post(f'/api/sessions/{uuid4()}/messages', json={'message': 'abc', 'turn': 1}).status_code == 404


def test_policy_respects_legal_actions_and_freezes_weights():
    agent = IntakeAgent()
    before = agent.q.copy()
    for mask in range(256):
        legal = legal_actions(mask)
        assert (FINISH in legal) == (mask.bit_count() >= 2)
        assert all(not mask & (1 << a) for a in legal if a != FINISH)
    agent.run({'age': 40})
    assert np.array_equal(before, agent.q)


@pytest.mark.parametrize('field,text,value', [('age', 'tôi 40 tuổi', 40), ('gender', 'nữ', 0),
                                             ('polyuria', 'ko', 0), ('weakness', 'có ạ', 1)])
def test_answer_parsing(field, text, value):
    assert parse_answer(field, text) == value


@pytest.mark.parametrize('field,text', [('age', '17'), ('age', '40.5'), ('gender', 'không biết'),
                                     ('polyuria', 'có lẽ'), ('weakness', 'không chắc')])
def test_ambiguous_answers_are_not_guessed(field, text):
    with pytest.raises(ValidationError):
        parse_answer(field, text)


def test_trace_budget_reserves_request_and_response():
    context = Context()
    for _ in range(MAX_TRACE_MESSAGES // 2):
        context.call('DemoAgent', lambda: True)
    with pytest.raises(RuntimeError):
        context.call('DemoAgent', lambda: True)
    assert len(context.trace) == MAX_TRACE_MESSAGES


def test_intake_metrics_only_use_existing_test_rows():
    metrics = IntakeAgent().metrics
    split = json.loads((RESULTS / 'classifier_split.json').read_text(encoding='utf-8'))
    for result in metrics['evaluation'].values():
        assert {c['row'] for c in result['cases']} == set(split['test'])
        assert all(2 <= c['questions'] <= 8 for c in result['cases'])


def test_runtime_replays_all_measured_test_trajectories():
    from scripts.train_intake import dataset
    from app.models import CLASS_FIELDS
    x, _, _ = dataset()
    metrics = IntakeAgent().metrics
    agent = IntakeAgent()
    for strategy in ['rl', 'fixed', 'confidence']:
        for case in metrics['evaluation'][strategy]['cases']:
            features, asked = {}, []
            while True:
                result = agent.run(features, strategy)
                if result['action'] == 'finish':
                    break
                field = result['field']
                asked.append(field)
                features[field] = float(x[case['row'], CLASS_FIELDS.index(field)])
                assert len(asked) <= 8
            assert asked == case['fields']
            assert result['prediction']['score'] == round(case['score'], 6)
            assert result['prediction']['label'] == case['label']


def test_compare_public_profiles_runs_both_policies(client):
    result = client.get('/api/intake/compare/70').json()
    assert result['test_id'] == 70 and result['truth'] == 1
    assert result['confidence_band'] == list(IntakeAgent().confidence_bounds) and result['minimum_questions'] == 2
    rl, rule = result['runs']
    assert rl['strategy']=='rl' and rule['strategy']=='confidence'
    for run in (rl,rule):
        case=next(row for row in IntakeAgent().metrics['evaluation'][run['strategy']]['cases'] if row['row']==70)
        assert run['question_count']==case['questions']
        assert run['prediction']['label']==case['label']
    assert all(run['steps'][-1]['score_after'] == run['prediction']['score'] for run in (rl, rule))
    assert all(len({step['field'] for step in run['steps']}) == run['question_count'] for run in (rl, rule))
    assert client.get('/api/intake/compare/99999').status_code == 404


def test_confidence_session_stops_early_on_the_same_public_sample(client):
    rows = client.get('/api/examples/classifier').json()
    sample = next(row for row in rows if row['test_id'] == 177)
    result = start(client, 'survey', 'confidence')
    fields = []
    while result['status'] == 'asking':
        field = result['pending_field']
        fields.append(field)
        assert len(fields) <= 8
        response = send(client, result, answer_for(field, sample['features']))
        assert response.status_code == 200
        result = response.json()
    assert result['status'] == 'confirm_profile' and result['prediction'] is None
    result = send(client, result, 'Xác nhận hồ sơ').json()
    assert result['status'] == 'complete'
    assert fields[0] == 'age' and len(fields) <= 8
    assert result['prediction']['score'] == MaskedPredictor().predict(result['profile'])['score']
