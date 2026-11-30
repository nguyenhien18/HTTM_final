"""FastAPI entry point for the single-process educational application."""
import json
import asyncio
from queue import Queue, Empty
from threading import BoundedSemaphore, Event, Thread
from contextlib import suppress
from contextlib import asynccontextmanager
from typing import Literal
from uuid import UUID
from zipfile import BadZipFile

from fastapi import FastAPI, HTTPException, Response
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field

from .agents import Coordinator, MAX_TRACE_MESSAGES, NOTICE as NOTICE_TEXT
from .models import Predictor, ValidationError, ModelUnavailable
from .policy import Policy
from .retrieval import KnowledgeStore
from .knowledge import KnowledgeUnavailable, UnavailableKnowledgeStore
from .sessions import ConversationCoordinator, SessionNotFound, SessionStore, TurnConflict
from .settings import DATA, RESULTS, ROOT
from .llm import Ollama


@asynccontextmanager
async def lifespan(application):
    application.state.llm = Ollama()
    try:
        store = KnowledgeStore(llm=application.state.llm)
    except (OSError, ValueError, KeyError):
        store = UnavailableKnowledgeStore(application.state.llm)
    cleanup = None
    try:
        application.state.store = store
        def optional_model(task):
            try:
                return Predictor(task)
            except (OSError, ValueError, KeyError, BadZipFile):
                return None
        application.state.coordinator = Coordinator(store, optional_model('classifier'), optional_model('regressor'), Policy())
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


app = FastAPI(title='DiaLearn MAS', version='3.1.0', lifespan=lifespan)
app.mount('/static', StaticFiles(directory=ROOT / 'app/static'), name='static')
Method = Literal['hybrid', 'tfidf', 'kg', 'dense']
STREAM_SLOTS = BoundedSemaphore(8)


class ConsultRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    question: str = Field(default='', max_length=1000)
    task: Literal['qa', 'classifier', 'regressor'] = 'qa'
    method: Method = 'hybrid'
    features: dict | None = None
    confirmed: bool = False
    population: Literal['adult', 'pregnancy', 'other'] = 'adult'


class SessionRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    kind: Literal['qa', 'survey', 'consult'] = 'consult'
    strategy: Literal['rl', 'fixed', 'confidence'] = 'rl'
    features: dict | None = None


class MessageRequest(BaseModel):
    model_config = ConfigDict(extra='forbid', str_strip_whitespace=True)
    message: str = Field(min_length=1, max_length=1000)
    turn: int = Field(ge=1, strict=True)
    method: Method = 'hybrid'


class ProfileRequest(BaseModel):
    model_config = ConfigDict(extra='forbid')
    turn: int = Field(ge=1, strict=True)
    values: dict = Field(default_factory=dict)
    deletes: list[str] = Field(default_factory=list)
    public_sample_id: int | None = Field(default=None, ge=0, strict=True)


def consult_arguments(request):
    if request.task != 'qa':
        if not request.confirmed:
            raise HTTPException(422, 'Hãy kiểm tra và xác nhận hồ sơ trước khi chạy mô hình.')
        if request.population != 'adult':
            raise HTTPException(422, 'Mô hình chưa được kiểm định cho đối tượng bạn chọn. Bạn vẫn có thể hỏi kiến thức.')
        if app.state.coordinator.prediction.models[request.task] is None:
            raise HTTPException(503, 'Mô hình dự đoán chưa sẵn sàng; hỏi đáp vẫn hoạt động.')
    return request.model_dump(exclude={'confirmed', 'population'})


@app.get('/')
def index():
    return FileResponse(ROOT / 'app/static/index.html')


@app.get('/api/health')
def health():
    if app.state.llm.provider != 'off':
        app.state.llm.refresh()
    stats = app.state.store.stats()
    llm = app.state.llm.status()
    full = stats['backend'] == 'neo4j' and stats['connected'] and stats['dense_ready'] and llm['chat_ready'] and llm['embedding_ready']
    return {'status': 'ok' if stats['connected'] else 'degraded', 'version': app.version, 'knowledge': stats,
            'execution_mode': 'full' if full else 'local' if stats['backend'] == 'sqlite' and not llm['chat_ready'] else 'degraded',
            'capabilities': {'classifier': app.state.coordinator.prediction.models['classifier'] is not None,
                             'regressor': app.state.coordinator.prediction.models['regressor'] is not None,
                             'survey': app.state.conversation.intake is not None},
            'models': 'trained NPZ, including masked MLP', 'policy': 'trained QA and intake Q-tables',
            'session_ttl_seconds': app.state.sessions.ttl, 'max_trace_messages': MAX_TRACE_MESSAGES,
            'llm': llm,
            'workflow': {'max_retrieval_rounds': 2, 'max_revisions': 2, 'state': 'RAM, per-session transaction'}}


@app.get('/api/knowledge')
def knowledge():
    if app.state.store.backend == 'unavailable':
        raise HTTPException(503, app.state.store.graph_warning)
    return {'stats': app.state.store.stats(), 'cards': app.state.store.cards}


@app.get('/api/graph')
def graph(ids: str = ''):
    if app.state.store.backend == 'unavailable':
        raise HTTPException(503, app.state.store.graph_warning)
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
    if app.state.conversation.intake is None:
        raise HTTPException(503, 'Mô hình khảo sát chưa sẵn sàng; không tạo kết quả so sánh giả.')
    try:
        return app.state.conversation.intake.compare(sample)
    except ValidationError as error:
        raise HTTPException(503, str(error)) from error


