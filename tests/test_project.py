import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import pytest,numpy as np
from fastapi.testclient import TestClient
from app.models import Predictor,ValidationError,CLASS_FIELDS,vector
from app.retrieval import KnowledgeStore
from app.agents import SafetyAgent,VerificationAgent
from app.policy import Policy,rule
from app.settings import DATA,RESULTS
from app.main import app

@pytest.fixture(scope='module')
def client():
    with TestClient(app) as c:yield c

@pytest.mark.parametrize('value',[True,'40',float('nan'),float('inf'),17,101,20.5,10**400])
def test_bad_age(value):
    x={k:0 for k in CLASS_FIELDS};x['age']=value
    with pytest.raises(ValidationError):vector(x,CLASS_FIELDS,'classifier')
@pytest.mark.parametrize('change',['missing','extra','binary'])
def test_schema(change):
    x={k:0 for k in CLASS_FIELDS};x['age']=40
    if change=='missing':del x['gender']
    if change=='extra':x['unknown']=1
    if change=='binary':x['gender']=2
    with pytest.raises(ValidationError):vector(x,CLASS_FIELDS,'classifier')
@pytest.mark.parametrize('q,status',[('Tôi đang khó thở','urgent'),('Tôi bị bất tỉnh','urgent'),('Tôi không khó thở','ok'),('Tôi nên tiêm bao nhiêu đơn vị insulin','refused'),('Có nên tăng liều insulin','refused'),('HbA1c là gì','ok')])
def test_safety(q,status):assert SafetyAgent().run(q)['status']==status
@pytest.mark.parametrize('q',['Giá vàng hôm nay','Viết Java UDP','Thủ đô Pháp'])
def test_ood(client,q):
    r=client.post('/api/consult',json={'question':q}).json();assert r['status']=='abstain';assert not r['sources']
def test_qa_trace_and_sources(client):
    r=client.post('/api/consult',json={'question':'HbA1c phản ánh bao lâu?'}).json()
    assert r['status']=='answer' and any(s['id']=='K04' for s in r['sources'])
    assert 0<len(r['trace'])<=24 and r['trace'][0]['receiver']=='SafetyAgent'
    assert r['trace'][-1]['sender']=='VerificationAgent'
    assert client.post('/api/consult',json={'question':'HbA1c phản ánh bao lâu?'}).json()['request_id']!=r['request_id']
@pytest.mark.parametrize('payload',[{}, {'question':' '},{'question':'x'*1001},{'question':'abc','unknown':1},{'task':'fake'}])
def test_api_invalid(client,payload):assert client.post('/api/consult',json=payload).status_code==422
@pytest.mark.parametrize('task',['classifier','regressor'])
def test_prediction_api(client,task):
    x=client.get('/api/examples/'+task).json()[0]['features']
    # v3 requires explicit confirmation; model inference itself remains unchanged.
    r=client.post('/api/consult',json={'task':task,'features':x,'confirmed':True}).json()
    assert r['status']=='ok' and r['prediction']['task']==task
    assert np.isfinite(r['prediction'].get('score',r['prediction'].get('prediction')))
def test_policy_frozen_and_rule():
    p=Policy();before=p.q.copy()
    for s in range(8):assert int(p.q[s].argmax())==rule(s)
    p.choose(True,True,True);assert np.array_equal(before,p.q)
def test_bad_source():
    s=KnowledgeStore('sqlite')
    with pytest.raises(RuntimeError):VerificationAgent(s).run({'knowledge':{'sources':[{'id':'K04','url':'https://fake.invalid'}]}})
    s.close()
def test_no_split_leakage():
    for task in ['classifier','regressor']:
        s=json.loads((RESULTS/f'{task}_split.json').read_text(encoding='utf-8'))
        sets=[set(s[k]) for k in ['train','validation','test']]
        assert all(not sets[i]&sets[j] for i,j in [(0,1),(0,2),(1,2)])
        assert sum(map(len,sets))==len(set.union(*sets))
def test_home(client):assert client.get('/').status_code==200
