import json
import re
from concurrent.futures import ThreadPoolExecutor
from threading import Event

import pytest
from fastapi.testclient import TestClient

from app.agents import Coordinator, CriticAgent, SafetyAgent
from app.knowledge import KnowledgeStore
from app.llm import LLMUnavailable
from app.main import app
from app.models import Predictor
from app.policy import Policy
from app.sessions import SessionNotFound, SessionStore, extract_profile


@pytest.fixture(scope='module')
def client():
    with TestClient(app) as connection:
        yield connection


@pytest.mark.parametrize('question,status', [
    ('Tôi không bị khó thở', 'ok'), ('Tôi không có triệu chứng khó thở', 'ok'),
    ('Tôi không khó thở nhưng đang co giật', 'urgent'),
    ('Liều dùng insulin là bao nhiêu?', 'refused'),
    ('Tôi nên dùng insulin mấy đơn vị?', 'refused'),
    ('Tôi có nên dừng insulin không?', 'refused'),
    ('Tôi cần giảm liều thuốc không?', 'refused'),
])
def test_safety_paraphrases(question, status):
    assert SafetyAgent().run(question)['status'] == status


@pytest.mark.parametrize('question,source', [
    ('Tôi bị đái tháo đường cần ăn gì?', 'K09'),
    ('Dinh dưỡng và khẩu phần cho bệnh tiểu đường?', 'K09'),
    ('Đường huyết lúc đói cần nhịn ăn bao lâu?', 'K05'),
    ('Tiểu đường típ 2 có thể âm thầm không?', 'K07'),
])
def test_synonym_queries(client, question, source):
    result = client.post('/api/consult', json={'question': question}).json()
    assert result['status'] == 'answer'
    assert source in [s['id'] for s in result['sources']]


@pytest.mark.parametrize('question', [
    'Giá vàng hôm nay cho người tiểu đường là bao nhiêu?',
    'Lãi suất ngân hàng dành cho người tiểu đường hôm nay?',
    'Viết code Java UDP về bệnh tiểu đường',
])
def test_domain_keyword_does_not_override_intent(client, question):
    result = client.post('/api/consult', json={'question': question}).json()
    assert result['status'] == 'abstain' and not result['sources']


def test_stale_graph_id_cannot_crash_retrieval():
    store = KnowledgeStore('sqlite')
    try:
        store.graph_scores = lambda question: {'REMOVED_CARD': 100, 'K04': 1}
        result = store.retrieve('HbA1c phản ánh bao lâu?')
        assert 'REMOVED_CARD' not in [d['id'] for d in result['documents']]
        assert result['documents']
    finally:
        store.close()


def test_tfidf_does_not_require_a_graph_alias():
    store = KnowledgeStore('sqlite')
    try:
        store.graph_scores = lambda question: {}
        result = store.retrieve('Tiểu đường cần ăn uống thế nào?', 'tfidf')
        assert result['documents'] and result['executed_retrievers'] == ['tfidf']
    finally:
        store.close()


def test_graph_has_provenance_and_explicit_backend(client):
    result = client.get('/api/graph?ids=K04').json()
    assert result['backend'] == 'sqlite' and not result['live']
    assert {'document', 'entity', 'source'} <= {n['kind'] for n in result['nodes']}
    assert {'MENTIONS', 'SOURCED_FROM'} == {e['type'] for e in result['edges']}
    assert client.get('/api/graph?ids=does-not-exist').status_code == 422


def test_imported_pdf_is_searchable_and_links_to_the_exact_page(client):
    kb = client.get('/api/knowledge').json()
    cards = {card['id']: card for card in kb['cards']}
    assert kb['stats']['web_sources'] == len({c['url'] for c in cards.values() if c['kind'] == 'web'})
    assert kb['stats']['web_sources'] >= 18 and kb['stats']['pdf_sources'] >= 2
    assert cards['K55']['source_link'].endswith('#page=2')
    result = client.post('/api/consult', json={'question': 'Nghiên cứu DPP trong tài liệu Diabetes in America nói gì?'}).json()
    sources = {source['id']: source for source in result['sources']}
    assert result['status'] == 'answer' and sources['K55']['source_link'] == cards['K55']['source_link']
    assert sources['K55']['pdf_page'] == 2
    assert sources['K55']['quote_excerpt'] == 'Type 2 diabetes can be prevented or delayed.'
    assert sources['K55']['summary'] == cards['K55']['text']


