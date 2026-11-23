"""Local configuration. Process environment takes precedence over .env."""
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parents[1]
if (ROOT / '.env').is_file():
    for line in (ROOT / '.env').read_text(encoding='utf-8-sig').splitlines():
        line = line.strip()
        if line and not line.startswith('#') and '=' in line:
            key, value = line.split('=', 1)
            if key.strip().replace('_', '').isalnum():
                os.environ.setdefault(key.strip(), value.strip().strip('\"\''))

DATA = ROOT / 'data'
ARTIFACTS = ROOT / 'artifacts'
RESULTS = ROOT / 'results'
GRAPH_BACKEND = os.getenv('GRAPH_BACKEND', 'sqlite')
NEO4J_URI = os.getenv('NEO4J_URI', 'bolt://127.0.0.1:7687')
NEO4J_USER = os.getenv('NEO4J_USER', 'neo4j')
NEO4J_PASSWORD = os.getenv('NEO4J_PASSWORD', '')
NEO4J_DATABASE = os.getenv('NEO4J_DATABASE', 'neo4j')
LLM_PROVIDER = os.getenv('LLM_PROVIDER', 'auto').lower()
OLLAMA_URL = os.getenv('OLLAMA_BASE_URL', 'http://127.0.0.1:11434').rstrip('/')
CHAT_MODEL = os.getenv('OLLAMA_CHAT_MODEL', 'qwen2.5:3b')
EMBED_MODEL = os.getenv('OLLAMA_EMBED_MODEL', 'bge-m3')
LLM_TIMEOUT = float(os.getenv('OLLAMA_TIMEOUT', '90'))
MAX_RETRIEVAL_ROUNDS = 2
MAX_REVISIONS = 2
