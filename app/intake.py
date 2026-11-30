"""Educational sequential questionnaire; scores refer only to the public survey.

The masked network was trained with missing inputs. Unknown fields are represented
by a mask, never silently passed to the original 16-variable classifier.
"""
import json
import hashlib
import re

import numpy as np

from .models import CLASS_FIELDS, ValidationError, ModelUnavailable, validate_network, vector
from .retrieval import normalize
from .settings import ARTIFACTS, RESULTS

FIELDS = ['polyuria', 'polydipsia', 'age', 'gender', 'weight_loss',
          'weakness', 'polyphagia', 'blurred_vision']
QUESTIONS = {
    'age': 'Bạn bao nhiêu tuổi? Nhập số nguyên từ 18 đến 100.',
    'gender': 'Giới tính theo cách mã hóa của bộ khảo sát: nam hay nữ?',
    'polyuria': 'Bạn có biểu hiện tiểu nhiều không?',
    'polydipsia': 'Bạn có biểu hiện khát nhiều không?',
    'weight_loss': 'Bạn có sụt cân đột ngột không?',
    'weakness': 'Bạn có cảm thấy mệt yếu không?',
    'polyphagia': 'Bạn có biểu hiện ăn nhiều hơn thường lệ không?',
    'blurred_vision': 'Bạn có biểu hiện nhìn mờ không?',
}
LABELS = {'age': 'Tuổi', 'gender': 'Giới tính', 'polyuria': 'Tiểu nhiều',
          'polydipsia': 'Khát nhiều', 'weight_loss': 'Sụt cân',
          'weakness': 'Mệt yếu', 'polyphagia': 'Ăn nhiều', 'blurred_vision': 'Nhìn mờ'}
BINS = 8
FINISH = len(FIELDS)
MIN_ANSWERS = 2
QUESTION_COST = .025


def validate_partial(features):
    if not isinstance(features, dict) or set(features) - set(CLASS_FIELDS):
        raise ValidationError('Thông tin khảo sát có trường không hợp lệ.')
    # This vector is only for validating known values, never for prediction.
    vector(dict.fromkeys(CLASS_FIELDS, 0) | {'age': 40} | features,
           CLASS_FIELDS, 'classifier')
    return features


def parse_answer(field, message):
    text = normalize(message).strip(' .!?')
    if field == 'age':
        match = re.fullmatch(r'(?:toi\s+|nam nay\s+)?(\d{1,3})(?:\s+tuoi(?:\s+roi)?)?', text)
        if not match:
            raise ValidationError('Hãy nhập tuổi bằng số nguyên, ví dụ: 40 hoặc tôi 40 tuổi.')
        value = int(match[1])
    elif field == 'gender':
        if text in ['nam', 'male', '1', 'toi la nam']:
            value = 1
        elif text in ['nu', 'female', '0', 'toi la nu']:
            value = 0
        else:
            raise ValidationError('Hãy trả lời nam hoặc nữ theo cách mã hóa của bộ khảo sát.')
    elif text in ['co', 'co a', 'co roi', 'toi co', 'bi roi', 'yes', '1']:
        value = 1
    elif text in ['khong', 'khong a', 'toi khong', 'khong co', 'chua', 'ko', 'no', '0']:
        value = 0
    else:
        raise ValidationError('Hãy trả lời có hoặc không. Câu trả lời chưa rõ chưa được ghi nhận.')
    validate_partial({field: value})
    return value


def mask_number(features):
    return sum(1 << i for i, field in enumerate(FIELDS) if field in features)


def state_id(mask, score):
    return mask * BINS + min(BINS - 1, int(float(score) * BINS))


def legal_actions(mask):
    actions = [i for i in range(len(FIELDS)) if not mask & (1 << i)]
    if mask.bit_count() >= MIN_ANSWERS:
        actions.append(FINISH)
    return actions


def outside_confidence_band(score, bounds):
    return score < bounds[0] or score > bounds[1]