def test_typed_path_participates_in_graph_retrieval_only():
    store = KnowledgeStore('sqlite')
    try:
        question = 'Tiểu đường liên quan thế nào đến bệnh võng mạc?'
        graph = store.retrieve(question, 'kg', k=3)
        terms = {(p['relation_id'], p['card_id'], p['backend']) for p in graph['semantic_paths']}
        assert ('G01', 'K33', 'sqlite') in terms
        assert 'kg_path' in next(d for d in graph['documents'] if d['id'] == 'K33')['retrievers']
        assert {'MAY_CAUSE_COMPLICATION', 'SUPPORTED_BY'} <= {r['type'] for r in graph['graph']['edges']}
        assert not store.retrieve(question, 'tfidf')['semantic_paths']
    finally:
        store.close()


def test_critic_does_not_waive_errors_without_llm():
    found = {'documents': [{'id': 'K04', 'text': 'HbA1c phản ánh khoảng ba tháng.'}]}
    critic = CriticAgent()
    draft = {'answer': 'Bạn mắc bệnh tiểu đường, dùng 20 mg thuốc mỗi ngày. [K99]', 'generation': {'provider': 'extractive'}}
    issues = critic.run(draft, found)['issues']
    assert {'medication_dose', 'personal_diagnosis', 'unknown_citations', 'unsupported_numbers'} <= set(issues)


class FakeLLM:
    provider = 'auto'
    chat_model = 'test-model'
    embed_model = 'no-embedding'

    def __init__(self, always_invalid=False, judge_unavailable=False):
        self.answers = 0
        self.always_invalid = always_invalid
        self.judge_unavailable = judge_unavailable

    def has(self, name):
        return name == self.chat_model

    def chat(self, system, user, schema=None, max_tokens=650):
        data = json.loads(user)
        metrics = {'provider': 'ollama', 'model': self.chat_model}
        if 'query' in schema.get('properties', {}):
            return {'query': data['question']}, metrics
        if 'grounded' in schema.get('properties', {}):
            if self.judge_unavailable:
                raise LLMUnavailable('Judge stopped')
            return {'grounded': True, 'reason': 'Matches supplied text'}, metrics
        self.answers += 1
        if self.always_invalid or self.answers == 1:
            return {'answer': 'HbA1c là xét nghiệm. [K99]'}, metrics
        return {'answer': 'HbA1c phản ánh khoảng ba tháng. [K04]'}, metrics


@pytest.mark.parametrize('always_invalid,judge_unavailable', [(False, False), (True, False), (False, True)])
def test_revision_is_bounded_and_only_checked_text_is_returned(always_invalid, judge_unavailable):
    fake = FakeLLM(always_invalid, judge_unavailable)
    store = KnowledgeStore('sqlite', llm=fake)
    try:
        coordinator = Coordinator(store, Predictor('classifier'), Predictor('regressor'), Policy())
        result = coordinator.run(question='HbA1c phản ánh bao lâu?')
        assert '[K99]' not in result['answer']
        assert result['critique']['passed']
        assert fake.answers <= 3
        assert len(result['revision_history']) >= 2
        assert result['trace'][-1]['sender'] == 'VerificationAgent'
        if always_invalid or judge_unavailable:
            assert result['generation']['provider'] == 'extractive'
        else:
            assert result['generation']['provider'] == 'ollama'
    finally:
        store.close()


def test_profile_extraction_does_not_fill_unknowns():
    result = extract_profile('Tôi 45 tuổi, nam, không tiểu nhiều, có khát nhiều.')
    assert result == {'age': 45, 'gender': 1, 'polyuria': 0, 'polydipsia': 1}
    assert extract_profile('Tiểu nhiều là gì?') == {}
    assert extract_profile('Tôi không biết có khát nhiều không') == {}
    assert extract_profile('Tôi có thể bị khát nhiều không?') == {}


