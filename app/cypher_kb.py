"""Load the exported Cypher subset as a property graph without a DB service.

Supported: MERGE labelled nodes, MATCH endpoints + MERGE relationships, SET
literal properties, and the generated uniqueness constraint. No eval or Python
execution. Unknown syntax fails with file and line. Neo4j imports the same files.
"""
import hashlib
import json
from pathlib import Path
import re
from .kb_text import canonical_query

FILES = ['00_schema.cypher', '01_sources.cypher', '02_entities.cypher',
         '03_web.cypher', '04_pdf.cypher', '05_provenance.cypher',
         '06_relations.cypher', '07_evidence.cypher']
TOKEN = re.compile(r'\s*("(?:[^"\\]|\\.)*"|-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?|[A-Za-z_]\w*|->|[(){}\[\]:,.;=\-])')


def read_bundle(directory):
    directory = Path(directory)
    manifest = json.loads((directory / 'manifest.json').read_text(encoding='utf-8'))
    if manifest.get('format') != 'ordered-cypher-v1' or [f['name'] for f in manifest['files']] != FILES:
        raise ValueError('Danh sách hoặc thứ tự tệp Cypher không hợp lệ.')
    groups = {}
    for info in manifest['files']:
        raw = (directory / info['name']).read_bytes()
        if hashlib.sha256(raw).hexdigest() != info['sha256']:
            raise ValueError('Tệp đã thay đổi sau khi xuất: ' + info['name'])
        rows = [(i, s.strip()) for i, s in enumerate(raw.decode('utf-8').splitlines(), 1)
                if s.strip() and not s.lstrip().startswith('//')]
        if len(rows) != info['statements'] or any(not s.endswith(';') for _, s in rows):
            raise ValueError('Số câu lệnh hoặc dấu kết thúc không hợp lệ: ' + info['name'])
        groups[info['name']] = rows
    return manifest, groups


class CypherGraph:
    def __init__(self):
        self.nodes = {}
        self.edges = {}

    def execute(self, source):
        if source == 'CREATE CONSTRAINT dl_uid IF NOT EXISTS FOR (n:DLNode) REQUIRE n.uid IS UNIQUE;':
            return  # uniqueness is enforced by the uid-keyed node store
        tokens, offset = [], 0
        while offset < len(source):
            match = TOKEN.match(source, offset)
            if not match:
                raise ValueError('Unsupported token near ' + repr(source[offset:offset+40]))
            tokens.append(match[1]); offset = match.end()
        pos = 0

        def take(expected=None):
            nonlocal pos
            if pos >= len(tokens) or (expected is not None and tokens[pos] != expected):
                raise ValueError(f'Expected {expected!r} at token {pos}')
            token = tokens[pos]; pos += 1
            return token

        def peek():
            return tokens[pos] if pos < len(tokens) else None

        def value():
            token = take()
            if token == '{':
                result = {}
                while peek() != '}':
                    key = take(); take(':'); result[key] = value()
                    if peek() != ',': break
                    take(',')
                take('}'); return result
            if token == '[':
                result = []
                while peek() != ']':
                    result.append(value())
                    if peek() != ',': break
                    take(',')
                take(']'); return result
            if token.startswith('"') or token in {'null', 'true', 'false'} or re.fullmatch(r'-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?', token):
                return json.loads(token)
            raise ValueError('Only literal values are supported: ' + token)

        def pattern():
            take('('); variable = take(); labels = set()
            while peek() == ':':
                take(':'); labels.add(take())
            props = value() if peek() == '{' else {}
            take(')')
            return variable, labels, props

        def lookup(labels, props):
            uid = props.get('uid')
            node = self.nodes.get(uid)
            if node is None or not labels <= node['labels'] or any(node['properties'].get(k) != v for k,v in props.items()):
                raise ValueError('MATCH references a missing or incompatible node: ' + str(uid))
            return node

        bindings = {}
        operation = take()
        if operation == 'MERGE':
            var, labels, props = pattern()
            uid = props.get('uid')
            if not isinstance(uid, str) or not uid:
                raise ValueError('Node MERGE requires a nonempty uid')
            if uid in self.nodes:
                node = lookup(labels, props)
            else:
                node = self.nodes[uid] = {'labels': labels, 'properties': dict(props)}
            bindings[var] = node['properties']
        elif operation == 'MATCH':
            left_var, labels, props = pattern(); a = lookup(labels, props)
            take(','); right_var, labels, props = pattern(); b = lookup(labels, props)
            if left_var == right_var:
                raise ValueError('MATCH endpoint variables must be distinct')
            bindings[left_var], bindings[right_var] = a['properties'], b['properties']
            take('MERGE'); take('('); take(left_var); take(')'); take('-'); take('[')
            variable = None if peek() == ':' else take()
            take(':'); kind = take(); props = value() if peek() == '{' else {}
            take(']'); take('->'); take('('); take(right_var); take(')')
            edge_id = (a['properties']['uid'], kind, b['properties']['uid'],
                       json.dumps(props, ensure_ascii=False, sort_keys=True))
            edge = self.edges.setdefault(edge_id, {'source': edge_id[0], 'type': kind,
                                                  'target': edge_id[2], 'properties': dict(props)})
            if variable: bindings[variable] = edge['properties']
        else:
            raise ValueError('Unsupported Cypher statement: ' + operation)
        if peek() == 'SET':
            take('SET')
            while True:
                variable = take(); take('.'); key = take(); take('='); val = value()
                if variable not in bindings:
                    raise ValueError('Unbound SET variable: ' + variable)
                if val is None: bindings[variable].pop(key, None)
                else: bindings[variable][key] = val
                if peek() != ',': break
                take(',')
        take(';')
        if pos != len(tokens):
            raise ValueError('Trailing Cypher syntax is not supported')


