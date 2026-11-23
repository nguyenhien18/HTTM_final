"""FastAPI entry point for the single-process educational application."""
import json
import asyncio
from queue import Queue, Empty
from threading import Event, Thread
from contextlib import suppress
from contextlib import asynccontextmanager
from typing import Literal
from uuid import UUID

from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field

from .agents import Coordinator, MAX_TRACE_MESSAGES
from .models import Predictor, ValidationError
from .policy import Policy
from .retrieval import KnowledgeStore
from .sessions import ConversationCoordinator, SessionNotFound, SessionStore, TurnConflict
from .settings import DATA, RESULTS, ROOT
from .llm import Ollama


@asynccontextmanager
async def lifespan(application):
    application.state.llm = Ollama()
    store = KnowledgeStore(llm=application.state.llm)
    cleanup = None
    try:
        application.state.store = store
        application.state.coordinator = Coordinator(store, Predictor('classifier'), Predictor('regressor'), Policy())
        application.state.conversation = ConversationCoordinator(application.state.coordinator)
        application.state.sessions = SessionStore()
        async def expire_sessions():
            while True:
                await asyncio.sleep(60)
                application.state.sessions.cleanup()
        cleanup = asyncio.create_task(expire_sessions())
        yield
    finally:
        if cleanup:
            cleanup.cancel()
            with suppress(asyncio.CancelledError):
                await cleanup
            application.state.sessions.clear()
        store.close()


app = FastAPI(title='DiaLearn MAS', version='2.3.0', lifespan=lifespan)
app.mount('/static', StaticFiles(directory=ROOT / 'app/static'), name='static')
Method = Literal['hybrid', 'tfidf', 'kg', 'dense']


class ConsultRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    question: str = Field(default='', max_length=1000)
    task: Literal['qa', 'classifier', 'regressor'] = 'qa'
    method: Method = 'hybrid'
    features: dict | None = None


class SessionRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    kind: Literal['qa', 'survey', 'consult'] = 'qa'
    strategy: Literal['rl', 'fixed', 'confidence'] = 'rl'
    features: dict | None = None


class MessageRequest(BaseModel):
    model_config = ConfigDict(extra='forbid', str_strip_whitespace=True)
    message: str = Field(min_length=1, max_length=1000)
    turn: int = Field(ge=1, strict=True)
    method: Method = 'hybrid'


@app.get('/')
def index():
    return FileResponse(ROOT / 'app/static/index.html')


@app.get('/api/health')
def health():
    if app.state.llm.provider != 'off':
        app.state.llm.refresh()
    return {'status': 'ok', 'version': app.version, 'knowledge': app.state.store.stats(),
            'models': 'trained NPZ, including masked MLP', 'policy': 'trained QA and intake Q-tables',
            'session_ttl_seconds': app.state.sessions.ttl, 'max_trace_messages': MAX_TRACE_MESSAGES,
            'llm': app.state.llm.status(),
            'workflow': {'max_retrieval_rounds': 2, 'max_revisions': 2, 'state': 'RAM, per-session transaction'}}


@app.get('/api/knowledge')
def knowledge():
    return {'stats': app.state.store.stats(), 'cards': app.state.store.cards}


@app.get('/api/graph')
def graph(ids: str = ''):
    selected = [id.strip() for id in ids.split(',') if id.strip()] if ids else None
    if selected and (len(selected) > 30 or set(selected) - set(app.state.store.by_id)):
        raise HTTPException(422, 'Danh sách ID tri thức không hợp lệ.')
    return app.state.store.graph(selected)


@app.get('/api/examples/{task}')
def examples(task: Literal['classifier', 'regressor']):
    return json.loads((DATA / f'{task}_examples.json').read_text(encoding='utf-8'))


@app.get('/api/intake/compare/{test_id}')
def compare_intake(test_id: int):
    sample = next((row for row in examples('classifier') if row['test_id'] == test_id), None)
    if sample is None:
        raise HTTPException(404, 'Không tìm thấy hồ sơ mẫu công khai.')
    try:
        return app.state.conversation.intake.compare(sample)
    except ValidationError as error:
        raise HTTPException(503, str(error)) from error


@app.get('/api/metrics')
def metrics():
    names = ['model_metrics', 'policy_metrics', 'retrieval_metrics', 'intake_metrics', 'system_metrics']
    return {name: json.loads((RESULTS / f'{name}.json').read_text(encoding='utf-8'))
            for name in names if (RESULTS / f'{name}.json').exists()}


