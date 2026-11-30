"""Bounded, expiring in-memory sessions for a single-process localhost demo."""
from contextlib import contextmanager
from copy import deepcopy
from dataclasses import dataclass, field
from threading import RLock
from time import monotonic
from uuid import uuid4

from .intake import validate_partial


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
    evidence: dict = field(default_factory=dict)
    proposals: list = field(default_factory=list)
    skipped: set = field(default_factory=set)
    asked: list = field(default_factory=list)
    profile_version: int = 0
    confirmed_version: int | None = None
    prediction: dict | None = None
    applicability: dict = field(default_factory=lambda: {'eligible': None, 'reason': 'age_required'})
    assessment_state: str = 'not_started'
    sample_id: int | None = None
    sample_modified: bool = False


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



from .conversation import ConversationCoordinator
from .profile import extract_profile
