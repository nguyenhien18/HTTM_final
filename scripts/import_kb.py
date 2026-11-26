"""Validate the ordered Cypher bundle, optionally import it into real Neo4j."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app import settings
from app.cypher_kb import FILES, read_bundle as read_cypher_bundle


def read_bundle(directory=None):
    directory = Path(directory) if directory is not None else settings.DATA / 'kb'
    manifest, rows = read_cypher_bundle(directory)
    return manifest, {name:[q for _,q in statements] for name,statements in rows.items()}


def load_into_neo4j(directory=None):
    from neo4j import GraphDatabase
    manifest, groups = read_bundle(directory)
    with GraphDatabase.driver(settings.NEO4J_URI,
                              auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)) as driver:
        with driver.session(database=settings.NEO4J_DATABASE) as session:
            for query in groups['00_schema.cypher']:
                session.run(query).consume()

            def load(tx):
                for name in FILES[1:]:
                    for query in groups[name]:
                        tx.run(query).consume()
                return tx.run('MATCH (n:DLNode {kb_id:$kb}) RETURN n.kind AS kind,count(*) AS count',
                              kb=manifest['kb_id']).data()
            return session.execute_write(load)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', type=Path, default=settings.DATA / 'kb')
    parser.add_argument('--load', action='store_true', help='Import into the configured local Neo4j demo database')
    args = parser.parse_args()
    manifest, groups = read_bundle(args.directory)
    print(f'Validated {len(groups)} files, {sum(map(len, groups.values()))} statements, {manifest["cards"]} cards.')
    if args.load:
        print(json.dumps(load_into_neo4j(args.directory), ensure_ascii=False))


if __name__ == '__main__':
    main()