@app.post('/api/consult')
def consult(request: ConsultRequest):
    if request.task == 'qa' and not request.question.strip():
        raise HTTPException(422, 'Hãy nhập câu hỏi.')
    try:
        return app.state.coordinator.run(**request.model_dump())
    except ValidationError as error:
        raise HTTPException(422, str(error)) from error


@app.post('/api/sessions', status_code=201)
def start_session(request: SessionRequest):
    if request.kind != 'qa' and request.strategy == 'confidence' and app.state.conversation.intake.confidence_bounds is None:
        raise HTTPException(503, 'Chưa có ngưỡng dừng từ tập kiểm định.')
    try:
        session = app.state.sessions.create(request.kind, request.strategy, request.features)
    except OverflowError as error:
        raise HTTPException(503, str(error)) from error
    except ValidationError as error:
        raise HTTPException(422, str(error)) from error
    try:
        with app.state.sessions.transaction(session.id) as current:
            result = app.state.conversation.welcome(current)
            current.last_result = result
        return result | {'session_id': session.id, 'turn': 0, 'kind': session.kind,
                         'ttl_seconds': app.state.sessions.ttl}
    except Exception:
        app.state.sessions.delete(session.id)
        raise


@app.post('/api/sessions/{session_id}/messages')
def session_message(session_id: UUID, request: MessageRequest):
    try:
        with app.state.sessions.transaction(str(session_id), request.turn) as session:
            result = app.state.conversation.run(session, request.message, request.method)
            session.last_result = result
        return result | {'session_id': str(session_id), 'turn': request.turn, 'kind': session.kind}
    except SessionNotFound as error:
        raise HTTPException(404, str(error)) from error
    except TurnConflict as error:
        raise HTTPException(409, str(error)) from error
    except ValidationError as error:
        raise HTTPException(422, str(error)) from error


@app.delete('/api/sessions/{session_id}', status_code=204)
def end_session(session_id: UUID):
    app.state.sessions.delete(str(session_id))
    return Response(status_code=204)


@app.get('/api/sessions/{session_id}')
def session_state(session_id: UUID):
    try:
        with app.state.sessions.transaction(str(session_id)) as session:
            return session.last_result | {'session_id': session.id, 'turn': session.turn,
                                          'kind': session.kind, 'profile': dict(session.features)}
    except SessionNotFound as error:
        raise HTTPException(404, str(error)) from error


def event_stream(operation):
    """Stream real workflow events; disconnect aborts at the next agent boundary."""
    events = Queue()
    cancelled = Event()

    def emit(kind, value):
        if cancelled.is_set():
            raise RuntimeError('Người dùng đã ngắt kết nối.')
        events.put((kind, value))

    def worker():
        try:
            emit('start', {'status': 'running'})
            result = operation(emit)
            emit('done', result)
        except (ValidationError, SessionNotFound, TurnConflict) as error:
            status = 404 if isinstance(error, SessionNotFound) else 409 if isinstance(error, TurnConflict) else 422
            events.put(('error', {'status': status, 'detail': str(error)}))
        except Exception:
            events.put(('error', {'status': 500, 'detail': 'Không hoàn tất lượt. Hãy đồng bộ trạng thái phiên rồi thử lại.'}))
        finally:
            events.put((None, None))

    async def generate():
        Thread(target=worker, daemon=True).start()
        try:
            while True:
                try:
                    kind, data = await asyncio.to_thread(events.get, True, .5)
                except Empty:
                    yield ': keepalive\n\n'
                    continue
                if kind is None:
                    break
                yield f'event: {kind}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n'
        finally:
            cancelled.set()

    return StreamingResponse(generate(), media_type='text/event-stream',
                             headers={'Cache-Control': 'no-cache', 'X-Accel-Buffering': 'no'})


@app.post('/api/consult/stream')
def consult_stream(request: ConsultRequest):
    if request.task == 'qa' and not request.question.strip():
        raise HTTPException(422, 'Hãy nhập câu hỏi.')
    return event_stream(lambda emit: app.state.coordinator.run(**request.model_dump(), on_event=emit))


@app.post('/api/sessions/{session_id}/messages/stream')
def session_message_stream(session_id: UUID, request: MessageRequest):
    def run(emit):
        with app.state.sessions.transaction(str(session_id), request.turn) as session:
            result = app.state.conversation.run(session, request.message, request.method, on_event=emit)
            session.last_result = result
        return result | {'session_id': str(session_id), 'turn': request.turn, 'kind': session.kind}
    return event_stream(run)
