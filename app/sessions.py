"""Bounded, expiring in-memory sessions for a single-process localhost demo."""
from contextlib import contextmanager
from copy import deepcopy
from dataclasses import dataclass, field
from threading import RLock
from time import monotonic
from uuid import uuid4

from .agents import Context, NOTICE
from .intake import IntakeAgent, parse_answer, validate_partial
from .models import ValidationError
from .retrieval import in_domain, normalize
import re


class SessionNotFound(LookupError):
    pass


class TurnConflict(ValueError):
    pass


@dataclass
class Session:
    id: str = field(default_factory=lambda: str(uuid4()))
    kind: str = 'qa'
    strategy: str = 'rl'
    turn: int = 0
    touched: float = field(default_factory=monotonic)
    features: dict = field(default_factory=dict)
    pending: str | None = None
    topic: str = ''
    awaiting_topic: bool = False
    finished: bool = False
    assessment_active: bool = False
    original_question: str = ''
    history: list = field(default_factory=list)
    last_result: dict = field(default_factory=dict)


class SessionStore:
    def __init__(self, ttl=1800, capacity=200, clock=monotonic):
        self.ttl, self.capacity, self.clock = ttl, capacity, clock
        self.items = {}
        self.lock = RLock()
        self.session_locks = {}
        self.active = set()

    def _expire(self):
        now = self.clock()
        for key in [k for k, s in self.items.items() if k not in self.active and now - s.touched >= self.ttl]:
            del self.items[key]
            self.session_locks.pop(key, None)

    def create(self, kind, strategy, features=None):
        with self.lock:
            self._expire()
            if len(self.items) >= self.capacity:
                raise OverflowError('Đã đủ số phiên demo. Hãy kết thúc phiên cũ hoặc thử lại sau.')
            session = Session(kind=kind, strategy=strategy, touched=self.clock())
            if features is not None:
                session.features = dict(validate_partial(features))
                session.assessment_active = bool(features)
            self.items[session.id] = session
            self.session_locks[session.id] = RLock()
            return session

    @contextmanager
    def transaction(self, key, turn=None):
        # Hold only this session's lock across model calls, never the global registry.
        with self.lock:
            self._expire()
            if key not in self.items:
                raise SessionNotFound('Phiên không tồn tại hoặc đã hết hạn. Hãy bắt đầu phiên mới.')
            session_lock = self.session_locks[key]
        with session_lock:
            with self.lock:
                self._expire()
                if key not in self.items:
                    raise SessionNotFound('Phiên đã bị xóa hoặc hết hạn.')
                original = self.items[key]
                if turn is not None and turn != original.turn + 1:
                    raise TurnConflict('Lượt trả lời đã cũ hoặc bị gửi lặp. Hãy dùng trạng thái mới nhất.')
                current = deepcopy(original)
                self.active.add(key)
            try:
                yield current
                with self.lock:
                    if key not in self.items:
                        raise SessionNotFound('Phiên đã bị xóa trong khi xử lý.')
                    current.touched = self.clock()
                    if turn is not None:
                        current.turn = turn
                    self.items[key] = current
            finally:
                with self.lock:
                    self.active.discard(key)

    def delete(self, key):
        with self.lock:
            self.items.pop(key, None)
            self.session_locks.pop(key, None)

    def cleanup(self):
        with self.lock:
            self._expire()

    def clear(self):
        with self.lock:
            self.items.clear()
            self.session_locks.clear()


TOPICS = {
    'triệu chứng': ['trieu chung', 'bieu hien'],
    'xét nghiệm': ['xet nghiem', 'chan doan'],
    'ăn uống': ['an uong', 'dinh duong', 'khau phan', 'an gi', 'thuc don', 'thuc pham'],
    'vận động': ['van dong', 'tap luyen', 'the duc'],
    'HbA1c': ['hba1c', 'a1c'],
    'biến chứng': ['bien chung'],
    'insulin': ['insulin'],
    'đường huyết': ['duong huyet', 'glucose'],
}


