"""Export the exact curated KB as inspectable Cypher and a source catalogue."""
import hashlib
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.knowledge import KB_ID, canonical_query
from scripts.kb_authoring import load_curated_cards
from app.semantic_graph import TYPED_EDGES, load_relations
from app.settings import DATA


def literal(value):
    return json.dumps(value, ensure_ascii=False)


def modular_exports(cards, relations):
    """Order declarations before edges so all eight files can be imported in order."""
    names = ['00_schema', '01_sources', '02_entities', '03_web', '04_pdf',
             '05_provenance', '06_relations', '07_evidence']
    groups = {name + '.cypher': [] for name in names}
    groups['00_schema.cypher'].append(
        'CREATE CONSTRAINT dl_uid IF NOT EXISTS FOR (n:DLNode) REQUIRE n.uid IS UNIQUE;')
    sources, entities = {}, {}
    for card in cards:
        source = KB_ID + ':source:' + hashlib.sha256(card['url'].encode()).hexdigest()[:16]
        uid = KB_ID + ':doc:' + card['id']
        sources[source] = card
        for entity in card['entities']:
            entities[canonical_query(entity)] = entity
        group = '04_pdf.cypher' if card['kind'] == 'book' else '03_web.cypher'
        groups[group].append(
            f'MERGE (d:DLNode:DLDocument {{uid:{literal(uid)}}}) SET d.kb_id={literal(KB_ID)},'
            f'd.kind="document",d.card_id={literal(card["id"])},d.label={literal(card["title"])},'
            f'd.text={literal(card["text"])},d.url={literal(card["url"])},'
            f'd.body={literal(json.dumps(card, ensure_ascii=False))},d.locator={literal(card["locator"])},'
            f'd.source_link={literal(card.get("source_link"))},d.passage_sha256={literal(card.get("passage_sha256"))};')
        groups['05_provenance.cypher'].append(
            f'MATCH (d:DLDocument {{uid:{literal(uid)}}}),(s:DLSource {{uid:{literal(source)}}}) '
            'MERGE (d)-[:SOURCED_FROM]->(s);')
        for entity in card['entities']:
            entity_uid = KB_ID + ':entity:' + canonical_query(entity)
            groups['05_provenance.cypher'].append(
                f'MATCH (d:DLDocument {{uid:{literal(uid)}}}),(e:DLEntity {{uid:{literal(entity_uid)}}}) '
                'MERGE (d)-[:MENTIONS]->(e);')
    for row in relations:
        entities[row['subject_key']] = row['subject']
        entities[row['object_key']] = row['object']
    for source, card in sources.items():
        groups['01_sources.cypher'].append(
            f'MERGE (s:DLNode:DLSource {{uid:{literal(source)}}}) SET s.kb_id={literal(KB_ID)},'
            f's.kind="source",s.label={literal(card["source_title"])},s.url={literal(card["url"])},'
            f's.source_kind={literal(card["kind"])};')
    for normalized, label in entities.items():
        uid = KB_ID + ':entity:' + normalized
        groups['02_entities.cypher'].append(
            f'MERGE (e:DLNode:DLEntity {{uid:{literal(uid)}}}) SET e.kb_id={literal(KB_ID)},'
            f'e.kind="entity",e.name={literal(normalized)},e.label={literal(label)};')
    for row in relations:
        source = literal(KB_ID + ':entity:' + row['subject_key'])
        target = literal(KB_ID + ':entity:' + row['object_key'])
        key = f'kb_id:{literal(KB_ID)},relation_id:{literal(row["id"])}'
        groups['06_relations.cypher'].append(
            f'MATCH (a:DLEntity {{uid:{source}}}),(b:DLEntity {{uid:{target}}}) '
            f'MERGE (a)-[r:{row["type"]} {{{key}}}]->(b) SET r.keywords={literal(row["keywords"])};')
        for card_id in row['evidence']:
            doc = literal(KB_ID + ':doc:' + card_id)
            groups['07_evidence.cypher'].append(
                f'MATCH (b:DLEntity {{uid:{target}}}),(d:DLDocument {{uid:{doc}}}) '
                f'MERGE (b)-[:SUPPORTED_BY {{{key}}}]->(d);')
    return groups


