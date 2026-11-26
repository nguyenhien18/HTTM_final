"""Offline authoring inputs; the running application reads only data/kb/*.cypher."""
import json


def load_curated_cards(data_dir):
    originals = json.loads((data_dir / 'knowledge.json').read_text(encoding='utf-8'))
    imported = data_dir / 'kb_imported.json'
    if not imported.is_file():
        return originals
    extra = json.loads(imported.read_text(encoding='utf-8'))
    return [c | extra['original_locators'].get(c['id'], {}) for c in originals] + extra['cards']