class ConversationCoordinator:
    def __init__(self, coordinator):
        self.coordinator = coordinator
        self.intake = IntakeAgent()

    def _survey(self, session, ctx):
        decision = ctx.call('IntakeAgent', self.intake.run, session.features, session.strategy)
        session.pending = decision['field']
        session.finished = decision['action'] == 'finish'
        result = {'status': 'complete' if session.finished else 'asking',
                  'answer': decision['question'] or decision['prediction']['meaning'],
                  'intake_policy': {k: v for k, v in decision.items() if k != 'prediction'},
                  'pending_field': session.pending, 'profile': dict(session.features)}
        if session.finished:
            result['prediction'] = decision['prediction']
            result['knowledge'] = self.coordinator.evidence_answer(
                ctx, 'Triệu chứng và xét nghiệm chẩn đoán tiểu đường', profile=decision['prediction'])
            result['graph'] = result['knowledge']['graph']
        return result

    def welcome(self, session):
        if session.kind == 'consult':
            return {'status': 'ready', 'answer': 'Bạn có thể hỏi kiến thức hoặc mô tả thông tin để làm khảo sát minh họa, ví dụ: Tôi 45 tuổi, nam, có tiểu nhiều. Tôi muốn đánh giá khảo sát.',
                    'sources': [], 'profile': dict(session.features), 'notice': NOTICE, 'trace': []}
        if session.kind == 'qa':
            return {'status': 'ready', 'answer': 'Bạn muốn tìm hiểu chủ đề nào về tiểu đường? Có thể hỏi triệu chứng, xét nghiệm, ăn uống hoặc vận động.',
                    'sources': [], 'notice': NOTICE, 'trace': []}
        ctx = Context()
        result = self._survey(session, ctx)
        result = ctx.call('VerificationAgent', self.coordinator.verification.run, result)
        return result | {'trace': ctx.trace, 'request_id': ctx.request_id}

    def run(self, session, message, method='hybrid', on_event=None):
        if session.kind == 'consult':
            result = self._consult(session, message, method, on_event)
            session.history = (session.history + [{'role': 'user', 'content': message},
                                                  {'role': 'assistant', 'content': result['answer']}])[-12:]
            return result
        if session.kind == 'qa':
            return self._qa(session, message, method, on_event)
        ctx = Context(on_event=on_event)
        safety = ctx.call('SafetyAgent', self.coordinator.safety.run, message)
        if safety['status'] != 'ok':
            # Do not consume the pending questionnaire answer on a safety interruption.
            result = dict(safety, pending_field=session.pending, profile=dict(session.features))
        else:
            if session.finished:
                raise ValidationError('Khảo sát đã hoàn tất. Hãy bắt đầu phiên mới để làm lại.')
            value = parse_answer(session.pending, message)
            session.features[session.pending] = value
            result = self._survey(session, ctx)
        result = ctx.call('VerificationAgent', self.coordinator.verification.run, result)
        return result | {'trace': ctx.trace, 'request_id': ctx.request_id}

    def _qa(self, session, message, method, on_event=None, prediction=None):
        text = normalize(message)
        priority = ['HbA1c', 'insulin', 'đường huyết'] + [name for name in TOPICS if name not in {'HbA1c', 'insulin', 'đường huyết'}]
        topic = next((name for name in priority if any(alias in text for alias in TOPICS[name])), '')
        resolved = message
        if session.awaiting_topic and topic:
            resolved = f'Tiểu đường: {message}'
        elif session.topic and not topic and (text.strip(' .!?') in [
                'bao lau', 'no phan anh bao lau', 'tai sao vay', 'the con no', 'no la gi']
                or re.match(r'^(con |the con |no |vay |nhu the |cai nay |dieu nay )', text)):
            # Resolve only explicit follow-ups. An unrelated new question stands alone.
            resolved = f'{session.topic}: {message}'
        # Coordinator checks safety on the complete resolved question before retrieval.
        result = self.coordinator.run(question=resolved, method=method, on_event=on_event, partial_prediction=prediction)
        result['resolved_question'] = resolved
        session.awaiting_topic = result['status'] == 'clarify'
        if result['status'] == 'answer':
            session.topic = topic or session.topic
        return result | {'topic': session.topic}

    def _consult(self, session, message, method, on_event):
        ctx = Context(on_event=on_event)
        safety = ctx.call('SafetyAgent', self.coordinator.safety.run, message)
        if safety['status'] != 'ok':
            result = dict(safety, pending_field=session.pending, profile=dict(session.features))
            result = ctx.call('VerificationAgent', self.coordinator.verification.run, result)
            return result | {'trace': ctx.trace, 'request_id': ctx.request_id}
        features = extract_profile(message)
        if features and session.finished:
            session.finished = False
            session.original_question = message
        wants_assessment = bool(features or session.assessment_active and not session.finished or re.search(r'nguy co|khao sat|sang loc|danh gia|toi co bi', normalize(message)))
        if session.pending:
            if session.pending not in features:
                features[session.pending] = parse_answer(session.pending, message)
            wants_assessment = True
        decision = None
        if wants_assessment and not session.finished:
            if not session.original_question:
                session.original_question = message
            session.assessment_active = True
            session.features.update(features)
            decision = ctx.call('IntakeAgent', self.intake.run, session.features, session.strategy)
            session.pending = decision['field']
            session.finished = decision['action'] == 'finish'
            if not session.finished:
                result = {'status': 'asking', 'answer': decision['question'], 'pending_field': session.pending,
                          'profile': dict(session.features), 'intake_policy': {k: v for k, v in decision.items() if k != 'prediction'}}
                result = ctx.call('VerificationAgent', self.coordinator.verification.run, result)
                return result | {'trace': ctx.trace, 'request_id': ctx.request_id}
        if session.finished:
            prediction = self.intake.model.predict(session.features)
            question = session.original_question if decision is not None else message
            # Supply general knowledge only when completing an assessment without
            # a domain question. Later messages must keep their requested subject.
            if decision is not None and not in_domain(question):
                question = 'Triệu chứng và xét nghiệm chẩn đoán tiểu đường'
            result = self._qa(session, question, method, on_event, prediction)
            result.update(profile=dict(session.features), pending_field=None, assessment_complete=True)
            if decision is not None:
                result['intake_policy'] = {k: v for k, v in decision.items() if k != 'prediction'}
        else:
            result = self._qa(session, message, method, on_event)
        result['trace'] = ctx.trace + result['trace']
        result['request_id'] = ctx.request_id
        return result


