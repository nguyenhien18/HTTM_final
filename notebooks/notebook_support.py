"""Paths and output isolation for reproducible notebook runs."""
import os
from pathlib import Path


def initialize(root):
    from app import settings
    output = Path(os.environ.get('DIALEARN_OUTPUT_ROOT', str(root))).resolve()
    data, artifacts, results = (output/name for name in ['data','artifacts','results'])
    for path in [data,artifacts,results]:
        path.mkdir(parents=True, exist_ok=True)
    settings.DATA, settings.ARTIFACTS, settings.RESULTS = data, artifacts, results
    settings.GRAPH_BACKEND = 'sqlite'
    settings.LLM_PROVIDER = 'off'
    return data, artifacts, results