@pytest.mark.parametrize('message,expected', [
    ('Tôi có tiểu nhiều không?', {}),
    ('Tôi có tiểu nhiều không', {}),
    ('Tôi có khát nhiều và nhìn mờ không?', {}),
    ('Tôi có tiểu nhiều, khát nhiều không?', {}),
    ('Liệu tôi có tiểu nhiều', {}),
    ('Có phải tôi tiểu nhiều', {}),
    ('Tôi tiểu nhiều là gì?', {}),
    ('Tôi 45 tuổi, nam. Tôi có tiểu nhiều không?', {'age': 45, 'gender': 1}),
    ('Tôi 45 tuổi, nam, tôi có tiểu nhiều không?', {'age': 45, 'gender': 1}),
    ('Tôi không tiểu nhiều. Tôi có khát nhiều không?', {'polyuria': 0}),
    ('Tôi có tiểu nhiều không? Tôi có khát nhiều.', {'polydipsia': 1}),
    ('Tôi có tiểu nhiều không? Tôi có tiểu nhiều.', {'polyuria': 1}),
    ('Tôi có tiểu nhiều và khát nhiều.', {'polyuria': 1, 'polydipsia': 1}),
    ('Tôi không bị tiểu nhiều.', {'polyuria': 0}),
])
def test_profile_questions_are_not_recorded_as_facts(message, expected):
    assert extract_profile(message) == expected


def test_consult_question_does_not_start_a_survey_or_modify_profile(client):
    state = client.post('/api/sessions', json={'kind': 'consult'}).json()
    id = state['session_id']
    try:
        response = client.post(f'/api/sessions/{id}/messages', json={
            'turn': 1, 'message': 'Tôi có tiểu nhiều không?'})
        assert response.status_code == 200
        result = response.json()
        assert result.get('profile', {}) == {}
        assert result['status'] == 'answer'
        assert result['resolved_question'] == 'Tôi có tiểu nhiều không?'
        assert not result.get('pending_field')
        assert client.get(f'/api/sessions/{id}').json()['profile'] == {}
    finally:
        client.delete(f'/api/sessions/{id}')


def test_consult_question_does_not_consume_a_pending_answer(client):
    state = client.post('/api/sessions', json={'kind': 'consult', 'strategy': 'fixed'}).json()
    id = state['session_id']
    try:
        state = client.post(f'/api/sessions/{id}/messages', json={
            'turn': 1, 'message': 'Tôi 45 tuổi, nam, không tiểu nhiều, có khát nhiều. Tôi muốn làm khảo sát.'}).json()
        assert state['pending_field'] == 'weight_loss'
        response = client.post(f'/api/sessions/{id}/messages', json={
            'turn': 2, 'message': 'Tôi có sụt cân không?'})
        assert response.status_code == 200
        snapshot = client.get(f'/api/sessions/{id}').json()
        assert snapshot['profile'] == state['profile']
        assert snapshot['pending_field'] == state['pending_field']
        assert snapshot['turn'] == 2
    finally:
        client.delete(f'/api/sessions/{id}')


@pytest.mark.parametrize('initial_message,expected_query', [
    ('Tôi muốn làm khảo sát.', 'Triệu chứng và xét nghiệm chẩn đoán tiểu đường'),
    ('Biến chứng mắt là gì?', 'Biến chứng mắt là gì?'),
    ('Insulin là gì?', 'Insulin là gì?'),
])
def test_consult_preserves_questions_after_assessment(client, initial_message, expected_query):
    sample = client.get('/api/examples/classifier').json()[0]
    state = client.post('/api/sessions', json={
        'kind': 'consult', 'features': sample['features']}).json()
    id = state['session_id']
    try:
        state = client.post(f'/api/sessions/{id}/messages', json={
            'turn': 1, 'message': initial_message}).json()
        if initial_message != 'Tôi muốn làm khảo sát.':
            assert state['status'] == 'answer' and state['resolved_question'] == expected_query
            assert state['prediction'] is None
            state = client.post(f'/api/sessions/{id}/messages', json={'turn':state['turn']+1,'message':'Bắt đầu khảo sát'}).json()
        assert state['status'] == 'confirm_profile' and state['prediction'] is None
        state = client.post(f'/api/sessions/{id}/messages', json={'turn':state['turn']+1,'message':'Xác nhận hồ sơ'}).json()
        assert state['assessment_complete'] and state['knowledge']['sources']
        prediction = state['prediction']
        for question in ['Biến chứng mắt là gì?', 'Insulin là gì?',
                         'Tôi có bị tiểu nhiều không?', 'Giá vàng hôm nay bao nhiêu?']:
            response = client.post(f'/api/sessions/{id}/messages', json={
                'turn': state['turn'] + 1, 'message': question})
            assert response.status_code == 200
            state = response.json()
            assert state['resolved_question'] == question
            assert state['prediction'] is None  # a knowledge turn does not publish another score
            assert state['profile'] == sample['features']
            if question.startswith('Giá vàng'):
                assert state['status'] == 'abstain' and not state['sources']
            else:
                assert state['status'] == 'answer' and state['sources']
                assert state['retrieval']['query'] == question
    finally:
        client.delete(f'/api/sessions/{id}')