def load_graph(directory):
    manifest, groups = read_bundle(directory)
    graph = CypherGraph()
    for name, rows in groups.items():
        for line, source in rows:
            try:
                graph.execute(source)
            except (ValueError, KeyError, TypeError) as error:
                raise ValueError(f'{name}:{line}: {error}') from error
    kb = manifest['kb_id']
    if any(n['properties'].get('kb_id') != kb for n in graph.nodes.values()):
        raise ValueError('Cypher bundle contains a foreign namespace')
    return manifest, graph


def load_snapshot(directory):
    manifest, graph = load_graph(directory)
    cards = []
    by_uid = {n['properties']['uid']:n['properties'] for n in graph.nodes.values()}
    for node in graph.nodes.values():
        if 'DLDocument' not in node['labels']: continue
        props = node['properties']; card = json.loads(props['body'])
        for field, prop in [('id','card_id'),('title','label'),('text','text'),('url','url')]:
            if card[field] != props[prop]:
                raise ValueError('Document body/properties mismatch: ' + props['card_id'])
        sources = [by_uid[e['target']] for e in graph.edges.values()
                   if e['source']==props['uid'] and e['type']=='SOURCED_FROM']
        mentioned = {by_uid[e['target']].get('name') for e in graph.edges.values()
                     if e['source']==props['uid'] and e['type']=='MENTIONS'}
        if (len(sources)!=1 or sources[0].get('url')!=card['url']
                or sources[0].get('source_kind')!=card['kind']):
            raise ValueError('Source edges/body mismatch: '+card['id'])
        if mentioned != {canonical_query(e) for e in card['entities']}:
            raise ValueError('MENTIONS edges/body mismatch: '+card['id'])
        cards.append(card)
    cards.sort(key=lambda c:c['id'])
    relations = []
    for edge in graph.edges.values():
        if edge['type'] in {'MENTIONS','SOURCED_FROM','SUPPORTED_BY'}: continue
        p = edge['properties']; a = by_uid[edge['source']]; b = by_uid[edge['target']]
        evidence = [by_uid[e['target']]['card_id'] for e in graph.edges.values()
                          if e['type']=='SUPPORTED_BY' and e['source']==edge['target']
                          and e['properties'].get('kb_id')==p['kb_id']
                          and e['properties'].get('relation_id')==p['relation_id']]
        relations.append({'id':p['relation_id'], 'subject':a['label'], 'object':b['label'],
                          'type':edge['type'], 'keywords':p['keywords'], 'evidence':evidence})
    relations.sort(key=lambda r:r['id'])
    if (len(cards)!=manifest['cards'] or len({c['url'] for c in cards})!=manifest['sources']
            or len(relations)!=manifest['typed_relations']):
        raise ValueError('Cypher graph does not match manifest counts')
    return cards, relations
