import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
from app.policy import step,rule,ACTIONS
from app.settings import ARTIFACTS,RESULTS
def main():
    rng=np.random.default_rng(42);q=np.zeros((8,3));hist=[]
    for ep in range(10000):
        s=int(rng.integers(8));epsilon=max(.02,.3*.9995**ep);total=0
        for _ in range(3):
            a=int(rng.integers(3)) if rng.random()<epsilon else int(q[s].argmax())
            ns,r,done=step(s,a);q[s,a]+=.1*(r+(0 if done else .9*q[ns].max())-q[s,a]);total+=r;s=ns
            if done:break
        if ep%100==0:hist.append({'episode':ep,'reward':total,'epsilon':epsilon})
    np.save(ARTIFACTS/'qtable.npy',q)
    results=[]
    for seed in [101,202,303,404,505]:
        rg=np.random.default_rng(seed);starts=rg.integers(8,size=1000)
        row={'seed':seed}
        for name in ['q_learning','rule','random']:
            rewards=[];correct=0
            for s0 in starts:
                s=int(s0);total=0
                for _ in range(3):
                    a=int(q[s].argmax()) if name=='q_learning' else (rule(s) if name=='rule' else int(rg.integers(3)))
                    ns,r,done=step(s,a);total+=r;s=ns
                    if done:break
                rewards.append(total)
            row[name]={'mean_reward':float(np.mean(rewards)),'positive_episode_rate':float(np.mean(np.array(rewards)>0))}
        results.append(row)
    out={'episodes':10000,'alpha':.1,'gamma':.9,'seed':42,'actions':ACTIONS,'qtable':q.tolist(),
         'states':8,'evaluation':results,'history':hist,'policy_agreement_with_rule':float(np.mean(q.argmax(1)==[rule(s) for s in range(8)])),
         'limitation':'Reward và transitions do tác giả thiết kế; bài toán điều phối, không phải hiệu quả lâm sàng.'}
    (RESULTS/'policy_metrics.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8');print('Q-learning',out['policy_agreement_with_rule'],results[0])
if __name__=='__main__':main()
