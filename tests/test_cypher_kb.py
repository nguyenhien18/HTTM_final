import copy
from pathlib import Path

import pytest

from app.cypher_kb import CypherGraph, load_graph, load_snapshot
from app.knowledge import KnowledgeStore, canonical_query
from app.llm import Ollama
from app.semantic_graph import load_relations, validate_relations
from app import settings
from scripts.export_kb import write_modular_exports
from scripts.kb_authoring import load_curated_cards


def test_cypher_roundtrip_retains_all_curated_cards_and_relations():
    cards, relations = load_snapshot(settings.DATA / 'kb')
    assert cards == load_curated_cards(settings.DATA)
    original = load_relations(settings.DATA/'kb_relations.json', {c['id']:c for c in cards}, canonical_query)
    assert validate_relations(relations, {c['id']:c for c in cards}, canonical_query) == original
    _, graph = load_graph(settings.DATA / 'kb')
    assert len(graph.nodes) == 213
    assert len(graph.edges) == 256


def test_runtime_uses_only_cypher_without_authoring_json(tmp_path, monkeypatch):
    cards = copy.deepcopy(load_curated_cards(settings.DATA))
    relations = load_relations(settings.DATA/'kb_relations.json', {c['id']:c for c in cards}, canonical_query)
    cards[0]['text'] = 'Nội dung được nạp từ tệp Cypher trong phép kiểm thử.'
    write_modular_exports(cards, relations, tmp_path/'kb')
    monkeypatch.setattr(settings, 'DATA', tmp_path)
    store = KnowledgeStore(backend='sqlite', llm=Ollama(provider='off'))
    try:
        assert store.by_id['K01']['text'] == cards[0]['text']
        assert len(store.relations) == 7
        assert store.stats()['kb_source'] == 'cypher'
        assert not (tmp_path/'knowledge.json').exists()
        assert not (tmp_path/'kb_relations.json').exists()
    finally:
        store.close()


def test_missing_or_changed_cypher_is_not_replaced_with_json(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_snapshot(tmp_path)
    cards = load_curated_cards(settings.DATA)
    relations = load_relations(settings.DATA/'kb_relations.json', {c['id']:c for c in cards}, canonical_query)
    write_modular_exports(cards, relations, tmp_path)
    with (tmp_path/'03_web.cypher').open('ab') as file:
        file.write(b'// changed\n')
    with pytest.raises(ValueError, match='03_web.cypher'):
        load_snapshot(tmp_path)


def test_literal_strings_are_not_executed_or_split_at_semicolons():
    import json
    graph = CypherGraph()
    value = 'Tiếng Việt; "trích dẫn" \\ đường dẫn\n__import__("os")'
    graph.execute('MERGE (n:DLNode {uid:"test"}) SET n.text='+json.dumps(value,ensure_ascii=False)+';')
    assert graph.nodes['test']['properties']['text'] == value
    with pytest.raises(ValueError, match='Unsupported Cypher'):
        graph.execute('DELETE (n);')


def test_unbound_relationship_endpoint_is_rejected():
    graph=CypherGraph()
    for uid in ['a','b']:
        graph.execute(f'MERGE (n:DLNode {{uid:"{uid}"}});')
    with pytest.raises(ValueError, match='Expected'):
        graph.execute('MATCH (a:DLNode {uid:"a"}),(b:DLNode {uid:"b"}) MERGE (x)-[:MENTIONS]->(b);')
