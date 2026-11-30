"""Intent and context helpers, independent of HTTP and model execution."""
import re

from .kb_text import normalize

ASSESSMENT = re.compile(r'\b(?:muon|lam|bat dau|dong y|hay|cho toi|giup toi)\b.*\b(?:khao sat|danh gia|sang loc|du doan)\b|^(?:khao sat|danh gia|sang loc|du doan)(?:\s+.*)?$')
TOPICS = {
    'HbA1c': r'\bhba1c|\ba1c\b',
    'biến chứng thận do tiểu đường': r'\b(?:than|albumin nieu|microalbumin)\b',
    'biến chứng mắt do tiểu đường': r'\b(?:mat|vong mac|thi luc)\b',
    'ăn uống trong tiểu đường': r'\b(?:an uong|dinh duong|thuc pham|an gi|chuoi|com|trai cay)\b',
    'sụt cân trong tiểu đường': r'\bsut can\b',
    'triệu chứng tiểu đường': r'\b(?:trieu chung|bieu hien|tieu nhieu|khat nhieu)\b',
    'xét nghiệm tiểu đường': r'\b(?:xet nghiem|chan doan)\b',
    'vận động trong tiểu đường': r'\b(?:tap luyen|van dong|the duc)\b',
    'insulin': r'\binsulin\b',
    'đường huyết': r'\b(?:duong huyet|glucose)\b',
    'biến chứng tiểu đường': r'\bbien chung\b',
}


def intent(message):
    text = normalize(message).strip(' .!?')
    if re.search(r'\b(?:huy|bo)\s+(?:khao sat|danh gia)\b', text):
        return 'cancel'
    if re.search(r'\b(?:tam dung|dung khao sat|dung danh gia)\b', text):
        return 'pause'
    if re.search(r'\b(?:tiep tuc|tiep tuc khao sat)\b', text):
        return 'resume'
    if re.search(r'\b(?:tom tat|tong ket|nhac lai noi dung)\b', text):
        return 'summary'
    if text in {'xac nhan', 'toi xac nhan', 'dong y ho so', 'ho so dung', 'xac nhan ho so'}:
        return 'confirm'
    if ASSESSMENT.search(text):
        return 'assessment'
    if re.search(r'\b(?:sua lai|dinh chinh|xoa|ghi nham|cap nhat lai)\b', text):
        return 'edit'
    if '?' in message or re.search(r'\b(?:la gi|nghia la|giai thich|tai sao|vi sao|the nao|bao lau|duoc khong|phong ngua|co phai)\b', text):
        return 'knowledge'
    return 'message'


def resolve_question(session, message, in_domain):
    text = normalize(message)
    topic = next((topic for topic, pattern in TOPICS.items() if re.search(pattern, text)), '')
    # Never prepend a diabetes topic to a named, unrelated disease/problem.
    from .knowledge import explicit_outside
    if explicit_outside(message):
        return message, ''
    followup = (re.match(r'^(?:no |con |the con |vay |nhu the |cai nay |dieu nay |co phong ngua|phong ngua|co ngan ngua)', text)
                or text.strip(' .!?') in {'bao lau', 'tai sao vay', 'tom tat lai'})
    if session.topic and (not topic or topic == session.topic) and followup:
        return f'{session.topic}: {message}', session.topic
    if session.awaiting_topic and topic:
        return f'Tiểu đường: {message}', topic
    return message, topic


def summary(session):
    # Extractive summary of this session only; citations are carried with each item.
    rows = []
    for row in session.history:
        if row['role'] != 'assistant':
            continue
        if row.get('sources'):
            rows.append(row)
        elif row.get('knowledge',{}).get('sources'):
            rows.append({'content':row['knowledge']['answer'],'sources':row['knowledge']['sources']})
    rows = rows[-3:]
    profile_note = f'Hồ sơ hiện có {len(session.features)} thông tin đã ghi nhận. '
    if session.prediction:
        if session.prediction.get('valid') is False:
            profile_note += 'Kết quả trước đã hết hiệu lực; cần kiểm tra và xác nhận lại hồ sơ. '
        else:
            profile_note += f"Kết quả nhãn khảo sát đã xác nhận: {session.prediction['label_text']}; điểm {session.prediction['score']}, chưa hiệu chuẩn thành nguy cơ cá nhân. "
    if not rows:
        return {'status': 'answer', 'answer': profile_note + 'Chưa có nội dung kiến thức có nguồn để tóm tắt. Bạn có thể đặt câu hỏi hoặc xem hồ sơ hiện tại.', 'sources': []}
    sources = {s['id']: s for row in rows for s in row['sources']}
    return {'status': 'answer', 'answer': 'Tóm tắt nội dung gần nhất đã trao đổi:\n\n' + profile_note + '\n\n' + '\n\n'.join(row['content'] for row in rows), 'sources': list(sources.values())}