class MaskedPredictor:
    def __init__(self):
        self.meta = json.loads((ARTIFACTS / 'masked_classifier.json').read_text(encoding='utf-8'))
        if type(self.meta.get('threshold')) not in (int,float) or not 0 < self.meta['threshold'] < 1:
            raise ValueError('Ngưỡng mô hình thiếu biến không hợp lệ.')
        self.version = hashlib.sha256((ARTIFACTS / 'masked_classifier.npz').read_bytes()).hexdigest()[:16]
        with np.load(ARTIFACTS / 'masked_classifier.npz', allow_pickle=False) as weights:
            self.weights = {k: weights[k].copy() for k in weights.files}
        validate_network(self.weights,[32,32,16,1],16)

    def scores(self, values, known):
        a = np.concatenate([((values - self.weights['mean']) / self.weights['scale']) * known, known], axis=1)
        for i in range(3):
            a = a @ self.weights[f'w{i}'] + self.weights[f'b{i}']
            if i < 2:
                a = np.maximum(a, 0)
        return 1 / (1 + np.exp(-np.clip(a[:, 0], -700, 700)))

    def predict(self, features, *, round_score=True):
        validate_partial(features)
        values = np.zeros((1, len(CLASS_FIELDS)))
        known = np.zeros_like(values)
        for field, value in features.items():
            i = CLASS_FIELDS.index(field)
            values[0, i], known[0, i] = value, 1
        score = float(self.scores(values, known)[0])
        if not np.isfinite(score):
            raise ModelUnavailable('Mô hình thiếu biến trả giá trị không hữu hạn.')
        label = int(score >= self.meta['threshold'])
        return {'task': 'masked_classifier', 'score': round(score, 6) if round_score else score, 'label': label,
                'label_text': ('Lớp Positive' if label else 'Lớp Negative') + ' của bộ khảo sát',
                'threshold': self.meta['threshold'], 'known_fields': list(features),
                'missing_fields': [f for f in CLASS_FIELDS if f not in features],
                'model': 'Masked MLP 32–32–16–1', 'model_version': self.version, 'used_features': dict(features),
                'meaning': 'Ước lượng nhãn khảo sát từ thông tin từng phần. Điểm chưa hiệu chuẩn thành nguy cơ cá nhân; không kết luận mắc hoặc không mắc bệnh.'}


