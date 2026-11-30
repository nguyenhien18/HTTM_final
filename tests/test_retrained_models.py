"""The serving release must reproduce frozen training exports, not stale scores."""
import hashlib
import json
from pathlib import Path

import numpy as np
import pytest
from sklearn.datasets import load_diabetes

from app import models
from app.models import CLASS_FIELDS, REG_FIELDS, Predictor
from scripts.train_intake import dataset

ROOT = Path(__file__).resolve().parents[1]
RELEASE = ROOT/'results/retraining_20261130'
pytestmark = pytest.mark.skipif(not (ROOT/'artifacts/release.json').exists(), reason='No retrained serving release')


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def test_serving_artifacts_and_metrics_match_release_manifest():
    release = read(ROOT/'artifacts/release.json')
    assert all(release['approvals'].values())
    for relative, digest in release['files'].items():
        assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest() == digest, relative
    assert read(ROOT/'results/current_intake_metrics.json')['model_version'] == hashlib.sha256((ROOT/'artifacts/masked_classifier.npz').read_bytes()).hexdigest()[:16]


def test_exported_ensemble_reproduces_all_frozen_reference_predictions():
    x, _, _ = dataset()
    model = Predictor('classifier')
    reference = read(RELEASE/'ensemble/serving_evaluation.json')
    assert model.meta['ensemble_members'] == 5
    assert model.meta['threshold'] == reference['threshold']
    for row in reference['test_predictions']:
        result = model.predict(dict(zip(CLASS_FIELDS, x[row['id']])))
        assert result['score'] == pytest.approx(row['prediction'], abs=1.1e-6)
        assert result['label'] == int(row['prediction'] >= reference['threshold'])


def test_exported_regressor_reproduces_all_frozen_reference_predictions():
    x, _ = load_diabetes(scaled=False, return_X_y=True)
    model = Predictor('regressor')
    for row in read(RELEASE/'regressor_test_predictions.json'):
        result = model.predict(dict(zip(REG_FIELDS, x[row['id']])))
        assert result['prediction'] == pytest.approx(row['prediction'], abs=.00051)


def test_corruption_in_any_ensemble_member_rejects_entire_model(tmp_path, monkeypatch):
    arrays = Predictor('classifier').weights
    arrays['ensemble_w2'][-1, 0, 0] = np.nan
    np.savez_compressed(tmp_path/'classifier.npz', **arrays)
    (tmp_path/'classifier.json').write_text((ROOT/'artifacts/classifier.json').read_text(encoding='utf-8'), encoding='utf-8')
    monkeypatch.setattr(models, 'ARTIFACTS', tmp_path)
    with pytest.raises(ValueError, match='ensemble'):
        Predictor('classifier')
