"""Conservative, clause-scoped facts. Evidence stays in the expiring session only."""
from dataclasses import dataclass, field
import re

from .kb_text import normalize
from .models import CLASS_FIELDS

ALIASES = {
    'polyuria': ['tieu nhieu'], 'polydipsia': ['khat nhieu'],
    'weight_loss': ['sut can', 'giam can'], 'weakness': ['met yeu', 'met moi'],
    'polyphagia': ['an nhieu'], 'blurred_vision': ['nhin mo'],
    'thrush': ['nhiem nam'], 'itching': ['ngua'], 'irritability': ['de kich thich'],
    'delayed_healing': ['cham lanh', 'lau lanh'], 'paresis': ['liet mot phan'],
    'stiffness': ['cung co'], 'alopecia': ['rung toc'], 'obesity': ['beo phi'],
}
LABELS = dict(zip(CLASS_FIELDS, ['Tuổi', 'Giới tính', 'Tiểu nhiều', 'Khát nhiều',
    'Sụt cân đột ngột', 'Mệt yếu', 'Ăn nhiều', 'Nhiễm nấm', 'Nhìn mờ', 'Ngứa',
    'Dễ kích thích', 'Chậm lành', 'Yếu / liệt một phần', 'Cứng cơ', 'Rụng tóc', 'Béo phì']))
QUESTION = re.compile(r'\?|\b(?:neu|gia su|gia dinh|lieu|co phai|tai sao|vi sao|the nao|la gi|bao nhieu|may tuoi)\b|\b(?:khong|chua|a|ha|nhi)(?:\s+(?:a|ha|nhi|vay|the|bac si))*\s*[.!;,]*$')
OTHER = re.compile(r'\b(?:me|bo|ba|cha|anh|chi|em|con|vo|chong|ban)\s+(?:cua\s+)?toi\b|\bnguoi (?:than|nha)\b|\b(?:ong|ba) ay\b|\bcho\s+(?:me|bo|cha|vo|chong|con)\b')
CORRECTION = re.compile(r'\b(?:sua lai|dinh chinh|ghi nham|nham roi|cap nhat lai|thay doi thanh)\b')
UNKNOWN = re.compile(r'\b(?:chua biet|khong biet|khong ro|khong chac|co le|hinh nhu|co the|khong nho)\b')


@dataclass
class Extraction:
    facts: dict = field(default_factory=dict)
    proposals: list = field(default_factory=list)
    deletes: list = field(default_factory=list)
    correction: bool = False
    other_subject: bool = False
    unsupported: str | None = None
    reported_age: int | None = None