def write_modular_exports(cards, relations, directory=None):
    """Generate the notebook/demo bundle without changing the legacy export."""
    directory = Path(directory) if directory is not None else DATA / 'kb'
    directory.mkdir(parents=True, exist_ok=True)
    groups = modular_exports(cards, relations)
    manifest = {'kb_id': KB_ID, 'format': 'ordered-cypher-v1', 'files': [],
                'cards': len(cards), 'sources': len({c['url'] for c in cards}),
                'typed_relations': len(relations),
                'note': 'Generated from curated JSON inputs. Import in listed order into the demo database.'}
    for name, statements in groups.items():
        text = (f'// DiaLearn MAS | {name} | namespace {KB_ID}\n'
                '// Import files in manifest order. MERGE allows repeated import.\n\n'
                + '\n\n'.join(statements) + '\n')
        (directory / name).write_bytes(text.encode('utf-8'))
        manifest['files'].append({'name': name, 'statements': len(statements),
                                  'sha256': hashlib.sha256(text.encode('utf-8')).hexdigest()})
    (directory / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    return manifest


def main():
    cards = load_curated_cards(DATA)
    lines = ['// DiaLearn 2.2: web/PDF sources, typed links and evidence paths.',
             '// Upserts only. Runtime loader performs atomic namespace-scoped synchronization.',
             'CREATE CONSTRAINT dl_uid IF NOT EXISTS FOR (n:DLNode) REQUIRE n.uid IS UNIQUE;']
    sources = {}
    for card in cards:
        source = KB_ID + ':source:' + hashlib.sha256(card['url'].encode()).hexdigest()[:16]
        uid = KB_ID + ':doc:' + card['id']
        lines += [f'MERGE (s:DLNode:DLSource {{uid:{literal(source)}}}) SET s.kb_id={literal(KB_ID)},s.kind="source",s.label={literal(card["source_title"])},s.url={literal(card["url"])},s.source_kind={literal(card["kind"])};',
                  f'MERGE (d:DLNode:DLDocument {{uid:{literal(uid)}}}) SET d.kb_id={literal(KB_ID)},d.kind="document",d.card_id={literal(card["id"])},d.label={literal(card["title"])},d.text={literal(card["text"])},d.url={literal(card["url"])},d.body={literal(json.dumps(card,ensure_ascii=False))},d.locator={literal(card["locator"])},d.source_link={literal(card.get("source_link"))},d.passage_sha256={literal(card.get("passage_sha256"))};',
                  f'MATCH (d:DLDocument {{uid:{literal(uid)}}}),(s:DLSource {{uid:{literal(source)}}}) MERGE (d)-[:SOURCED_FROM]->(s);']
        for entity in card['entities']:
            normalized = canonical_query(entity)
            entity_uid = KB_ID + ':entity:' + normalized
            lines += [f'MERGE (e:DLNode:DLEntity {{uid:{literal(entity_uid)}}}) SET e.kb_id={literal(KB_ID)},e.kind="entity",e.label={literal(entity)},e.name={literal(normalized)};',
                      f'MATCH (d:DLDocument {{uid:{literal(uid)}}}),(e:DLEntity {{uid:{literal(entity_uid)}}}) MERGE (d)-[:MENTIONS]->(e);']
        source_info = sources.setdefault(card['url'], {'title': card['source_title'], 'url': card['url'],
                                                       'kind': card['kind'], 'accessed': card['accessed'],
                                                       'cards': []})
        if card.get('publisher'):
            source_info['publisher'] = card['publisher']
        mapping = {'id': card['id'], 'locator': card['locator'], 'text_sha256': card['content_sha256'],
                   'extraction': card.get('extraction', 'manual_vietnamese_summary')}
        mapping.update({key: card[key] for key in ('source_link', 'source_checked', 'section', 'pdf_page',
                                                   'passage_sha256', 'source_sha256', 'quote_excerpt', 'quote_lang') if key in card})
        source_info['cards'].append(mapping)
    relations = load_relations(DATA / 'kb_relations.json', {c['id']: c for c in cards}, canonical_query)
    for row in relations:
        for key, label in [('subject_key', 'subject'), ('object_key', 'object')]:
            entity_uid = literal(KB_ID + ':entity:' + row[key])
            lines.append(f'MERGE (e:DLNode:DLEntity {{uid:{entity_uid}}}) SET e.kb_id={literal(KB_ID)},e.kind="entity",e.name={literal(row[key])},e.label={literal(row[label])};')
        source_uid = literal(KB_ID + ':entity:' + row['subject_key'])
        target_uid = literal(KB_ID + ':entity:' + row['object_key'])
        key = f'kb_id:{literal(KB_ID)},relation_id:{literal(row["id"])}'
        lines.append(f'MATCH (a:DLEntity {{uid:{source_uid}}}),(b:DLEntity {{uid:{target_uid}}}) MERGE (a)-[r:{row["type"]} {{{key}}}]->(b) SET r.keywords={literal(row["keywords"])};')
        for card_id in row['evidence']:
            doc_uid = literal(KB_ID + ':doc:' + card_id)
            lines.append(f'MATCH (b:DLEntity {{uid:{target_uid}}}),(d:DLDocument {{uid:{doc_uid}}}) MERGE (b)-[:SUPPORTED_BY {{{key}}}]->(d);')
    lines.append(f'MATCH (d:DLDocument {{kb_id:{literal(KB_ID)}}})-[r:MENTIONS|SOURCED_FROM]->(n) RETURN d,r,n;')
    lines.append(f'MATCH p=(a:DLEntity {{kb_id:{literal(KB_ID)}}})-[r:{TYPED_EDGES}]->(b:DLEntity)-[e:SUPPORTED_BY]->(d:DLDocument)-[:SOURCED_FROM]->(s:DLSource) WHERE r.relation_id=e.relation_id RETURN p;')
    (DATA / 'knowledge_graph.cypher').write_text('\n\n'.join(lines) + '\n', encoding='utf-8')
    (DATA / 'knowledge_sources.json').write_text(json.dumps(list(sources.values()), ensure_ascii=False, indent=2), encoding='utf-8')
    manifest = write_modular_exports(cards, relations)
    print(f'Exported {len(cards)} cards from {len(sources)} sources.')
    print(f'Also wrote {len(manifest["files"])} ordered Cypher files in {DATA / "kb"}.')


if __name__ == '__main__':
    main()