PROFILE_ALIASES = {
    'polyuria': ['tieu nhieu'], 'polydipsia': ['khat nhieu'], 'weight_loss': ['sut can'],
    'weakness': ['met yeu', 'met moi'], 'polyphagia': ['an nhieu'], 'blurred_vision': ['nhin mo'],
    'thrush': ['nhiem nam'], 'itching': ['ngua'], 'irritability': ['de kich thich'],
    'delayed_healing': ['cham lanh', 'lau lanh'], 'paresis': ['liet mot phan'],
    'stiffness': ['cung co'], 'alopecia': ['rung toc'], 'obesity': ['beo phi'],
}

PROFILE_QUESTION = re.compile(
    r'\?|\b(?:lieu|co phai|tai sao|vi sao|the nao|la gi|bao nhieu|may tuoi)\b'
    r'|\b(?:khong|chua|a|ha|nhi)(?:\s+(?:a|ha|nhi|vay|the|bac si))*\s*[.!;,]*$'
)


def extract_profile(message):
    """Extract explicitly stated facts only; unknown features stay unknown."""
    text = normalize(message)
    features = {}
    if not re.search(r'\b(toi|minh|em|benh nhan|\d+\s*tuoi)\b', text):
        return features
    for sentence in re.split(r'(?<=[.!?;])', text):
        question = bool(PROFILE_QUESTION.search(sentence))
        for statement in re.split(r'(?<=,)', sentence):
            if PROFILE_QUESTION.search(statement):
                continue
            age = re.search(r'\b(\d{1,3})\s*tuoi\b', statement)
            if age:
                features['age'] = int(age[1])
            gender = re.search(r'(?:^|gioi tinh|toi la|\d{1,3}\s*tuoi)\s*(nam|nu)\b', statement)
            if gender:
                features['gender'] = int(gender[1] == 'nam')
            # A question may enumerate symptoms across commas. Keep separately
            # stated demographics, but never turn that list into symptom facts.
            if question:
                continue
            for field, aliases in PROFILE_ALIASES.items():
                for alias in aliases:
                    found = re.search(r'\b' + alias + r'\b', statement)
                    if not found:
                        continue
                    prefix = statement[max(0, found.start() - 30):found.start()]
                    negative = re.search(r'\b(khong|chua)\s+(?:(?:bi|co|thay|cam thay)\s+){0,3}$', prefix)
                    if re.search(r'co le|co the|khong chac|khong biet|khong ro|neu toi', prefix):
                        continue
                    features[field] = 0 if negative else 1
                    break
    return dict(validate_partial(features))
