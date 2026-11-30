"""NPZ inference uses trained MLP weights; no pickle or random fallback."""
import json
import math
import hashlib
import numpy as np
from .settings import ARTIFACTS

CLASS_FIELDS = ['age', 'gender', 'polyuria', 'polydipsia', 'weight_loss',
                'weakness', 'polyphagia', 'thrush', 'blurred_vision', 'itching',
                'irritability', 'delayed_healing', 'paresis', 'stiffness', 'alopecia', 'obesity']
REG_FIELDS = ['age', 'sex', 'bmi', 'bp', 's1', 's2', 's3', 's4', 's5', 's6']

class ValidationError(ValueError):
    pass


class ModelUnavailable(RuntimeError):
    pass


def validate_network(weights, dimensions, input_fields):
    for key in ['mean','scale']:
        if key not in weights or weights[key].shape != (input_fields,) or not np.isfinite(weights[key]).all():
            raise ValueError('Scaler artifact không hợp lệ.')
    if np.any(weights['scale'] <= 0):
        raise ValueError('Scaler phải có scale dương.')
    for i,(n,m) in enumerate(zip(dimensions,dimensions[1:])):
        if (weights.get(f'w{i}',np.empty(0)).shape != (n,m) or weights.get(f'b{i}',np.empty(0)).shape != (m,)
                or not np.isfinite(weights[f'w{i}']).all() or not np.isfinite(weights[f'b{i}']).all()):
            raise ValueError('Trọng số mạng không hợp lệ.')

def vector(payload, fields, task):
    if not isinstance(payload, dict):
        raise ValidationError('features phải là một đối tượng JSON.')
    missing = [k for k in fields if k not in payload]
    extra = [k for k in payload if k not in fields]
    if missing or extra:
        raise ValidationError(f'Trường thiếu: {missing}; trường không hợp lệ: {extra}')
    vals = []
    for k in fields:
        v = payload[k]
        try:
            finite = math.isfinite(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else False
        except (OverflowError, TypeError):
            finite = False
        if not finite:
            raise ValidationError(f'{k}: cần số hữu hạn, không nhận true/false hoặc chuỗi.')
        if task == 'classifier':
            if k == 'age' and not (18 <= v <= 100 and int(v) == v):
                raise ValidationError('age phải là số nguyên từ 18 đến 100.')
            if k != 'age' and v not in (0, 1):
                raise ValidationError(f'{k} chỉ nhận 0 hoặc 1.')
        else:
            bounds = {'age': (18, 100), 'sex': (1, 2), 'bmi': (10, 70), 'bp': (40, 180),
                      's1': (20, 500), 's2': (5, 400), 's3': (5, 150), 's4': (0.5, 30),
                      's5': (0, 10), 's6': (20, 300)}
            if not bounds[k][0] <= v <= bounds[k][1] or (k == 'sex' and v not in (1, 2)):
                raise ValidationError(f'{k} ngoài miền dữ liệu demo {bounds[k]}.')
        vals.append(float(v))
    return np.array([vals])

class Predictor:
    def __init__(self, task):
        self.task = task
        self.meta = json.loads((ARTIFACTS / f'{task}.json').read_text(encoding='utf-8'))
        self.version = hashlib.sha256((ARTIFACTS / f'{task}.npz').read_bytes()).hexdigest()[:16]
        with np.load(ARTIFACTS / f'{task}.npz', allow_pickle=False) as weights:
            self.weights = {k: weights[k].copy() for k in weights.files}
        fields = CLASS_FIELDS if task == 'classifier' else REG_FIELDS
        if self.meta['fields'] != fields:
            raise ValueError('Schema mô hình không khớp đặc trưng huấn luyện.')
        if task == 'classifier' and (type(self.meta.get('threshold')) not in (int,float) or not 0 < self.meta['threshold'] < 1):
            raise ValueError('Ngưỡng mô hình không hợp lệ.')
        if task == 'regressor' and (not math.isfinite(self.meta['target_mean']) or not math.isfinite(self.meta['target_std']) or self.meta['target_std'] <= 0):
            raise ValueError('Thang đích hồi quy không hợp lệ.')
        validate_network(self.weights,[len(fields),32,16,1],len(fields))
        members=self.meta.get('ensemble_members',1)
        if type(members) is not int or not 1<=members<=16 or (members>1 and task!='classifier'):
            raise ValueError('Ensemble metadata không hợp lệ.')
        if members>1:
            for i,(n,m) in enumerate(zip([len(fields),32,16],[32,16,1])):
                w,b=self.weights.get(f'ensemble_w{i}'),self.weights.get(f'ensemble_b{i}')
                if w is None or b is None or w.shape!=(members,n,m) or b.shape!=(members,m) or not np.isfinite(w).all() or not np.isfinite(b).all():
                    raise ValueError('Trọng số ensemble không hợp lệ.')

    def predict(self, features):
        x = vector(features, self.meta['fields'], self.task)
        a = (x - self.weights['mean']) / self.weights['scale']
        ensemble=self.meta.get('ensemble_members',1)>1
        if ensemble:
            a=np.broadcast_to(a,(self.meta['ensemble_members'],*a.shape)).copy()
        for i in range(3):
            a = a @ self.weights[f'ensemble_w{i}'] + self.weights[f'ensemble_b{i}'][:,None,:] if ensemble else a @ self.weights[f'w{i}'] + self.weights[f'b{i}']
            if i < 2:
                a = np.maximum(a, 0)
        value = float(a[0, 0, 0]) if ensemble else float(a[0, 0])
        if not np.isfinite(a).all():
            raise ModelUnavailable('Mô hình trả giá trị không hữu hạn; không công bố điểm.')
        if self.task == 'classifier':
            score = float(np.mean(1/(1+np.exp(-np.clip(a[:,0,0],-700,700))))) if ensemble else float(1 / (1 + np.exp(-np.clip(value, -700, 700))))
            threshold = self.meta['threshold']
            return {'task': self.task, 'score': round(score, 6), 'threshold': threshold,
                    'label': int(score >= threshold),
                    'label_text': 'Lớp Positive của bộ dữ liệu' if score >= threshold else 'Lớp Negative của bộ dữ liệu',
                    'meaning': 'Điểm phân loại từ khảo sát Sylhet; chưa hiệu chuẩn thành nguy cơ cá nhân.',
                    'model': self.meta.get('model','MLP 16–32–16–1'), 'training_release':self.meta.get('training_release','original'), 'model_version': self.version, 'used_features': dict(features), 'known_fields': list(features), 'missing_fields': []}
        value = value * self.meta['target_std'] + self.meta['target_mean']
        return {'task': self.task, 'prediction': round(value, 3), 'model': 'MLP 10–32–16–1', 'model_version': self.version,
                'meaning': 'Chỉ số tiến triển định lượng sau một năm của bộ Diabetes; không phải đường huyết, phần trăm hay chẩn đoán.'}
