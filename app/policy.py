"""Q-learning chooses answer/clarify/abstain; never medication or treatment."""
import numpy as np
from .settings import ARTIFACTS
ACTIONS=['answer','clarify','abstain']
def encode(scope,evidence,complete):return int(scope)*4+int(evidence)*2+int(complete)
def decode(s):return bool(s&4),bool(s&2),bool(s&1)
def rule(s):
    scope,evidence,complete=decode(s)
    return 2 if not scope or not evidence else (0 if complete else 1)
def step(s,a):
    scope,evidence,complete=decode(s)
    if a==1 and scope and evidence and not complete:return encode(scope,evidence,True),-.2,False
    reward=2. if a==rule(s) else -2.
    return s,reward,True
class Policy:
    def __init__(self):
        try:
            self.q=np.load(ARTIFACTS/'qtable.npy',allow_pickle=False)
            if self.q.shape != (8,3) or not np.isfinite(self.q).all(): raise ValueError('Q-table không hợp lệ')
        except (OSError, ValueError):
            self.q=None
    def choose(self,scope,evidence,complete):
        s=encode(scope,evidence,complete);a=int(self.q[s].argmax()) if self.q is not None else rule(s)
        return {'state':s,'action':ACTIONS[a],'q':self.q[s].round(5).tolist() if self.q is not None else None,
                'provider':'q_table' if self.q is not None else 'rules_fallback',
                'scope':'Môi trường điều phối hỏi đáp mô phỏng; không tối ưu kết quả điều trị.'}
