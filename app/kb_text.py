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
    return text
