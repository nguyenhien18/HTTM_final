"""Unit/DOM checks are deterministic. Real services have a separate live audit."""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ['GRAPH_BACKEND'] = 'sqlite'
os.environ['LLM_PROVIDER'] = 'off'
