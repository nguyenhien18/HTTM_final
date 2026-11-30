"""Replay the frozen training experiment in tmp; never replace serving models."""
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RELEASE = ROOT/'results/retraining_20261130'


def hashes():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'artifacts').glob('*') if p.is_file()}


def main():
    before = hashes()
    work = ROOT/'tmp'/('training_replay_'+datetime.now().strftime('%Y%m%d_%H%M%S_%f'))
    work.mkdir(parents=True)
    ignore = shutil.ignore_patterns('__pycache__', 'retraining_*', 'current_*', 'v3')
    for name in ['app', 'scripts', 'data', 'artifacts', 'results']:
        shutil.copytree(ROOT/name, work/name, ignore=ignore)
    (work/'artifacts/release.json').unlink(missing_ok=True)
    for folder in ['artifacts', 'results']:
        for source in (RELEASE/'before'/folder).iterdir():
            shutil.copy2(source, work/folder/source.name)
    env = dict(os.environ, GRAPH_BACKEND='sqlite', LLM_PROVIDER='off', PYTHONIOENCODING='utf-8')
    checks = []
    for script in ['retrain_demo.py', 'train_classifier_ensemble.py', 'confirm_validation_threshold.py', 'promote_retrained.py']:
        print('Replaying', script, flush=True)
        with (work/(script+'.log')).open('w', encoding='utf-8') as log:
            result = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(work/'scripts'/script)], cwd=work, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=900)
        checks.append({'script': script, 'passed': result.returncode == 0})
        if result.returncode:
            raise RuntimeError(f'{script} failed; see {work/(script+".log")}')
    for name in ['classifier.npz', 'regressor.npz', 'masked_classifier.npz', 'intake_qtable.npy', 'intake_visits.npy']:
        if name.endswith('.npz'):
            with np.load(ROOT/'artifacts'/name, allow_pickle=False) as served, np.load(work/'artifacts'/name, allow_pickle=False) as replay:
                assert set(served.files) == set(replay.files)
                for key in served.files:
                    np.testing.assert_allclose(served[key], replay[key], atol=1e-10, rtol=0, err_msg=name+'/'+key)
        else:
            np.testing.assert_allclose(np.load(ROOT/'artifacts'/name), np.load(work/'artifacts'/name), atol=1e-10, rtol=0, err_msg=name)
        checks.append({'artifact': name, 'passed': True})
    assert before == hashes(), 'Serving artifacts changed during isolated replay'
    report = {'passed': True, 'scope': 'Reproducibility only; no new model selection or independent test evidence', 'workspace': str(work.relative_to(ROOT)), 'serving_unchanged': True, 'array_absolute_tolerance': 1e-10, 'checks': checks}
    (RELEASE/'reproducibility.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print('PASS: frozen training reproduced; serving artifacts unchanged.', flush=True)


if __name__ == '__main__':
    main()
