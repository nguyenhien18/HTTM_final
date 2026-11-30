"""Shared Vietnamese normalization for KB export, loading and retrieval."""
import re
import unicodedata


def normalize(value):
    value = unicodedata.normalize('NFD', str(value).lower().replace('đ', 'd'))
    return re.sub(r'\s+', ' ', ''.join(c for c in value if unicodedata.category(c) != 'Mn')).strip()


def canonical_query(value):
    text = normalize(value)
    for before, after in [('benh dai thao duong', 'tieu duong'), ('dai thao duong', 'tieu duong'),
                          ('diabetes', 'tieu duong'), ('an gi', 'an uong dinh duong'),
                          ('tap gi', 'van dong the duc'), ('duong huyet', 'glucose'),
                          ('am tham', 'khong trieu chung tien trien cham')]:
        text = re.sub(r'(?<!\w)' + re.escape(before) + r'(?!\w)', after, text)
    if re.search(r'\ban\s+\w+(?:\s+\w+){0,5}\s+(?:duoc|co tot|co nen|duoc khong)\b', text):
        text += ' dinh duong an uong'
    return text


def safe_rewrite(original, rewritten):
    """Reject changes to numbers, negation, subject, named conditions and tests."""
    before, after = normalize(original), normalize(rewritten)
    if re.findall(r'\b\d+(?:[.,]\d+)?\b', before) != re.findall(r'\b\d+(?:[.,]\d+)?\b', after):
        return False
    protected = r'\b(?:khong|chua|ko|toi|me|bo|cha|con|thai ky|mang thai|hba1c|glucose|insulin|viem phoi|viem gan|tieu duong|dai thao duong)\b'
    return set(re.findall(protected, before)) == set(re.findall(protected, after))
