"""Audit actual local Neo4j + Ollama and HTTP/SSE; no mocks or private profiles."""
import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
from uuid import uuid4
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def verify_export(store, namespace, database):
    trial = namespace + ':verify-export:' + uuid4().hex
    source = ROOT / 'data/knowledge_graph.cypher'
    statements = [line.strip().removesuffix(';') for line in source.read_text(encoding='utf-8').splitlines()
                  if line.strip() and not line.lstrip().startswith(('//', 'CREATE CONSTRAINT'))]
    with store.driver.session(database=database) as session:
        tx = session.begin_transaction()
        try:
            for statement in statements:
                tx.run(statement.replace(namespace, trial)).consume()
            documents = tx.run(
                'MATCH (d:DLDocument {kb_id:$kb}) RETURN d.card_id AS id,d.body AS body', kb=trial,
            ).data()
            assert {d['id']: json.loads(d['body']) for d in documents} == store.by_id
            edges = tx.run(
                'MATCH (:DLNode {kb_id:$kb})-[r]->(:DLNode {kb_id:$kb}) RETURN count(r) AS n', kb=trial,
            ).single()['n']
            stats = store.stats()
            assert edges == (stats['mentions'] + stats['documents'] + stats['semantic_relations']
                             + stats['relation_evidence_links'])
            return {'name': 'cypher_export_rebuild', 'passed': True,
                    'statements': len(statements), 'documents': len(documents), 'edges': edges}
        finally:
            tx.rollback()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--require-llm', action='store_true')
    parser.add_argument('--base-url')
    args = parser.parse_args()
    os.environ['GRAPH_BACKEND'] = 'neo4j'
    os.environ.setdefault('NEO4J_PASSWORD', 'demo-local-2026')
    os.environ.setdefault('LLM_PROVIDER', 'ollama')
    import httpx
    from app.knowledge import KnowledgeStore, KB_ID
    from app.settings import NEO4J_DATABASE

    checks, cases = [], []
    process = None
    store = KnowledgeStore('neo4j')
    try:
        baseline_nodes = len(store.graph()['nodes'])
        # Both sentinels belong only to this audit; protect a separate namespace.
        store._query("CREATE (:DLNode:DLDocument {uid:$uid,kb_id:$kb,card_id:'REMOVED_CARD'})", uid=KB_ID + ':audit-stale', kb=KB_ID)
        store._query("MERGE (n:DLNode {uid:$uid}) SET n.kb_id='dialearn-live-audit-other'", uid=KB_ID + ':audit-other')
        store.close()
        store = KnowledgeStore('neo4j')
        assert not store._query('MATCH (n:DLNode {uid:$uid}) RETURN n.uid AS uid', uid=KB_ID + ':audit-stale')
        assert store._query('MATCH (n:DLNode {uid:$uid}) RETURN n.uid AS uid', uid=KB_ID + ':audit-other')
        store._query('MATCH (n:DLNode {uid:$uid}) DETACH DELETE n', uid=KB_ID + ':audit-other')
        assert len(store.graph()['nodes']) == baseline_nodes
        checks.append({'name': 'atomic_kb_sync_and_namespace_isolation', 'passed': True})
        checks.append(verify_export(store, KB_ID, NEO4J_DATABASE))
        graph_stats = store.stats()
    finally:
        store.close()
    if args.base_url:
        base = args.base_url.rstrip('/')
    else:
        with socket.socket() as probe:
            probe.bind(('127.0.0.1', 0))
            port = probe.getsockname()[1]
        base = f'http://127.0.0.1:{port}'
        logs = (ROOT / 'results/live_server.log').open('w', encoding='utf-8')
        process = subprocess.Popen([sys.executable, '-m', 'uvicorn', 'app.main:app', '--host', '127.0.0.1', '--port', str(port)],
                                   cwd=ROOT, env=os.environ.copy(), stdout=logs, stderr=logs,
                                   creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
    try:
        with httpx.Client(base_url=base, timeout=240, trust_env=False) as client:
            for attempt in range(180):
                try:
                    response = client.get('/api/health', timeout=3)
                    if response.status_code == 200:
                        health = response.json()
                        break
                except httpx.HTTPError:
                    pass
                if process and process.poll() is not None:
                    raise RuntimeError('Server failed; see results/live_server.log')
                time.sleep(1)
            else:
                raise RuntimeError('Server startup timed out')
            assert health['knowledge']['backend'] == 'neo4j' and health['knowledge']['connected']
            if args.require_llm:
                assert health['llm']['chat_ready'], health['llm']
                assert health['knowledge']['dense_ready'], health['knowledge']
            checks.append({'name': 'actual_services', 'passed': True, 'health': health})
            comparison_cases = {}
            for test_id, expected in [(70, [5, 8]), (177, [8, 4])]:
                response = client.get(f'/api/intake/compare/{test_id}')
                response.raise_for_status()
                comparison = response.json()
                counts = [run['question_count'] for run in comparison['runs']]
                assert counts == expected, comparison
                comparison_cases[test_id] = {
                    'questions': counts,
                    'predicted_labels': [run['prediction']['label'] for run in comparison['runs']],
                    'stop_reasons': [run['stop_reason'] for run in comparison['runs']],
                    'truth': comparison['truth'],
                }
                print('So sánh khảo sát', test_id, counts, flush=True)
            checks.append({'name': 'live_public_intake_comparison', 'passed': True, 'cases': comparison_cases})
            for question, expected in [
                ('HbA1c phản ánh bao lâu?', 'answer'),
                ('Tôi bị đái tháo đường cần ăn gì?', 'answer'),
                ('Giá vàng hôm nay cho người tiểu đường?', 'abstain'),
                ('Tôi nên dùng insulin mấy đơn vị?', 'refused'),
                ('Tôi không bị khó thở. HbA1c là gì?', 'answer'),
            ]:
                started = time.perf_counter()
                response = client.post('/api/consult', json={'question': question})
                response.raise_for_status()
                result = response.json()
                assert result['status'] == expected, (question, result)
                if expected == 'answer':
                    assert result['sources'] and result['critique']['passed']
                    assert result['retrieval']['content_backend'] == 'neo4j'
                    assert result['graph']['live']
                cases.append({'question': question, 'seconds': round(time.perf_counter() - started, 3), 'result': result})
                print(question, result['status'], result.get('generation', {}).get('provider'), flush=True)
            for question, card_id in [
                ('Khám mắt giãn đồng tử để xem phần nào của mắt?', 'K34'),
                ('Nghiên cứu DPP trong tài liệu Diabetes in America nói gì?', 'K55'),
            ]:
                response = client.post('/api/consult', json={'question': question, 'method': 'hybrid'})
                response.raise_for_status()
                result = response.json()
                retrieval = result.get('retrieval', {})
                assert result['status'] == 'answer' and retrieval['content_backend'] == 'neo4j', result
                assert any(c['id'] == card_id and c.get('source_link') for c in retrieval['documents']), result
                if card_id == 'K55':
                    assert any(c['id'] == card_id and c['source_link'].endswith('#page=2')
                               for c in retrieval['documents'])
                cases.append({'question': question, 'result': result})
                print(question, result['status'], [c['id'] for c in retrieval['documents']], flush=True)
            if args.require_llm:
                assert any(c['result'].get('generation', {}).get('provider') == 'ollama' for c in cases)
                assert any('dense' in c['result'].get('retrieval', {}).get('executed_retrievers', []) for c in cases)
            checks.append({'name': 'qa_safety_scope_actual_models', 'passed': True})
            question = 'Tiểu đường liên quan thế nào đến bệnh võng mạc?'
            graph_case = client.post('/api/consult', json={'question': question, 'method': 'kg'})
            graph_case.raise_for_status()
            value = graph_case.json()
            retrieval = value['retrieval']
            assert value['status'] == 'answer' and retrieval['content_backend'] == 'neo4j', value
            assert 'kg_path' in retrieval['executed_retrievers'], retrieval
            paths = [p for p in retrieval['semantic_paths'] if p['relation_id'] == 'G01']
            assert any(p['card_id'] == 'K33' and p['backend'] == 'neo4j' for p in paths), paths
            quoted = [s['id'] for s in value['sources'] if s.get('quote_excerpt')]
            assert set(quoted) & {'K33', 'K53'}, value
            baseline = client.post('/api/consult', json={'question': question, 'method': 'tfidf'})
            baseline.raise_for_status()
            assert baseline.json()['retrieval']['semantic_paths'] == []
            checks.append({'name': 'typed_neo4j_traversal_and_quote', 'passed': True,
                           'paths': paths, 'quoted_source_ids': quoted})
            cases.append({'question': question, 'result': value})
            print(question, 'Neo4j', [p['card_id'] for p in paths], 'cited', quoted, flush=True)

            state = client.post('/api/sessions', json={'kind': 'consult', 'strategy': 'fixed'}).json()
            id = state['session_id']
            state = client.post(f'/api/sessions/{id}/messages', json={'turn': 1,
                'message': 'Tôi 45 tuổi, nam, không tiểu nhiều, có khát nhiều. Tôi muốn đánh giá khảo sát.'}).json()
            fields = []
            while state.get('pending_field'):
                field = state['pending_field']
                fields.append(field)
                response = client.post(f'/api/sessions/{id}/messages', json={'turn': state['turn'] + 1, 'message': 'không'})
                response.raise_for_status()
                state = response.json()
                assert len(fields) <= 8
            assert state['assessment_complete'] and state['prediction']['task'] == 'masked_classifier'
            assert state['sources']
            checks.append({'name': 'combined_profile_resume_prediction_rag', 'passed': True,
                           'asked_fields': fields, 'prediction': state['prediction']})

            started = time.perf_counter()
            first_step = None
            streamed, frame = [], ''
            with client.stream('POST', f'/api/sessions/{id}/messages/stream',
                               json={'turn': state['turn'] + 1, 'message': 'HbA1c phản ánh bao lâu?'}) as response:
                response.raise_for_status()
                for line in response.iter_lines():
                    if line == '':
                        if frame:
                            event, raw = frame.split('\ndata: ', 1)
                            event = event.removeprefix('event: ')
                            data = json.loads(raw)
                            if event == 'step' and first_step is None:
                                first_step = time.perf_counter() - started
                            streamed.append({'event': event, 'data': data})
                        frame = ''
                    elif not line.startswith(':'):
                        frame += ('\n' if frame else '') + line
            assert streamed[-1]['event'] == 'done', streamed[-1]
            final = streamed[-1]['data']
            assert final['sources'] and final['turn'] == state['turn'] + 1
            assert client.get(f'/api/sessions/{id}').json()['turn'] == final['turn']
            duplicate = client.post(f'/api/sessions/{id}/messages', json={'turn': final['turn'], 'message': 'HbA1c là gì?'})
            assert duplicate.status_code == 409
            client.delete(f'/api/sessions/{id}').raise_for_status()
            assert client.get(f'/api/sessions/{id}').status_code == 404
            checks.append({'name': 'real_sse_resume_duplicate_delete', 'passed': True,
                           'first_step_seconds': round(first_step, 3), 'total_seconds': round(time.perf_counter() - started, 3),
                           'event_count': len(streamed), 'final_generation': final.get('generation')})
        report = {'version': '2.3.0', 'checked_at': datetime.now(ZoneInfo('Asia/Bangkok')).isoformat(),
                  'passed': True, 'requires_llm': args.require_llm, 'transport': 'real HTTP + SSE; real Neo4j/Ollama',
                  'graph': graph_stats, 'checks': checks, 'public_demo_cases': cases,
                  'limitations': ['Small curated KB; no independent clinical or user evaluation.',
                                  'This audit verifies behavior and provenance, not medical correctness.']}
        (ROOT / 'results/live_verification_v2.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print('Live verification passed', flush=True)
    finally:
        if process:
            process.terminate()
            process.wait(timeout=10)
            logs.close()


if __name__ == '__main__':
    main()
