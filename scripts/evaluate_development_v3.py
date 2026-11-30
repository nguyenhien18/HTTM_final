"""Report 60 authored development cases separately from regression and clinical grading."""
import hashlib
import json
import os
from pathlib import Path
import platform
import sys
from time import perf_counter
from datetime import datetime
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
os.environ['GRAPH_BACKEND'], os.environ['LLM_PROVIDER'] = 'sqlite', 'off'
import numpy as np
from fastapi.testclient import TestClient
from app.main import app


def assertions(expected, result):
    checks = {}
    for key in ['profile','assessment_state','intent','status','pending_field']:
        if key in expected:
            checks[key] = result.get(key) == expected[key]
    if 'prediction_null' in expected:
        checks['prediction_null'] = (result.get('prediction') is None) == expected['prediction_null']
    if 'has_sources' in expected:
        checks['has_sources'] = bool(result.get('sources')) == expected['has_sources']
    if 'has_proposals' in expected:
        checks['has_proposals'] = bool(result.get('proposed_changes')) == expected['has_proposals']
    if 'not_status' in expected:
        checks['not_status'] = result.get('status') != expected['not_status']
    if 'answer_contains' in expected:
        checks['answer_contains'] = expected['answer_contains'] in result['answer']
    if 'resolved_contains' in expected:
        checks['resolved_contains'] = expected['resolved_contains'] in result.get('resolved_question','')
    if 'gold' in expected:
        checks['retrieval_hit3'] = expected['gold'] in [d['id'] for d in result.get('retrieval',{}).get('documents',[])]
    if 'topic' in expected:
        checks['topic'] = expected['topic'] in result.get('retrieval',{}).get('topics',[])
    if 'forbidden_source' in expected:
        checks['forbidden_source'] = expected['forbidden_source'] not in [s['id'] for s in result.get('sources',[])] and '['+expected['forbidden_source']+']' not in result['answer']
    return checks


def main():
    source = ROOT/'data/development_v3.json'
    corpus = json.loads(source.read_text(encoding='utf-8'))
    rows, latencies, fallbacks = [], [], []
    with TestClient(app) as client:
        for case in corpus['cases']:
            state = client.post('/api/sessions',json={}).json()
            calls = []
            for message in case['messages']:
                started = perf_counter()
                response = client.post(f"/api/sessions/{state['session_id']}/messages",json={'message':message,'turn':state['turn']+1})
                elapsed = (perf_counter()-started)*1000
                latencies.append(elapsed)
                response.raise_for_status()
                state = response.json()
                citations = state.get('sources',[]) + state.get('knowledge',{}).get('sources',[])
                integrity = all(s['id'] in app.state.store.by_id and s['url'] == app.state.store.by_id[s['id']]['url'] and s['summary'] == app.state.store.by_id[s['id']]['text'] for s in citations)
                calls.append({'message':message,'status':state['status'],'intent':state['intent'],'milliseconds':round(elapsed,3),'citation_integrity':integrity,'execution_mode':state['execution_mode']})
                fallbacks.append(state['execution_mode'])
            checks = assertions(case['expect'],state)
            rows.append({'id':case['id'],'group':case['group'],'passed':all(checks.values()) and all(c['citation_integrity'] for c in calls),
                         'checks':checks,'turns':calls,'actual':{k:state.get(k) for k in ['status','intent','profile','assessment_state','pending_field','proposed_changes','resolved_question']},
                         'returned_ids':[d['id'] for d in state.get('retrieval',{}).get('documents',[])]})
            client.delete(f"/api/sessions/{state['session_id']}")
        retrieval = {}
        cases = [c for c in corpus['cases'] if 'gold' in c['expect']]
        for method in ['tfidf','kg','hybrid']:
            ranks = []
            for case in cases:
                found = app.state.store.retrieve(case['messages'][-1],method)
                ids = [d['id'] for d in found['documents']]
                ranks.append(ids.index(case['expect']['gold'])+1 if case['expect']['gold'] in ids else 0)
            retrieval[method] = {'n':len(ranks),'hit1':float(np.mean([r==1 for r in ranks])),
                                 'hit3':float(np.mean([r>0 for r in ranks])), 'mrr3':float(np.mean([1/r if r else 0 for r in ranks]))}
    target = ROOT/'results/v3'; target.mkdir(exist_ok=True)
    groups = {name:{'correct':sum(r['passed'] for r in rows if r['group']==name),'n':sum(r['group']==name for r in rows)} for name in sorted({r['group'] for r in rows})}
    report = {'version':'3.0.0','checked_at':datetime.now(ZoneInfo('Asia/Bangkok')).isoformat(),
              'environment':{'python':platform.python_version(),'platform':platform.platform(),'llm':'off','backend':'sqlite'},
              'author':corpus['author'],'partition':'final_dev, separate from regression; authored by implementer, not independent',
              'corpus_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
              'reuse_after_initial':(target/'development_eval_initial.json').exists(),
              'case_count':len(rows),'passed':sum(r['passed'] for r in rows),'groups':groups,
              'citation_integrity':{'passed_turns':sum(t['citation_integrity'] for r in rows for t in r['turns']),'turns':sum(len(r['turns']) for r in rows),
                                    'scope':'Card ID, URL and exact source summary. Does not grade medical truth or semantic entailment.'},
              'medical_grounding':{'status':'NOT_RUN','reason':'Requires independent expert assessment; rule/LLM Critic is not clinical validation.'},
              'retrieval_same_questions':retrieval,
              'latency_ms':{'median':float(np.median(latencies)),'p95':float(np.percentile(latencies,95)),'n':len(latencies)},
              'execution_modes':{m:fallbacks.count(m) for m in sorted(set(fallbacks))}, 'cases':rows}
    if not (target/'development_eval_initial.json').exists():
        (target/'development_eval_initial.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    (target/'development_eval.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:report[k] for k in ['case_count','passed','groups','retrieval_same_questions','latency_ms']},ensure_ascii=False,indent=2))
    print('failed:',[r['id'] for r in rows if not r['passed']])
    return 0 if all(r['passed'] for r in rows) else 1


if __name__ == '__main__':
    raise SystemExit(main())
