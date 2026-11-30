"""Provenance graph, lexical/dense retrieval and inspectable evidence paths."""
import hashlib
import json
import re
import sqlite3

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from . import settings
from .llm import LLMUnavailable, Ollama
from .kb_text import normalize, canonical_query
from .cypher_kb import load_snapshot
from .semantic_graph import (
    BROAD_QUESTION, PATH_MATCH, PATH_RETURN, RELATION_LABELS, TYPED_EDGES,
    graph_link_counts, validate_relations, local_paths, relation_terms,
)

KB_ID = 'dialearn-v2'


class KnowledgeUnavailable(RuntimeError):
    pass


class UnavailableKnowledgeStore:
    """Explicit capability loss; no substitute cards or fabricated provenance."""
    def __init__(self, llm):
        self.llm, self.backend, self.cards, self.by_id = llm, 'unavailable', [], {}
        self.graph_warning = 'Bộ KB Cypher bị thiếu hoặc không hợp lệ. Hãy kiểm tra manifest và khôi phục bộ tệp.'

    def stats(self):
        return {'backend': 'unavailable', 'connected': False, 'documents': 0, 'dense_ready': False,
                'error': self.graph_warning, 'graph_warning': self.graph_warning}

    def retrieve(self, *args, **kwargs):
        raise KnowledgeUnavailable(self.graph_warning)

    def graph(self, *args, **kwargs):
        raise KnowledgeUnavailable(self.graph_warning)

    def close(self):
        pass


TOPICS = {
    'tests': ('xet nghiem|chan doan|hba1c|a1c|luc doi|nhin an|nhin doi|fpg|ogtt|dung nap glucose|tu khang the|albumin nieu|microalbumin nieu|muc tieu|theo doi|tai kham|tan suat do', ['K03', 'K04', 'K05', 'K13']),
    'symptoms': ('trieu chung|bieu hien|tieu nhieu|khat nhieu|nhin mo|sut can', ['K06', 'K07']),
    'nutrition': ('an uong|dinh duong|khau phan|thuc pham|bua an|thuc don|an gi|an deu dan|chia dia|do uong|tra khong duong|chat xo', ['K09', 'K16']),
    'lifestyle': ('van dong|tap luyen|the duc|di bo|ngu|sinh hoat|dpp|thay doi loi song|nhat ky', ['K10', 'K11']),
    'complications': ('bien chung|ban chan|than|mat|vong mac|gian dong tu|thi luc|dot quy|tim mach|rang mieng|nuou|than kinh ngoai bien|than kinh tu chu|te chan|cham chich|albumin nieu|microalbumin nieu', ['K14']),
    'medication': ('thuoc|insulin|metformin|dieu tri|nhom cham soc|bac si', ['K01', 'K12', 'K15']),
    'overview': ('nguyen nhan|di truyen|khang insulin|tip 1|tip 2|thai ky|loai benh|tien tieu duong|tien su gia dinh|yeu to nguy co', ['K01', 'K02', 'K08']),
}
OUTSIDE = re.compile(r'\b(gia vang|lai suat|co phieu|chung khoan|bong da|thoi tiet|ve may bay|thu do|lap trinh|viet code|java udp|mua may tinh)\b')
OTHER_CONDITION = re.compile(r'\b(?:viem phoi|viem gan|viem ruot thua|sot ret|sot xuat huyet|cam cum|covid|hen suyen|benh gout|ung thu|mat bi bui|bui bay vao mat|di vat)\b')


def explicit_outside(question):
    text = canonical_query(question)
    return bool(OUTSIDE.search(text) or OTHER_CONDITION.search(text))


def query_topics(question):
    text = canonical_query(question)
    return [name for name, (pattern, _) in TOPICS.items() if re.search(r'\b(?:' + pattern + r')\b', text)]


def in_domain(question):
    text = canonical_query(question)
    return bool(text) and not explicit_outside(question) and bool(query_topics(text) or re.search(r'\b(tieu duong|glucose)\b', text))


def load_cards(data_dir):
    return load_snapshot(data_dir / 'kb')[0]


