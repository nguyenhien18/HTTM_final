"""Compatibility entry: v3 actual full-service audit; historical reports untouched."""
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.verify_full_v3 import main


if __name__=='__main__':
    # The maintained full audit always requires actual chat and embedding models.
    sys.argv=[arg for arg in sys.argv if arg!='--require-llm']
    raise SystemExit(main())