@app.get('/api/metrics')
def metrics():
    names = ['model_metrics', 'policy_metrics', 'retrieval_metrics', 'intake_metrics', 'system_metrics']
    data = {name: json.loads((RESULTS / f'{name}.json').read_text(encoding='utf-8'))
            for name in names if (RESULTS / f'{name}.json').exists()}
    for name in ['model_metrics','intake_metrics']:
        current=RESULTS / f'current_{name}.json'
        if current.exists():
            data['historical_'+name]=data.get(name)
            data[name]=json.loads(current.read_text(encoding='utf-8'))
    if (ROOT/'artifacts/release.json').exists():
        data['model_release']=json.loads((ROOT/'artifacts/release.json').read_text(encoding='utf-8'))
    if (RESULTS / 'v3/chat_metrics.json').exists():
        data['chat_v3_metrics'] = json.loads((RESULTS / 'v3/chat_metrics.json').read_text(encoding='utf-8'))
    for name in ['retrieval_metrics', 'system_metrics']:
        if (RESULTS / f'v3/{name}.json').exists():
            data['current_' + name] = json.loads((RESULTS / f'v3/{name}.json').read_text(encoding='utf-8'))
    return data


@app.post('/api/consult')
def consult(request: ConsultRequest):
    if request.task == 'qa' and not request.question.strip():
        raise HTTPException(422, 'Hãy nhập câu hỏi.')
    try:
        return app.state.coordinator.run(**consult_arguments(request))
    except ValidationError as error:
        raise HTTPException(422, str(error)) from error
    except (KnowledgeUnavailable, ModelUnavailable) as error:
        raise HTTPException(503, str(error)) from error


@app.post('/api/sessions', status_code=201)
def start_session(request: SessionRequest):
    if request.kind != 'qa' and request.strategy == 'confidence' and (app.state.conversation.intake is None or app.state.conversation.intake.confidence_bounds is None):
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
    except (KnowledgeUnavailable, ModelUnavailable) as error:
        raise HTTPException(503, str(error)) from error


@app.delete('/api/sessions/{session_id}', status_code=204)
def end_session(session_id: UUID):
    app.state.sessions.delete(str(session_id))
    return Response(status_code=204)


@app.get('/api/sessions/{session_id}')
def session_state(session_id: UUID):
    try:
        with app.state.sessions.transaction(str(session_id)) as session:
            return session.last_result | {'session_id': session.id, 'turn': session.turn,
                                          'kind': session.kind, 'profile': dict(session.features),
                                          'history': session.history, 'ttl_seconds': app.state.sessions.ttl}
    except SessionNotFound as error:
        raise HTTPException(404, str(error)) from error


@app.patch('/api/sessions/{session_id}/profile')
def update_profile(session_id: UUID, request: ProfileRequest):
    try:
        values = request.values
        if request.public_sample_id is not None:
            sample = next((row for row in examples('classifier') if row['test_id'] == request.public_sample_id), None)
            if sample is None:
                raise HTTPException(404, 'Không có mẫu công khai này.')
            values = sample['features']
        with app.state.sessions.transaction(str(session_id), request.turn) as session:
            result = app.state.conversation.update_profile(session, values, request.deletes, sample_id=request.public_sample_id)
            session.last_result = result
        return result | {'session_id': str(session_id), 'turn': request.turn, 'kind': session.kind}
    except SessionNotFound as error:
        raise HTTPException(404, str(error)) from error
    except TurnConflict as error:
        raise HTTPException(409, str(error)) from error
    except ValidationError as error:
        raise HTTPException(422, str(error)) from error


@app.get('/api/sessions/{session_id}/summary')
def export_summary(session_id: UUID):
    try:
        with app.state.sessions.transaction(str(session_id)) as session:
            from .dialogue import summary
            content = {'session_id': session.id, 'profile': session.features,
                       'profile_version': session.profile_version, 'evidence': session.evidence,
                       'prediction': session.prediction, 'assessment_state': session.assessment_state,
                       'summary': summary(session), 'notice': NOTICE_TEXT}
        return Response(json.dumps(content, ensure_ascii=False, indent=2), media_type='application/json',
                        headers={'Content-Disposition': 'attachment; filename="dialearn-summary.json"', 'Cache-Control': 'no-store'})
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
        acquired = STREAM_SLOTS.acquire(blocking=False)
        if not acquired:
            events.put(('error', {'status': 503, 'detail': 'Đang có nhiều lượt xử lý. Hãy đồng bộ và thử lại sau.'}))
            events.put((None, None))
            return
        try:
            emit('start', {'status': 'running'})
            result = operation(emit)
            emit('done', result)
        except (ValidationError, SessionNotFound, TurnConflict, KnowledgeUnavailable, ModelUnavailable) as error:
            status = 503 if isinstance(error, (KnowledgeUnavailable, ModelUnavailable)) else 404 if isinstance(error, SessionNotFound) else 409 if isinstance(error, TurnConflict) else 422
            events.put(('error', {'status': status, 'detail': str(error)}))
        except Exception:
            events.put(('error', {'status': 500, 'detail': 'Không hoàn tất lượt. Hãy đồng bộ trạng thái phiên rồi thử lại.'}))
        finally:
            STREAM_SLOTS.release()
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
    arguments = consult_arguments(request)
    return event_stream(lambda emit: app.state.coordinator.run(**arguments, on_event=emit))


@app.post('/api/sessions/{session_id}/messages/stream')
def session_message_stream(session_id: UUID, request: MessageRequest):
    def run(emit):
        with app.state.sessions.transaction(str(session_id), request.turn) as session:
            result = app.state.conversation.run(session, request.message, request.method, on_event=emit)
            session.last_result = result
        return result | {'session_id': str(session_id), 'turn': request.turn, 'kind': session.kind}
    return event_stream(run)
