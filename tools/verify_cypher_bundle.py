"""Compare every generated node/edge with real Neo4j, then roll back trial data."""
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
import sys
from uuid import uuid4
from zoneinfo import ZoneInfo

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from app import settings
from app.cypher_kb import load_graph, FILES
from app.knowledge import KnowledgeStore
from app.llm import Ollama
from scripts.import_kb import read_bundle
from neo4j import GraphDatabase


def canonical(rows):
    return sorted(json.dumps(row,ensure_ascii=False,sort_keys=True) for row in rows)


def main():
    manifest,graph=load_graph(settings.DATA/'kb')
    _,groups=read_bundle(settings.DATA/'kb')
    kb=manifest['kb_id'];trial=kb+':verify-bundle:'+uuid4().hex
    expected_nodes=canonical([{'labels':sorted(n['labels']),'properties':n['properties']} for n in graph.nodes.values()])
    expected_edges=canonical(list(graph.edges.values()))
    with GraphDatabase.driver(settings.NEO4J_URI,auth=(settings.NEO4J_USER,settings.NEO4J_PASSWORD)) as driver:
        with driver.session(database=settings.NEO4J_DATABASE) as session:
            tx=session.begin_transaction()
            try:
                for repeat in range(2):
                    for name in FILES[1:]:
                        for query in groups[name]:
                            tx.run(query.replace(kb,trial)).consume()
                    nodes=tx.run('MATCH (n:DLNode {kb_id:$kb}) RETURN labels(n) AS labels,properties(n) AS properties',kb=trial).data()
                    edges=tx.run('MATCH (a:DLNode {kb_id:$kb})-[r]->(b:DLNode {kb_id:$kb}) RETURN a.uid AS source,type(r) AS type,b.uid AS target,properties(r) AS properties',kb=trial).data()
                    nodes=json.loads(json.dumps(nodes,ensure_ascii=False).replace(trial,kb))
                    edges=json.loads(json.dumps(edges,ensure_ascii=False).replace(trial,kb))
                    for node in nodes: node['labels'].sort()
                    assert canonical(nodes)==expected_nodes, 'Node labels/properties differ'
                    assert canonical(edges)==expected_edges, 'Edge endpoints/properties differ'
            finally:
                tx.rollback()
            assert session.run('MATCH (n:DLNode {kb_id:$kb}) RETURN count(n) AS n',kb=trial).single()['n']==0
    store=KnowledgeStore(backend='neo4j',llm=Ollama(provider='off'))
    try:
        result=store.retrieve('Tiểu đường liên quan thế nào đến bệnh võng mạc?','kg')
        assert result['content_backend']=='neo4j'
        assert {'K33','K53'} <= {p['card_id'] for p in result['semantic_paths']}
        stats=store.stats();assert stats['kb_source']=='cypher'
    finally:
        store.close()
    report={'checked_at':datetime.now(ZoneInfo('Asia/Bangkok')).isoformat(),'passed':True,
            'files':len(FILES),'statements':sum(len(v) for v in groups.values()),
            'nodes':len(graph.nodes),'edges':len(graph.edges),'node_labels_properties_match':True,
            'edge_endpoints_properties_match':True,'reimport_idempotent':True,'trial_rolled_back':True,
            'runtime_kb_source':stats['kb_source'],'retrieval_content_backend':result['content_backend'],
            'G01_cards':sorted({p['card_id'] for p in result['semantic_paths'] if p['relation_id']=='G01'})}
    (settings.RESULTS/'v3').mkdir(exist_ok=True)
    (settings.RESULTS/'v3/cypher_bundle_verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))


if __name__=='__main__':main()
