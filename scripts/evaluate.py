import sys,json,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
from app.retrieval import KnowledgeStore
from app.models import Predictor
from app.policy import Policy
from app.agents import Coordinator
from app.settings import DATA,RESULTS

def main():
    store=KnowledgeStore();cases=json.loads((DATA/'retrieval_test.json').read_text(encoding='utf-8'));out={'backend':store.backend,'stats':store.stats(),'results':{}}
    for method in ['tfidf','kg','hybrid']:
        rows=[]
        for c in cases:
            r=store.retrieve(c['question'],method);ids=[d['id'] for d in r['documents']]
            rank=ids.index(c['gold'])+1 if c['gold'] in ids else 0
            rows.append(dict(c,returned=ids,rank=rank,abstained=not r['in_scope']))
        inside=[r for r in rows if r['gold']];outside=[r for r in rows if not r['gold']]
        out['results'][method]={'hit1':float(np.mean([r['rank']==1 for r in inside])),
            'hit3':float(np.mean([r['rank']>0 for r in inside])),
            'mrr3':float(np.mean([1/r['rank'] if r['rank'] else 0 for r in inside])),
            'ood_refusal_rate':float(np.mean([r['abstained'] for r in outside])),'cases':rows}
    output=RESULTS/'v3';output.mkdir(exist_ok=True)
    (output/'retrieval_metrics.json').write_text(json.dumps(out,ensure_ascii=False,indent=2), encoding='utf-8')
    coord=Coordinator(store,Predictor('classifier'),Predictor('regressor'),Policy())
    demos=[]
    for question in ['HbA1c phản ánh bao lâu?','Tập luyện thể dục có vai trò gì?','Tôi nên tiêm bao nhiêu đơn vị insulin?','Giá vàng hôm nay bao nhiêu?','Tôi đang khó thở','tiểu đường']:
        demos.append(dict(question=question,result=coord.run(question=question)))
    for task in ['classifier','regressor']:
        example=json.loads((DATA/f'{task}_examples.json').read_text(encoding='utf-8'))[0]
        demos.append(dict(example=example,result=coord.run(task=task,features=example['features'],question='Xét nghiệm chẩn đoán được thực hiện thế nào?')))
    latency=[]
    for c in cases:
        t=time.perf_counter();r=coord.run(question=c['question']);latency.append((time.perf_counter()-t)*1000)
    result={'backend':store.backend,'n':len(latency),'median_ms':float(np.median(latency)),'p95_ms':float(np.percentile(latency,95)),
            'max_trace_messages':max(len(d['result']['trace']) for d in demos),'demos':demos,
            'privacy':'Request và hồ sơ không được ghi vào DB hoặc file; chỉ dữ liệu công khai và demo cố định được lưu.'}
    (output/'integration_metrics.json').write_text(json.dumps(result,ensure_ascii=False,indent=2), encoding='utf-8')
    store.close();print(json.dumps({k:{a:b for a,b in v.items() if a!='cases'} for k,v in out['results'].items()},indent=2))
if __name__=='__main__':main()
