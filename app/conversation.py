"""One transactional dialogue: knowledge, editable evidence and confirmed inference."""
from copy import deepcopy
from uuid import uuid4
from zipfile import BadZipFile
import re

from .agents import Context, NOTICE
from .dialogue import intent, resolve_question, summary
from .intake import IntakeAgent, parse_answer, QUESTIONS
from .models import CLASS_FIELDS, ValidationError
from .profile import extract, apply, LABELS, UNKNOWN
from .kb_text import normalize
from .knowledge import in_domain
from .knowledge import KnowledgeUnavailable


class ConversationCoordinator:
    def __init__(self, coordinator):
        self.coordinator = coordinator
        try:
            self.intake = IntakeAgent()
        except (OSError, ValueError, KeyError, BadZipFile):
            self.intake = None

    def envelope(self, session, result):
        session.finished = session.assessment_state == 'completed'
        session.assessment_active = session.assessment_state in {'asking', 'awaiting_confirmation'}
        result = dict(result)
        result.setdefault('request_id', str(uuid4()))
        result.setdefault('intent', 'knowledge')
        result.setdefault('sources', [])
        result.setdefault('trace', [])
        result.setdefault('notice', NOTICE)
        result.setdefault('prediction', None)
        if result.get('prediction'):
            result['model_version'] = result['prediction'].get('model_version')
            result['input_profile_version'] = result['prediction'].get('input_profile_version')
        pending = session.pending if session.assessment_state == 'asking' else None
        result.update(profile=dict(session.features), profile_version=session.profile_version,
                      profile_confirmed=session.confirmed_version == session.profile_version,
                      proposed_changes=deepcopy(session.proposals), profile_evidence=deepcopy(session.evidence),
                      assessment_state=session.assessment_state, pending_field=pending,
                      pending_question={'field': pending, 'text': QUESTIONS[pending]} if pending else None,
                      skipped_fields=sorted(session.skipped), asked_fields=list(session.asked),
                      question_count=len(session.asked), applicability=dict(session.applicability),
                      previous_prediction=deepcopy(session.prediction) if session.prediction and not session.prediction.get('valid', True) else None,
                      sample_id=session.sample_id, sample_modified=session.sample_modified)
        actions = []
        if session.proposals:
            actions = ['Xác nhận thay đổi', 'Bỏ thay đổi']
        elif session.assessment_state == 'awaiting_confirmation':
            actions = ['Xác nhận hồ sơ', 'Tạm dừng khảo sát', 'Hủy khảo sát']
        elif session.assessment_state == 'paused':
            actions = ['Tiếp tục', 'Hủy khảo sát']
        elif session.assessment_state == 'asking':
            actions = ['Chưa biết', 'Tạm dừng khảo sát', 'Hủy khảo sát']
        else:
            actions = ['Bắt đầu khảo sát', 'Tóm tắt lại']
        result.setdefault('suggested_actions', actions)
        execution = result.get('execution') or self.coordinator.execution(result)
        result.update(execution=execution, execution_mode=execution['mode'])
        return result

    def welcome(self, session):
        if session.features and not session.evidence:
            for name, value in session.features.items():
                session.evidence[name] = [{'value': value, 'source': 'Biểu mẫu do người dùng gửi', 'subject': 'self', 'confirmed': True, 'turn': 0}]
            session.profile_version = 1
            if 'age' in session.features:
                session.applicability = {'eligible': True, 'reason': 'adult'}
        result = {'status': 'ready', 'answer': 'Chào bạn. Bạn có thể hỏi kiến thức về tiểu đường hoặc yêu cầu làm khảo sát minh họa. Bạn muốn tìm hiểu điều gì?'}
        if session.kind == 'survey':
            session.assessment_state = 'asking'
            result = self._advance(session, Context())
        result = self.envelope(session, result)
        self._remember(session, 'assistant', result['answer'], result)
        return result

    @staticmethod
    def _remember(session, role, content, result=None):
        row = {'id': str(uuid4()), 'role': role, 'content': content}
        if result:
            for key in ('sources', 'prediction', 'execution_mode', 'status', 'knowledge'):
                if key in result:
                    if key == 'knowledge':
                        row[key] = {k: result[key][k] for k in ('answer', 'sources') if k in result[key]}
                    else:
                        row[key] = deepcopy(result[key])
        session.history.append(row)

    def run(self, session, message, method='hybrid', on_event=None):
        ctx = Context(on_event=on_event)
        safety = ctx.call('SafetyAgent', self.coordinator.safety.run, message)
        if safety['status'] != 'ok':
            result = dict(safety, intent='safety')
        else:
            result = self._handle(session, message, method, ctx)
        # Every turn, including an interruption, commits messages/profile together.
        combined_trace = list(ctx.trace) + result.get('trace', [])
        result['request_id'] = ctx.request_id
        result = ctx.call('VerificationAgent', self.coordinator.verification.run, result)
        result['trace'] = combined_trace + ctx.trace[-2:]
        result = self.envelope(session, result)
        self._remember(session, 'user', message)
        self._remember(session, 'assistant', result['answer'], result)
        return result

    def _handle(self, session, message, method, ctx):
        action = intent(message)
        text = normalize(message).strip(' .!?')
        if action == 'cancel':
            session.assessment_state, session.pending = 'cancelled', None
            result = {'status': 'answer', 'intent': 'cancel', 'answer': 'Đã hủy khảo sát. Nội dung hội thoại và hồ sơ vẫn còn; bạn có thể tiếp tục hỏi kiến thức.'}
            if in_domain(message):
                result = self._qa(session, message, method, ctx.on_event) | {'intent': 'cancel'}
                result['answer'] = 'Đã hủy khảo sát.\n\n' + result['answer']
            return result
        if action == 'pause':
            if session.assessment_state in {'asking', 'awaiting_confirmation'}:
                session.assessment_state = 'paused'
            result = {'status': 'answer', 'intent': 'pause', 'answer': 'Đã tạm dừng khảo sát. Khi sẵn sàng, bạn có thể nói “Tiếp tục”.'}
            if in_domain(message):
                result = self._qa(session, message, method, ctx.on_event) | {'intent': 'pause'}
                result['answer'] = 'Đã tạm dừng khảo sát.\n\n' + result['answer']
            return result
        if action == 'summary':
            return summary(session) | {'intent': 'summary'}
        if text in {'bo thay doi', 'giu thong tin cu'}:
            session.proposals = []
            return {'status': 'answer', 'intent': 'edit', 'answer': 'Đã giữ nguyên hồ sơ. Bạn có thể sửa từng thông tin hoặc tiếp tục.'}
        if text == 'xac nhan thay doi' and session.proposals:
            from .profile import Extraction
            proposals = list(session.proposals)
            session.proposals = []
            apply(session, Extraction(facts={p['field']: {k: p[k] for k in ('value', 'source', 'subject')} for p in proposals}, correction=True), session.turn + 1)
            if session.assessment_state in {'completed', 'awaiting_confirmation'}:
                session.assessment_state = 'asking'
            return self._advance(session, ctx) if session.assessment_state == 'asking' else {'status': 'answer', 'intent': 'edit', 'answer': 'Đã cập nhật các thay đổi bạn xác nhận.'}
        extraction = extract(message)
        changed = apply(session, extraction, session.turn + 1)
        if session.proposals:
            def proposed_value(p):
                return str(p['value']) if p['field']=='age' else ('Nam' if p['value'] else 'Nữ') if p['field']=='gender' else ('Có' if p['value'] else 'Không')
            descriptions = ', '.join(f"{LABELS[p['field']]}: {proposed_value(p)}" for p in session.proposals)
            return {'status': 'clarify', 'intent': 'confirm_change', 'answer': f'Thông tin này còn mơ hồ hoặc khác hồ sơ hiện tại ({descriptions}). Bạn muốn xác nhận thay đổi hay giữ thông tin cũ? Phần đề xuất chưa được dùng để dự đoán.'}
        if extraction.other_subject and not extraction.facts:
            return {'status': 'clarify', 'intent': 'clarify_subject', 'answer': 'Thông tin bạn vừa nêu thuộc về người thân. Hồ sơ của bạn chưa được cập nhật. Bạn muốn hỏi kiến thức hay đánh giá cho bản thân? Khảo sát hiện chỉ ghi hồ sơ của người đang trò chuyện.'}
        if changed and session.prediction and not session.prediction.get('valid', True):
            session.assessment_state = 'asking'
        if session.applicability.get('eligible') is False and (action in {'assessment', 'confirm', 'resume'} or session.assessment_state in {'asking', 'awaiting_confirmation'}):
            session.assessment_state, session.pending = 'unsupported', None
            return {'status': 'unsupported', 'intent': 'assessment', 'answer': 'Mô hình khảo sát này chỉ hỗ trợ người trưởng thành 18–100 tuổi và chưa được kiểm định cho thai kỳ. Mình không công bố dự đoán cá nhân cho trường hợp bạn nêu. Bạn vẫn có thể hỏi kiến thức có nguồn.'}
        if action == 'assessment':
            if session.assessment_state in {'not_started', 'cancelled', 'completed', 'insufficient', 'unsupported'}:
                session.skipped.clear()
                session.asked.clear()
            session.assessment_state = 'asking'
            session.original_question = message
            result = self._advance(session, ctx)
            questions = [part for part in re.split(r'(?<=[.!?;])\s*', message)
                         if in_domain(part) and (('?' in part) or re.search(r'\b(?:la gi|tai sao|vi sao|nghia la)\b',normalize(part)))]
            if questions:
                knowledge = self._qa(session, questions[-1], method, ctx.on_event)
                result['answer'] = knowledge['answer'] + '\n\n' + result['answer']
                for key in ('sources','trace','retrieval','graph','execution','generation','critique','revision_history','retrieval_rounds'):
                    if key in knowledge:
                        result[key] = knowledge[key]
            return result
        if action == 'resume':
            if session.assessment_state == 'paused':
                session.assessment_state = 'asking'
                return self._advance(session, ctx)
            return {'status': 'clarify', 'intent': 'resume', 'answer': 'Chưa có khảo sát đang tạm dừng. Bạn có muốn bắt đầu khảo sát không?'}
        if action == 'confirm':
            if session.assessment_state != 'awaiting_confirmation':
                return {'status': 'clarify', 'intent': 'confirm', 'answer': 'Chưa có hồ sơ chờ xác nhận. Bạn có thể yêu cầu bắt đầu khảo sát.'}
            return self._predict(session, method, ctx)
        if action == 'knowledge':
            result = self._qa(session, message, method, ctx.on_event)
            if session.assessment_state == 'asking' and session.pending:
                result['answer'] += '\n\nKhi sẵn sàng, bạn có thể trả lời câu khảo sát đang chờ: ' + QUESTIONS[session.pending]
            return result
        if session.assessment_state == 'asking':
            if session.pending and session.pending not in extraction.facts and not changed:
                if UNKNOWN.search(text) or text in {'bo qua', 'chua ro'}:
                    session.skipped.add(session.pending)
                    session.pending = None
                else:
                    try:
                        value = parse_answer(session.pending, message)
                    except ValidationError:
                        if session.pending == 'age' and re.fullmatch(r'\d{1,3}', text):
                            session.applicability = {'eligible': False, 'reason': 'age_out_of_scope', 'reported_age': int(text)}
                            session.assessment_state, session.pending = 'unsupported', None
                            return {'status': 'unsupported', 'intent': 'assessment', 'answer': 'Tuổi bạn nêu nằm ngoài phạm vi 18–100 của mô hình. Mình không đưa dự đoán cá nhân; bạn vẫn có thể hỏi kiến thức.'}
                        return {'status': 'clarify', 'intent': 'clarify_answer', 'answer': 'Mình chưa hiểu rõ câu trả lời. Bạn có thể hỏi giải thích, sửa thông tin, hoặc trả lời câu đang chờ. Nếu chưa rõ, chọn “Chưa biết”.'}
                    from .profile import Extraction
                    apply(session, Extraction(facts={session.pending: {'value': value, 'source': message, 'subject': 'self'}}, correction=True, reported_age=value if session.pending == 'age' else None), session.turn + 1)
            session.pending = None
            return self._advance(session, ctx)
        if changed:
            if session.assessment_state == 'awaiting_confirmation':
                session.assessment_state = 'asking'
                return self._advance(session, ctx)
            return {'status': 'answer', 'intent': 'profile', 'answer': 'Đã ghi nhận thông tin tường minh của bạn trong hồ sơ. Chưa bắt đầu khảo sát hoặc công bố điểm. Bạn có muốn làm khảo sát minh họa không?'}
        if session.assessment_state == 'awaiting_confirmation':
            return {'status': 'confirm_profile', 'intent': 'confirm', 'answer': 'Hãy kiểm tra hồ sơ, sửa thông tin nếu cần rồi bấm “Xác nhận hồ sơ” để xem kết quả.'}
        return self._qa(session, message, method, ctx.on_event)

    def _advance(self, session, ctx):
        if set(session.features) == set(CLASS_FIELDS) and session.applicability.get('eligible') is True:
            session.assessment_state, session.pending = 'awaiting_confirmation', None
            return {'status': 'confirm_profile', 'intent': 'assessment', 'answer': 'Hồ sơ đã có đủ 16 thông tin. Hãy kiểm tra và xác nhận trước khi xem kết quả mô hình đầy đủ.'}
        if self.intake is None:
            return {'status': 'unavailable', 'intent': 'assessment', 'answer': 'Mô hình khảo sát chưa sẵn sàng. Chức năng hỏi đáp vẫn hoạt động; không có điểm dự phòng.'}
        decision = ctx.call('IntakeAgent', self.intake.run_available, session.features, session.strategy, session.skipped)
        session.pending = decision['field']
        result = {'status': 'asking', 'intent': 'assessment', 'answer': decision['question'], 'intake_policy': decision}
        if decision['action'] == 'finish':
            session.assessment_state = 'awaiting_confirmation'
            result.update(status='confirm_profile', answer='Đã có thể kết thúc thu thập cho khảo sát minh họa. Hãy kiểm tra thông tin đã ghi nhận và phần chưa biết, rồi xác nhận hồ sơ trước khi xem kết quả.')
        elif decision['action'] == 'insufficient':
            session.assessment_state = 'insufficient'
            result.update(status='insufficient', answer='Chưa đủ dữ liệu phù hợp để công bố kết quả, hoặc chưa xác nhận được tuổi. Các câu bỏ qua vẫn là chưa biết. Bạn có thể bổ sung thông tin và bắt đầu lại, hoặc tiếp tục hỏi kiến thức.')
        elif session.pending not in session.asked:
            session.asked.append(session.pending)
        return result

    def _predict(self, session, method, ctx):
        if 'age' not in session.features or session.applicability.get('eligible') is not True or session.proposals:
            return {'status': 'insufficient', 'intent': 'assessment', 'answer': 'Cần xác nhận tuổi, đối tượng áp dụng và giải quyết thông tin mơ hồ trước khi dự đoán.'}
        complete = set(session.features) == set(CLASS_FIELDS)
        model = self.coordinator.prediction.models.get('classifier') if complete else (self.intake.model if self.intake else None)
        if model is None:
            return {'status': 'unavailable', 'intent': 'assessment', 'answer': 'Mô hình dự đoán chưa sẵn sàng. Hỏi đáp vẫn hoạt động; không sinh điểm thay thế.'}
        prediction = ctx.call('PredictionAgent', model.predict, dict(session.features))
        session.confirmed_version = session.profile_version
        prediction.update(input_profile_version=session.profile_version, valid=True,
                          known_fields=list(session.features), missing_fields=[f for f in CLASS_FIELDS if f not in session.features],
                          used_features=dict(session.features))
        session.prediction = dict(prediction)
        session.assessment_state, session.pending = 'completed', None
        query = 'Triệu chứng và xét nghiệm chẩn đoán tiểu đường'
        if session.features.get('polyuria') == 1 or session.features.get('polydipsia') == 1:
            query = 'Tiểu nhiều khát nhiều và xét nghiệm chẩn đoán tiểu đường'
        try:
            knowledge = self.coordinator.evidence_answer(ctx, query, method, profile=prediction | {'features': dict(session.features)})
        except KnowledgeUnavailable:
            knowledge = {'status': 'unavailable', 'answer': 'Kho kiến thức chưa sẵn sàng; không có lời khuyên hoặc nguồn thay thế.', 'sources': [], 'graph': {'nodes': [], 'edges': [], 'live': False}}
        return {'status': 'complete', 'intent': 'prediction', 'prediction': prediction,
                'answer': prediction['meaning'] + '\n\nKết quả sử dụng đúng hồ sơ bạn vừa xác nhận. Bạn có thể sửa dữ kiện hoặc xem kiến thức và nguồn bên dưới.',
                'knowledge': knowledge, 'graph': knowledge['graph'], 'assessment_complete': True}

    def _qa(self, session, message, method, on_event=None):
        resolved, topic = resolve_question(session, message, in_domain)
        result = self.coordinator.run(question=resolved, method=method, on_event=on_event)
        result.update(resolved_question=resolved, intent='knowledge')
        session.awaiting_topic = result['status'] == 'clarify'
        if result['status'] == 'answer':
            session.topic = topic or session.topic
        return result | {'topic': session.topic}

    def update_profile(self, session, values, deletes, source='Giao diện chỉnh sửa hồ sơ', sample_id=None):
        from .profile import Extraction
        from .intake import validate_partial
        validate_partial(values)
        if set(deletes) - set(CLASS_FIELDS):
            raise ValidationError('Trường xóa không hợp lệ.')
        apply(session, Extraction(facts={k: {'value': v, 'source': source, 'subject': 'self'} for k, v in values.items()}, deletes=deletes, correction=True, reported_age=values.get('age')), session.turn + 1)
        session.sample_id = sample_id
        session.sample_modified = False
        session.proposals = []
        result = {'status': 'answer', 'intent': 'edit', 'answer': 'Đã cập nhật hồ sơ. Kết quả cũ (nếu có) hết hiệu lực; cần xác nhận lại trước khi dự đoán.'}
        if session.assessment_state in {'asking', 'awaiting_confirmation', 'completed'}:
            session.assessment_state = 'asking'
            result = self._advance(session, Context())
        result = self.envelope(session, result)
        self._remember(session, 'user', 'Cập nhật hồ sơ bằng biểu mẫu' + (f' · mẫu công khai #{sample_id}' if sample_id is not None else ''))
        self._remember(session, 'assistant', result['answer'], result)
        return result