def extract(message):
    result = Extraction(correction=bool(CORRECTION.search(normalize(message))))
    # Quoted text is evidence about a quote, never about the speaker.
    unquoted = re.sub(r'"[^"\n]*"|“[^”\n]*”|«[^»\n]*»', '', message)
    subject = 'self'
    for sentence in re.split(r'(?<=[.!?;])\s*|\n+', unquoted):
        sentence_text = normalize(sentence)
        shared_question = bool(QUESTION.search(sentence_text))
        # Keep declarative age/sex clauses before an explicit new question.
        # A comma-separated symptom question shares its final question marker.
        all_symptoms_question = shared_question and not re.search(r'\b\d+\s*tuoi\b', sentence_text)
        # A new first-person clause after a relative must restore the subject.
        sentence = re.sub(r'\b(?:còn tôi|nhưng tôi|còn bản thân tôi)\b', ', tôi ', sentence, flags=re.I)
        clauses = re.split(r',', sentence)
        for raw in clauses:
            text = normalize(raw).strip(' .!?;')
            if not text:
                continue
            if OTHER.search(text):
                subject = 'other'
                result.other_subject = True
            elif re.search(r'\b(?:toi|ban than)\b', text):
                subject = 'self'
            if subject != 'self' or QUESTION.search(raw if '?' in raw else text) or all_symptoms_question:
                continue
            if re.search(r'\b(?:dang mang thai|toi mang thai|toi co thai|dang co thai)\b', text) and not re.search(r'\b(?:khong|chua)\b', text):
                result.unsupported = 'pregnancy'
            age = re.search(r'\b(\d{1,3})\s*tuoi\b', text)
            if age:
                value = int(age[1])
                result.reported_age = value
                if 18 <= value <= 100:
                    age_fact = {'value': value, 'source': raw.strip(), 'subject': 'self'}
                    if UNKNOWN.search(text):
                        result.proposals.append(dict(age_fact,field='age',reason='ambiguous'))
                    else:
                        result.facts['age'] = age_fact
                else:
                    result.unsupported = 'age_out_of_scope'
            gender = re.search(r'\b(?:toi (?:la )?|gioi tinh (?:la )?)(nam|nu)\b|^(nam|nu)$', text)
            if gender:
                gender_fact = {'value': int((gender[1] or gender[2]) == 'nam'), 'source': raw.strip(), 'subject': 'self'}
                if UNKNOWN.search(text):
                    result.proposals.append(dict(gender_fact,field='gender',reason='ambiguous'))
                else:
                    result.facts['gender'] = gender_fact
            for name, aliases in ALIASES.items():
                found = next((re.search(r'\b' + alias + r'\b', text) for alias in aliases if re.search(r'\b' + alias + r'\b', text)), None)
                if found is None:
                    continue
                if re.search(r'\b(?:xoa|bo thong tin|quen thong tin|bo du lieu)\b', text):
                    result.deletes.append(name)
                    continue
                if name == 'polyphagia' and re.search(r'\ban nhieu\s+(?:rau|trai cay|hoa qua|chat xo|com|thit|ca)\b', text):
                    continue
                # Negation applies to a list joined with "hay/va" until an explicit
                # contrasting clause. A later "co" starts a new positive assertion.
                prefix = re.split(r'\b(?:nhung|tuy nhien)\b', text[:found.start()])[-1]
                negative = bool(re.search(r'\b(?:khong|chua|ko)\b', prefix))
                if re.search(r'\bco\b', prefix) and not re.search(r'\b(?:khong|chua|ko)(?:\s+\w+){0,2}\s+co\b', prefix):
                    last_no = max((m.start() for m in re.finditer(r'\b(?:khong|chua|ko)\b', prefix)), default=-1)
                    last_yes = max((m.start() for m in re.finditer(r'\bco\b', prefix)), default=-1)
                    if last_yes > last_no:
                        negative = False
                fact = {'field': name, 'value': int(not negative), 'source': raw.strip(), 'subject': 'self'}
                if UNKNOWN.search(text) or (name == 'weight_loss' and re.search(r'\b(?:chu dich|chu dong|an kieng|giam can|tap luyen)\b', text) and not negative):
                    result.proposals.append(fact | {'reason': 'ambiguous'})
                elif re.search(r'\b(?:truoc day|nam ngoai|da tung|hoi truoc)\b', text) and not re.search(r'\b(?:hien tai|bay gio|nay|khong con)\b', text):
                    result.proposals.append(fact | {'reason': 'past_not_current'})
                else:
                    previous = result.facts.get(name)
                    if previous and previous['value'] != fact['value'] and not result.correction:
                        result.proposals.append(fact | {'reason': 'conflicting_statement'})
                        result.facts.pop(name, None)
                    else:
                        result.facts[name] = {k: v for k, v in fact.items() if k != 'field'}
            for name in ('age', 'gender'):
                if re.search(r'\b(?:xoa|bo thong tin|quen thong tin)\b', text) and re.search(r'\b' + ('tuoi' if name == 'age' else 'gioi tinh') + r'\b', text):
                    result.deletes.append(name)
    return result


def apply(session, extraction, source_turn):
    """Apply explicit facts; conflicts remain proposals until explicitly confirmed."""
    changed = False
    if extraction.correction or extraction.deletes:
        resolved = set(extraction.facts) | set(extraction.deletes)
        session.proposals = [p for p in session.proposals if p['field'] not in resolved]
    for name in extraction.deletes:
        if name in session.features:
            old = session.features.pop(name)
            session.evidence.setdefault(name, []).append({'value': None, 'previous': old, 'source': 'Xóa theo yêu cầu', 'subject': 'self', 'turn': source_turn, 'confirmed': True})
            changed = True
        session.skipped.discard(name)
    proposals = list(extraction.proposals)
    for name, fact in extraction.facts.items():
        old = session.features.get(name)
        if old is not None and old != fact['value'] and not extraction.correction:
            proposals.append(dict(fact, field=name, reason='conflict', previous=old))
            continue
        if old != fact['value']:
            session.features[name] = fact['value']
            session.evidence.setdefault(name, []).append(dict(fact, turn=source_turn, confirmed=True))
            session.skipped.discard(name)
            changed = True
    if proposals:
        pending = {p['field']:p for p in session.proposals}
        pending.update({p['field']:p for p in proposals})
        session.proposals = list(pending.values())
    if extraction.unsupported:
        session.applicability = {'eligible': False, 'reason': extraction.unsupported, 'reported_age': extraction.reported_age}
        changed = True
    elif ('age' in extraction.facts and session.features.get('age') == extraction.facts['age']['value']
          and session.applicability.get('reason') != 'pregnancy'):
        session.applicability = {'eligible': True, 'reason': 'adult', 'reported_age': session.features['age']}
    if changed:
        if session.sample_id is not None:
            session.sample_modified = True
        session.profile_version += 1
        session.confirmed_version = None
        if session.prediction:
            session.prediction = dict(session.prediction, valid=False)
            for row in session.history:
                if row.get('prediction'):
                    row['prediction']['valid'] = False
    return changed


def extract_profile(message):
    """Compatibility API: expose only unambiguous, current, first-person facts."""
    return {name: fact['value'] for name, fact in extract(message).facts.items()}
