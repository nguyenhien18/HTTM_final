"""Typed entity links and their supporting KB documents."""
from collections import Counter
import json
import re


RELATION_LABELS = {
    'MAY_CAUSE_COMPLICATION': 'Có thể gây biến chứng',
    'ASSESSED_WITH': 'Được đánh giá bằng',
}
TYPED_EDGES = '|'.join(RELATION_LABELS)
PATH_MATCH = f'''MATCH (a:DLEntity {{kb_id:$kb}})-[r:{TYPED_EDGES}]->(b:DLEntity {{kb_id:$kb}})
    -[e:SUPPORTED_BY]->(d:DLDocument {{kb_id:$kb}})-[:SOURCED_FROM]->(s:DLSource {{kb_id:$kb}})
    WHERE r.kb_id=$kb AND e.kb_id=$kb AND e.relation_id=r.relation_id'''
PATH_RETURN = '''RETURN r.relation_id AS relation_id, type(r) AS type, a.label AS subject,
    a.name AS subject_key, b.label AS object, b.name AS object_key,
    d.card_id AS card_id, s.label AS source_title, s.url AS source_url'''
BROAD_QUESTION = re.compile(r'\b(?:bien chung (?:nao|gi|thuong gap)|cac bien chung)\b')


def load_relations(path, by_id, canonicalize):
    if not path.exists():
        return []
    return validate_relations(json.loads(path.read_text(encoding='utf-8')), by_id, canonicalize)


def validate_relations(relations, by_id, canonicalize):
    ids = set()
    for row in relations:
        evidence = row['evidence']
        if (row['id'] in ids or row['type'] not in RELATION_LABELS or not evidence
                or len(set(evidence)) != len(evidence) or not set(evidence) <= by_id.keys()):
            raise ValueError(f'Quan hệ KB không hợp lệ: {row["id"]}')
        ids.add(row['id'])
        row['subject_key'] = canonicalize(row['subject'])
        row['object_key'] = canonicalize(row['object'])
        row['keywords'] = sorted({canonicalize(value) for value in [row['object'], *row['keywords']]})
        if not row['subject_key'] or not row['object_key'] or '' in row['keywords']:
            raise ValueError(f'Quan hệ KB thiếu tên thực thể: {row["id"]}')
    return relations


def relation_terms(canonical, relations):
    aliases = {word for rel in relations for word in [rel['subject_key'], *rel['keywords']]}
    return sorted(word for word in aliases if re.search(rf'(?<!\w){re.escape(word)}(?!\w)', canonical))


def local_paths(relations, cards):
    return [
        {'relation_id': row['id'], 'type': row['type'], 'subject': row['subject'],
         'subject_key': row['subject_key'], 'object': row['object'], 'object_key': row['object_key'],
         'card_id': card_id, 'source_title': cards[card_id]['source_title'],
         'source_url': cards[card_id]['url']}
        for row in relations for card_id in row['evidence']
    ]


def graph_link_counts(relations):
    return dict(Counter(row['type'] for row in relations))