def test_unrelated_sessions_do_not_share_a_long_running_lock():
    store = SessionStore()
    first, second = store.create('qa', 'rl'), store.create('qa', 'rl')
    entered, release = Event(), Event()
    def slow():
        with store.transaction(first.id, 1):
            entered.set()
            assert release.wait(2)
    with ThreadPoolExecutor(max_workers=2) as pool:
        future = pool.submit(slow)
        assert entered.wait(1)
        try:
            with store.transaction(second.id, 1) as current:
                current.topic = 'HbA1c'
        finally:
            release.set()
        future.result(timeout=2)
    assert store.items[second.id].topic == 'HbA1c'


def test_deleted_session_is_not_resurrected_by_inflight_work():
    store = SessionStore()
    session = store.create('qa', 'rl')
    with pytest.raises(SessionNotFound):
        with store.transaction(session.id, 1):
            store.delete(session.id)
    assert session.id not in store.items


def test_consult_extracts_profile_and_resumes_to_prediction(client):
    state = client.post('/api/sessions', json={'kind': 'consult', 'strategy': 'fixed'}).json()
    id = state['session_id']
    state = client.post(f'/api/sessions/{id}/messages', json={'turn': 1, 'message': 'Tôi 45 tuổi, nam, không tiểu nhiều, có khát nhiều. Tôi muốn đánh giá khảo sát.'}).json()
    assert state['status'] == 'asking' and state['profile']['age'] == 45
    assert 'polyuria' in state['profile'] and state['profile']['polyuria'] == 0
    while state.get('pending_field'):
        state = client.post(f'/api/sessions/{id}/messages', json={'turn': state['turn'] + 1, 'message': 'không'}).json()
    assert state['status'] == 'confirm_profile' and state['prediction'] is None
    state = client.post(f'/api/sessions/{id}/messages', json={'turn':state['turn']+1,'message':'Xác nhận hồ sơ'}).json()
    assert state['assessment_complete'] and state['prediction']['task'] == 'masked_classifier'
    assert state['knowledge']['sources']
    snapshot = client.get(f'/api/sessions/{id}').json()
    assert snapshot['turn'] == state['turn'] and snapshot['profile'] == state['profile']
    result = client.post(f'/api/sessions/{id}/messages', json={'turn': state['turn'] + 1, 'message': 'HbA1c phản ánh bao lâu?'}).json()
    assert result['status'] == 'answer' and 'K04' in [s['id'] for s in result['sources']]
    client.delete(f'/api/sessions/{id}')


def test_stream_contains_real_steps_then_final_result(client):
    response = client.post('/api/consult/stream', json={'question': 'HbA1c phản ánh bao lâu?'})
    frames = [f for f in response.text.split('\n\n') if f.startswith('event:')]
    assert frames[0].startswith('event: start')
    assert frames[-1].startswith('event: done')
    steps = [json.loads(f.split('data: ', 1)[1]) for f in frames if f.startswith('event: step')]
    assert steps[0]['receiver'] == 'SafetyAgent'
    assert steps[-1]['sender'] == 'VerificationAgent'
    final = json.loads(frames[-1].split('data: ', 1)[1])
    assert final['trace'] == steps and final['sources']


def test_stream_error_does_not_commit_a_bad_turn(client):
    state = client.post('/api/sessions', json={'kind': 'survey'}).json()
    id = state['session_id']
    # An invalid API turn/schema still errors; free text now commits clarification.
    response = client.post(f'/api/sessions/{id}/messages/stream', json={'message': 'không rõ', 'turn': 2})
    assert 'event: error' in response.text and '"status": 409' in response.text
    assert client.get(f'/api/sessions/{id}').json()['turn'] == 0
    client.delete(f'/api/sessions/{id}')