class IntakeAgent:
    def __init__(self):
        self.model = MaskedPredictor()
        self.q = np.load(ARTIFACTS / 'intake_qtable.npy', allow_pickle=False)
        self.visits = np.load(ARTIFACTS / 'intake_visits.npy', allow_pickle=False)
        if self.q.shape != (256 * BINS, FINISH + 1) or not np.isfinite(self.q).all():
            raise ValueError('Q-table khảo sát không hợp lệ. Chạy scripts/train_intake.py.')
        if self.visits.shape != self.q.shape or not np.isfinite(self.visits).all() or np.any(self.visits < 0):
            raise ValueError('Bảng lượt thăm khảo sát không hợp lệ.')
        path = RESULTS / 'current_intake_metrics.json'
        if not path.is_file():
            path = RESULTS / 'intake_metrics.json'
        self.metrics = json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {}
        bounds = self.metrics.get('baseline_confidence_validation_selected')
        self.confidence_bounds = (tuple(bounds) if isinstance(bounds, list) and len(bounds) == 2
                                  and all(type(x) in (int, float) for x in bounds)
                                  and 0 <= bounds[0] < bounds[1] <= 1 else None)

    def run(self, features, strategy='rl'):
        if strategy == 'confidence' and self.confidence_bounds is None:
            raise ValidationError('Chưa có ngưỡng dừng từ tập kiểm định.')
        prediction = self.model.predict(features, round_score=strategy != 'confidence')
        score = prediction['score']
        mask = mask_number(features)
        state = state_id(mask, score)
        legal = legal_actions(mask)
        fallback = False
        if legal == [FINISH]:
            action, reason = FINISH, 'all_questions_answered'
        elif strategy == 'fixed':
            action = legal[0]
            reason = 'fixed_order'
        elif strategy == 'confidence':
            if FINISH not in legal:
                action, reason = legal[0], 'minimum_questions'
            elif outside_confidence_band(score, self.confidence_bounds):
                action = FINISH
                reason = 'score_below_band' if score < self.confidence_bounds[0] else 'score_above_band'
            else:
                action, reason = legal[0], 'score_inside_band'
        else:
            seen = [a for a in legal if self.visits[state, a] > 0]
            if seen:
                action = max(seen, key=lambda a: (self.q[state, a], -a))
            else:
                action = legal[0]
                fallback = True
            reason = 'unseen_state' if fallback else 'q_table'
        pending = None if action == FINISH else FIELDS[action]
        prediction['score'] = round(score, 6)
        result = {'state': state, 'action': 'finish' if pending is None else 'ask',
                'field': pending, 'question': QUESTIONS.get(pending),
                'strategy': strategy, 'decision_reason': reason, 'unseen_state_fallback': fallback,
                'answered': mask.bit_count(), 'maximum_questions': len(FIELDS),
                'prediction': prediction}
        if strategy == 'confidence':
            result['confidence_band'] = self.confidence_bounds
        else:
            result['q_values'] = {('finish' if a == FINISH else FIELDS[a]): round(float(self.q[state, a]), 5)
                                  for a in legal}
        return result

    def run_available(self, features, strategy='rl', skipped=()):
        """v3 chat: age first, explicit unknowns excluded; historical run is unchanged."""
        if 'age' not in features:
            if 'age' in skipped:
                return {'action': 'insufficient', 'field': None, 'question': None,
                        'decision_reason': 'age_required', 'strategy': strategy}
            return {'action': 'ask', 'field': 'age', 'question': QUESTIONS['age'],
                    'decision_reason': 'adult_applicability', 'strategy': strategy}
        prediction = self.model.predict(features)
        mask = mask_number(features)
        state = state_id(mask, prediction['score'])
        legal = [a for a in legal_actions(mask) if a == FINISH or FIELDS[a] not in skipped]
        if not legal:
            return {'action': 'insufficient', 'field': None, 'question': None,
                    'decision_reason': 'no_useful_questions', 'strategy': strategy}
        if strategy == 'fixed':
            action = legal[0]
        elif strategy == 'confidence':
            if self.confidence_bounds is None:
                raise ValidationError('Chưa có ngưỡng dừng từ tập kiểm định.')
            action = FINISH if FINISH in legal and outside_confidence_band(prediction['score'], self.confidence_bounds) else legal[0]
        else:
            seen = [a for a in legal if self.visits[state, a] > 0]
            action = max(seen, key=lambda a: (self.q[state, a], -a)) if seen else legal[0]
        return {'action': 'finish' if action == FINISH else 'ask',
                'field': None if action == FINISH else FIELDS[action],
                'question': None if action == FINISH else QUESTIONS[FIELDS[action]],
                'decision_reason': 'v3_age_first_available_actions', 'strategy': strategy,
                'answered': mask.bit_count(), 'maximum_questions': len(FIELDS)}

    def compare(self, sample):
        runs = []
        strategies = ('rl', 'confidence')
        truth = int(sample['truth'])
        for strategy in strategies:
            features, steps = {}, []
            decision = self.run(features, strategy)
            while decision['action'] == 'ask':
                field = decision['field']
                if field in features or len(steps) >= len(FIELDS):
                    raise RuntimeError('Chính sách khảo sát chọn một câu nhiều lần.')
                value = sample['features'][field]
                features[field] = value
                question = decision['question']
                decision = self.run(features, strategy)
                steps.append({'field': field, 'question': question, 'value': value,
                              'score_after': decision['prediction']['score']})
            runs.append({'strategy': strategy, 'question_count': len(steps), 'steps': steps,
                         'stop_reason': decision['decision_reason'], 'prediction': decision['prediction'],
                         'matches_label': decision['prediction']['label'] == truth})
        evaluation = self.metrics.get('evaluation', {})
        metrics = {
            name: {key: evaluation[name][key] for key in ('n', 'mean_questions', 'balanced_accuracy', 'mean_reward')}
            for name in strategies if name in evaluation
        }
        return {'test_id': sample['test_id'], 'truth': truth, 'runs': runs,
                'minimum_questions': MIN_ANSWERS, 'maximum_questions': len(FIELDS),
                'confidence_band': self.confidence_bounds, 'benchmark': metrics}
