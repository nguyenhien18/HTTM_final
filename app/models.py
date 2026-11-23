"""NPZ inference uses trained MLP weights; no pickle or random fallback."""
import json
import math
import numpy as np
from .settings import ARTIFACTS

CLASS_FIELDS = ['age', 'gender', 'polyuria', 'polydipsia', 'weight_loss',
                'weakness', 'polyphagia', 'thrush', 'blurred_vision', 'itching',
                'irritability', 'delayed_healing', 'paresis', 'stiffness', 'alopecia', 'obesity']
REG_FIELDS = ['age', 'sex', 'bmi', 'bp', 's1', 's2', 's3', 's4', 's5', 's6']

class ValidationError(ValueError):
    pass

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
        with np.load(ARTIFACTS / f'{task}.npz', allow_pickle=False) as weights:
            self.weights = {k: weights[k].copy() for k in weights.files}

    def predict(self, features):
        x = vector(features, self.meta['fields'], self.task)
        a = (x - self.weights['mean']) / self.weights['scale']
        for i in range(3):
            a = a @ self.weights[f'w{i}'] + self.weights[f'b{i}']
            if i < 2:
                a = np.maximum(a, 0)
        value = float(a[0, 0])
        if self.task == 'classifier':
            score = float(1 / (1 + np.exp(-np.clip(value, -700, 700))))
            threshold = self.meta['threshold']
            return {'task': self.task, 'score': round(score, 6), 'threshold': threshold,
                    'label': int(score >= threshold),
                    'label_text': 'Lớp Positive của bộ dữ liệu' if score >= threshold else 'Lớp Negative của bộ dữ liệu',
                    'meaning': 'Điểm phân loại từ khảo sát Sylhet; chưa hiệu chuẩn thành nguy cơ cá nhân.',
                    'model': 'MLP 16–32–16–1'}
        value = value * self.meta['target_std'] + self.meta['target_mean']
        return {'task': self.task, 'prediction': round(value, 3), 'model': 'MLP 10–32–16–1',
                'meaning': 'Chỉ số tiến triển định lượng sau một năm của bộ Diabetes; không phải đường huyết, phần trăm hay chẩn đoán.'}