class KnowledgeStore:
    def __init__(self, backend=None, llm=None):
        self.backend = backend or settings.GRAPH_BACKEND
        self.llm = llm or Ollama()
        self.cards, relations = load_snapshot(settings.DATA / 'kb')
        if len({c['id'] for c in self.cards}) != len(self.cards):
            raise ValueError('ID tri thức bị trùng.')
        self.by_id = {c['id']: c for c in self.cards}
        self.relations = validate_relations(relations, self.by_id, canonical_query)
        self.card_topics = {c['id']: [t for t, (_, ids) in TOPICS.items() if c['id'] in ids] or c.get('topics', ['overview']) for c in self.cards}
        self.aliases = sorted({canonical_query(e) for c in self.cards for e in c['entities']} |
                              {r[k] for r in self.relations for k in ('subject_key', 'object_key')})
        self.driver = None
        self.dense = None
        self.embedding_warning = None
        self.graph_warning = None
        # Derived local cache is isolated per process/store; never rewrite tracked DB.
        self.db = sqlite3.connect(':memory:', check_same_thread=False)
        if self.backend == 'neo4j':
            try:
                self._init_neo4j()
            except Exception:
                self.driver = None
                self.backend = 'sqlite'
                self.graph_warning = 'Neo4j không kết nối được; dùng kho SQLite dựng từ bộ Cypher đã kiểm tra.'
        if self.backend == 'sqlite':
            with self.db as db:
                db.executescript('CREATE TABLE IF NOT EXISTS documents(id TEXT PRIMARY KEY, body TEXT); CREATE TABLE IF NOT EXISTS mentions(doc_id TEXT, entity TEXT, PRIMARY KEY(doc_id,entity));')
                with db:
                    db.execute('DELETE FROM documents')
                    db.execute('DELETE FROM mentions')
                    for card in self.cards:
                        db.execute('INSERT INTO documents VALUES(?,?)', (card['id'], json.dumps(card, ensure_ascii=False)))
                        db.executemany('INSERT OR IGNORE INTO mentions VALUES(?,?)', [(card['id'], canonical_query(e)) for e in card['entities']])
        elif self.backend != 'neo4j':
            raise ValueError('GRAPH_BACKEND phải là neo4j hoặc sqlite')
        self.vectorizer = TfidfVectorizer(analyzer='char_wb', ngram_range=(2, 5), sublinear_tf=True)
        self.matrix = self.vectorizer.fit_transform([canonical_query(c['title'] + ' ' + c['text'] + ' ' + ' '.join(c['entities'])) for c in self.cards])
        self._init_embeddings()

    def _query(self, query, **params):
        return self.driver.execute_query(query, **params, database_=settings.NEO4J_DATABASE)[0]

    def _init_neo4j(self):
        from neo4j import GraphDatabase
        self.driver = GraphDatabase.driver(settings.NEO4J_URI,
                                          auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD),
                                          connection_timeout=5, connection_acquisition_timeout=8,
                                          max_transaction_retry_time=5)
        try:
            self.driver.verify_connectivity()
            self._query('CREATE CONSTRAINT dl_uid IF NOT EXISTS FOR (n:DLNode) REQUIRE n.uid IS UNIQUE')
            rows = []
            for c in self.cards:
                rows.append(dict(c, uid=KB_ID + ':doc:' + c['id'],
                                 source_uid=KB_ID + ':source:' + hashlib.sha256(c['url'].encode()).hexdigest()[:16],
                                 entities=[{'uid': KB_ID + ':entity:' + canonical_query(e), 'name': e} for e in c['entities']],
                                 body=json.dumps(c, ensure_ascii=False), topics=self.card_topics[c['id']]))
            prefix = KB_ID + ':entity:'
            uids = ([r['uid'] for r in rows] + [r['source_uid'] for r in rows]
                    + [e['uid'] for r in rows for e in r['entities']]
                    + [prefix + r[k] for r in self.relations for k in ('subject_key', 'object_key')])

            def sync(tx):
                # Only this application's namespace is changed, in one transaction.
                tx.run('MATCH (n:DLNode {kb_id:$kb}) WHERE NOT n.uid IN $uids DETACH DELETE n', kb=KB_ID, uids=uids).consume()
                tx.run('MATCH (:DLNode {kb_id:$kb})-[r:MENTIONS|SOURCED_FROM]->(:DLNode {kb_id:$kb}) DELETE r', kb=KB_ID).consume()
                tx.run(f'MATCH (:DLNode {{kb_id:$kb}})-[r:{TYPED_EDGES}|SUPPORTED_BY]->(:DLNode {{kb_id:$kb}}) '
                       'WHERE r.kb_id=$kb DELETE r', kb=KB_ID).consume()
                tx.run('''UNWIND $rows AS row
                    MERGE (d:DLNode:DLDocument {uid:row.uid})
                    SET d.kb_id=$kb,d.card_id=row.id,d.label=row.title,d.kind='document',
                        d.text=row.text,d.url=row.url,d.body=row.body,d.topics=row.topics,
                        d.locator=row.locator,d.source_link=row.source_link,d.passage_sha256=row.passage_sha256
                    MERGE (s:DLNode:DLSource {uid:row.source_uid})
                    SET s.kb_id=$kb,s.label=row.source_title,s.url=row.url,s.kind='source',s.source_kind=row.kind
                    MERGE (d)-[:SOURCED_FROM]->(s)
                    WITH d,row UNWIND row.entities AS item
                    MERGE (e:DLNode:DLEntity {uid:item.uid})
                    SET e.kb_id=$kb,e.label=item.name,e.name=split(item.uid, ':entity:')[1],e.kind='entity'
                    MERGE (d)-[:MENTIONS]->(e)''', rows=rows, kb=KB_ID).consume()
                for kind in RELATION_LABELS:
                    tx.run(f'''UNWIND $rows AS row
                        MERGE (a:DLNode:DLEntity {{uid:$prefix+row.subject_key}})
                        SET a.kb_id=$kb,a.kind='entity',a.name=row.subject_key,a.label=row.subject
                        MERGE (b:DLNode:DLEntity {{uid:$prefix+row.object_key}})
                        SET b.kb_id=$kb,b.kind='entity',b.name=row.object_key,b.label=row.object
                        MERGE (a)-[r:{kind} {{kb_id:$kb,relation_id:row.id}}]->(b)
                        SET r.keywords=row.keywords
                        WITH b,row UNWIND row.evidence AS id
                        MATCH (d:DLDocument {{uid:$doc_prefix+id}})
                        MERGE (b)-[:SUPPORTED_BY {{kb_id:$kb,relation_id:row.id}}]->(d)''',
                           rows=[r for r in self.relations if r['type'] == kind],
                           kb=KB_ID, prefix=prefix, doc_prefix=KB_ID + ':doc:').consume()
            with self.driver.session(database=settings.NEO4J_DATABASE) as session:
                session.execute_write(sync)
        except Exception:
            self.driver.close()
            raise

    def _init_embeddings(self):
        if not self.llm.has(self.llm.embed_model) or self.llm.provider == 'off':
            self.embedding_warning = 'Chưa có embedding; truy xuất từ khóa và đồ thị vẫn hoạt động.'
            return
        texts = [c['title'] + '\n' + c['text'] for c in self.cards]
        digest = hashlib.sha256(json.dumps([self.llm.embed_model, texts], ensure_ascii=False).encode()).hexdigest()
        cache = settings.ARTIFACTS / 'knowledge_embeddings.npz'
        try:
            if cache.exists():
                with np.load(cache, allow_pickle=False) as saved:
                    if str(saved['digest']) == digest:
                        self.dense = saved['vectors'].copy()
            if self.dense is None:
                self.dense = self.llm.embed(texts)
                np.savez_compressed(cache, digest=digest, vectors=self.dense)
            if self.dense.shape[0] != len(self.cards) or not np.isfinite(self.dense).all():
                raise LLMUnavailable('Cache embedding không hợp lệ.')
            if self.driver:
                self._query('''UNWIND $rows AS row MATCH (d:DLDocument {uid:row.uid}) SET d.embedding=row.vector''',
                            rows=[{'uid': KB_ID + ':doc:' + c['id'], 'vector': self.dense[i].tolist()} for i, c in enumerate(self.cards)])
                self._query('''CREATE VECTOR INDEX dl_vector_v2 IF NOT EXISTS FOR (d:DLDocument) ON (d.embedding)
                    OPTIONS {indexConfig:{`vector.dimensions`:$dimensions,`vector.similarity_function`:'cosine'}}''', dimensions=self.dense.shape[1])
                self._query("CALL db.awaitIndex('dl_vector_v2', 30)")
        except Exception as exc:
            self.embedding_warning = 'Embedding chưa sẵn sàng: ' + type(exc).__name__
            self.dense = None

    def close(self):
        if self.driver:
            self.driver.close()
        self.db.close()

    def graph_scores(self, question):
        text = canonical_query(question)
        aliases = [a for a in self.aliases if re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', text)]
        if not aliases:
            return {}
        if self.driver:
            rows = self._query('''MATCH (d:DLDocument {kb_id:$kb})-[:MENTIONS]->(e:DLEntity {kb_id:$kb})
                WHERE e.name IN $names RETURN d.card_id AS id,count(DISTINCT e) AS hits ORDER BY hits DESC,id''', kb=KB_ID, names=aliases)
            return {r['id']: r['hits'] for r in rows if r['id'] in self.by_id}
        with self.db as db:
            marks = ','.join('?' for _ in aliases)
            return {id: hits for id, hits in db.execute(f'SELECT doc_id,count(*) FROM mentions WHERE entity IN ({marks}) GROUP BY doc_id', aliases) if id in self.by_id}

    def search_paths(self, question):
        canonical = canonical_query(question)
        terms = relation_terms(canonical, self.relations)
        if not terms:
            return []
        broad = bool(BROAD_QUESTION.search(canonical))
        if self.driver:
            rows = self._query(PATH_MATCH + '''
                WITH a,r,b,d,s,size([word IN r.keywords WHERE word IN $terms]) AS hits
                WHERE hits>0 OR ($broad AND type(r)='MAY_CAUSE_COMPLICATION' AND a.name IN $terms)
                ''' + PATH_RETURN + ', hits ORDER BY hits DESC, relation_id, card_id LIMIT 24',
                               kb=KB_ID, terms=terms, broad=broad)
            return [dict(r) for r in rows if r['card_id'] in self.by_id]
        matched = []
        for row in self.relations:
            hits = len(set(row['keywords']) & set(terms))
            if hits or (broad and row['type'] == 'MAY_CAUSE_COMPLICATION' and row['subject_key'] in terms):
                matched.extend(dict(p, hits=hits) for p in local_paths([row], self.by_id))
        return sorted(matched, key=lambda p: (-p['hits'], p['relation_id'], p['card_id']))[:24]

    def retrieve(self, question, method='hybrid', k=3, expanded=False, graph_question=None):
        if method not in {'tfidf', 'kg', 'hybrid', 'dense'}:
            raise ValueError('Phương pháp không hợp lệ')
        canonical = canonical_query(question)
        if not in_domain(question):
            return {'documents': [], 'in_scope': False, 'max_cosine': 0,
                    'backend': self.backend, 'content_backend': 'none', 'method': method,
                    'executed_retrievers': [], 'graph_available': False,
                    'query': question, 'normalized_query': canonical, 'topics': [],
                    'matched_entities': [], 'expanded': expanded, 'warnings': [], 'cypher': None,
                    'semantic_paths': [],
                    'graph': {'nodes': [], 'edges': [], 'backend': self.backend, 'live': False}}
        topics = query_topics(question)
        search = canonical + (' ' + ' '.join(TOPICS[t][0].replace('|', ' ') for t in topics) if expanded else '')
        sim = (self.matrix @ self.vectorizer.transform([search]).T).toarray().ravel()
        warnings = [self.graph_warning] if self.graph_warning else []
        paths = []
        try:
            gs = {id: score for id, score in self.graph_scores(search).items() if id in self.by_id}
            graph_available = True
        except Exception:
            gs, graph_available = {}, False
            warnings.append('Đồ thị không phản hồi; lượt này dùng dữ liệu đã nạp và từ khóa.')
        ranks = {'tfidf': [self.cards[i]['id'] for i in sorted(range(len(sim)), key=lambda i: (-sim[i], self.cards[i]['id'])) if sim[i] > .035]}
        if gs:
            ranks['kg'] = sorted(gs, key=lambda id: (-gs[id], id))
        if graph_available and method in {'kg', 'hybrid'}:
            try:
                paths = self.search_paths(graph_question or question)
            except Exception:
                warnings.append('Không đọc được quan hệ chuyên ngành; tiếp tục với truy xuất cơ bản.')
        if paths:
            ranks['kg_path'] = list(dict.fromkeys(p['card_id'] for p in paths))
        dense_scores = {}
        if self.dense is not None and method in {'hybrid', 'dense'}:
            try:
                vec = self.llm.embed([canonical])[0]
                if self.driver and graph_available:
                    rows = self._query("CALL db.index.vector.queryNodes('dl_vector_v2', $k, $vector) YIELD node,score WHERE node.kb_id=$kb RETURN node.card_id AS id,score", k=min(30, len(self.cards)), vector=vec.tolist(), kb=KB_ID)
                    dense_scores = {r['id']: r['score'] for r in rows if r['id'] in self.by_id}
                else:
                    dense_scores = dict(zip(self.by_id, map(float, self.dense @ vec)))
                ranks['dense'] = sorted(dense_scores, key=lambda id: (-dense_scores[id], id))
            except LLMUnavailable:
                warnings.append('Embedding lỗi; đã dùng các bộ truy xuất còn lại.')
            except Exception:
                warnings.append('Vector index không phản hồi; đã dùng các bộ truy xuất còn lại.')
        if method == 'hybrid':
            selected = list(ranks)
        elif method == 'kg':
            selected = [name for name in ('kg', 'kg_path') if name in ranks]
        else:
            selected = [method] if method in ranks else []
        if not selected and method == 'dense':
            selected = ['tfidf']
            warnings.append('Dense chưa sẵn sàng; dùng TF-IDF và ghi rõ bộ thực thi.')
        scores, contributors = {}, {}
        for name in selected:
            for rank, id in enumerate(ranks[name], 1):
                scores[id] = scores.get(id, 0) + 1 / (20 + rank)
                contributors.setdefault(id, []).append(name)
        # Specific topics filter broad disease hubs. Multi-topic questions retain their union.
        if topics:
            eligible = {id for id in scores if set(self.card_topics[id]) & set(topics)}
            if eligible:
                scores = {id: s for id, s in scores.items() if id in eligible}
        ordered = sorted(scores, key=lambda id: (-scores[id], id))[:k]
        scoped = in_domain(question) and (float(sim.max()) >= .08 or max(dense_scores.values(), default=0) >= .45)
        bodies = self.by_id
        content_backend = 'json-cache' if self.driver else 'sqlite'
        if self.driver and ordered and graph_available:
            try:
                rows = self._query('MATCH (d:DLDocument {kb_id:$kb}) WHERE d.card_id IN $ids RETURN d.card_id AS id,d.body AS body', kb=KB_ID, ids=ordered)
                bodies = {r['id']: json.loads(r['body']) for r in rows}
                content_backend = 'neo4j'
            except Exception:
                warnings.append('Không đọc được nội dung Neo4j; dùng bản KB đã nạp.')
        documents = []
        if scoped:
            for rank, id in enumerate(ordered, 1):
                if id not in bodies:
                    continue
                i = list(self.by_id).index(id)
                documents.append(dict(bodies[id], rank=rank, rank_score=round(scores[id], 6),
                                      cosine=round(float(sim[i]), 6), dense_score=round(dense_scores.get(id, 0), 6),
                                      topics=self.card_topics[id], retrievers=contributors[id]))
        returned_ids = {d['id'] for d in documents}
        used_paths = [p | {'backend': self.backend, 'label': RELATION_LABELS[p['type']]}
                      for p in paths if p['card_id'] in returned_ids]
        return {'documents': documents, 'in_scope': scoped, 'max_cosine': round(float(sim.max()), 6),
                'backend': self.backend, 'content_backend': content_backend, 'method': method,
                'executed_retrievers': selected, 'graph_available': graph_available,
                'query': question, 'normalized_query': canonical, 'topics': topics,
                'matched_entities': [a for a in self.aliases if re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', canonical)],
                'expanded': expanded, 'warnings': warnings,
                'semantic_paths': used_paths,
                'cypher': PATH_MATCH + ' ' + PATH_RETURN if used_paths and self.driver else (
                    'MATCH (d:DLDocument)-[:MENTIONS]->(e:DLEntity) WHERE d.kb_id=$kb AND e.name IN $names RETURN d.card_id,count(e)'),
                'graph': self.graph([d['id'] for d in documents])}

    def graph(self, ids=None):
        chosen = ids if ids is not None else list(self.by_id)
        if self.driver:
            try:
                rows = self._query('''MATCH (d:DLDocument {kb_id:$kb}) WHERE d.card_id IN $ids
                    OPTIONAL MATCH (d)-[r:MENTIONS|SOURCED_FROM]->(n:DLNode {kb_id:$kb})
                    RETURN d{.uid,.label,.kind,.card_id,.url} AS document,
                           n{.uid,.label,.kind,.url} AS target,type(r) AS relation''', kb=KB_ID, ids=chosen)
                nodes, edges = {}, []
                for row in rows:
                    d, n = row['document'], row['target']
                    nodes[d['uid']] = d
                    if n:
                        nodes[n['uid']] = n
                        edges.append({'source': d['uid'], 'target': n['uid'], 'type': row['relation']})
                paths = self._query(PATH_MATCH + ' AND d.card_id IN $ids ' + PATH_RETURN,
                                    kb=KB_ID, ids=chosen)
                self.add_semantic_edges(nodes, edges, paths, KB_ID + ':entity:', KB_ID + ':doc:')
                return {'nodes': list(nodes.values()), 'edges': edges, 'backend': 'neo4j', 'live': True}
            except Exception:
                return {'nodes': [], 'edges': [], 'backend': 'neo4j', 'live': False, 'error': 'Neo4j không phản hồi.'}
        nodes, edges = {}, []
        for id in chosen:
            if id not in self.by_id:
                continue
            c = self.by_id[id]
            uid = 'doc:' + id
            nodes[uid] = {'uid': uid, 'label': c['title'], 'kind': 'document', 'card_id': id, 'url': c['url']}
            source = 'source:' + hashlib.sha256(c['url'].encode()).hexdigest()[:12]
            nodes[source] = {'uid': source, 'label': c['source_title'], 'kind': 'source', 'url': c['url']}
            edges.append({'source': uid, 'target': source, 'type': 'SOURCED_FROM'})
            for key, entity in {canonical_query(entity): entity for entity in c['entities']}.items():
                e = 'entity:' + key
                nodes[e] = {'uid': e, 'label': entity, 'kind': 'entity'}
                edges.append({'source': uid, 'target': e, 'type': 'MENTIONS'})
        paths = [p for p in local_paths(self.relations, self.by_id) if p['card_id'] in chosen]
        self.add_semantic_edges(nodes, edges, paths, 'entity:', 'doc:')
        return {'nodes': list(nodes.values()), 'edges': edges, 'backend': 'sqlite', 'live': False}

    @staticmethod
    def add_semantic_edges(nodes, edges, paths, entity_prefix, doc_prefix):
        added = set()
        for row in paths:
            subject = entity_prefix + row['subject_key']
            obj = entity_prefix + row['object_key']
            card = doc_prefix + row['card_id']
            for uid, label in [(subject, row['subject']), (obj, row['object'])]:
                nodes.setdefault(uid, {'uid': uid, 'label': label, 'kind': 'entity'})
            code = row['relation_id']
            for start, end, kind in [(subject, obj, row['type']), (obj, card, 'SUPPORTED_BY')]:
                key = (code, start, end, kind)
                if key not in added:
                    edges.append({'source': start, 'target': end, 'type': kind, 'relation_id': code})
                    added.add(key)

    def stats(self):
        connected = True
        if self.driver:
            try:
                self._query('RETURN 1 AS ok')
            except Exception:
                connected = False
        return {'backend': self.backend, 'connected': connected, 'documents': len(self.cards),
                'kb_source': 'cypher', 'kb_files': 8,
                'entities': len(self.aliases), 'sources': len({c['url'] for c in self.cards}),
                'web_sources': len({c['url'] for c in self.cards if c['kind'] == 'web'}),
                'pdf_sources': len({c['url'] for c in self.cards if c['kind'] == 'book'}),
                'imported_cards': sum(c.get('extraction') == 'verified_section_vietnamese_summary' for c in self.cards),
                'mentions': sum(len(set(canonical_query(e) for e in c['entities'])) for c in self.cards),
                'semantic_relations': len(self.relations),
                'semantic_relation_types': graph_link_counts(self.relations),
                'relation_evidence_links': sum(len(r['evidence']) for r in self.relations),
                'web_cards': sum(c['kind'] == 'web' for c in self.cards),
                'book_cards': sum(c['kind'] == 'book' for c in self.cards),
                'dense_ready': self.dense is not None, 'embedding_warning': self.embedding_warning,
                'graph_warning': self.graph_warning,
                'schema': 'Document -MENTIONS-> Entity; Entity -[typed]-> Entity -SUPPORTED_BY-> Document -SOURCED_FROM-> Source',
                'namespace': KB_ID}
