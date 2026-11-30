"""Train masked MLP and sequential Q-learning using the existing seed-42 split.

Labels are public survey labels, rewards are simulated. Test is evaluated only
after network checkpoint, threshold and baseline parameters have been selected.
"""
import copy
import json
import platform
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import numpy as np
import pandas as pd
from sklearn.metrics import balanced_accuracy_score, f1_score, roc_auc_score
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler

from app.intake import (BINS, FIELDS, FINISH, MIN_ANSWERS, QUESTION_COST,
                        MaskedPredictor, legal_actions, outside_confidence_band, state_id)
from app.models import CLASS_FIELDS
from app.settings import ARTIFACTS, DATA, RESULTS


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def dataset():
    frame = pd.read_csv(DATA / 'early_stage.csv').drop_duplicates().reset_index(drop=True)
    frame = frame[frame.Age >= 18].reset_index(drop=True)
    x = frame.iloc[:, :-1].copy()
    x['Gender'] = x.Gender.map({'Male': 1, 'Female': 0})
    for column in x.columns[2:]:
        x[column] = x[column].map({'Yes': 1, 'No': 0})
    y = frame['class'].map({'Positive': 1, 'Negative': 0}).to_numpy()
    split = json.loads((RESULTS / 'classifier_split.json').read_text(encoding='utf-8'))
    parts = [set(split[k]) for k in ['train', 'validation', 'test']]
    assert len(frame) == 250 and len(set.union(*parts)) == len(frame)
    assert not any(parts[i] & parts[j] for i, j in [(0, 1), (0, 2), (1, 2)])
    return x.to_numpy(float), y, split


def masks(rng, n, repeats):
    known = (rng.random((n * repeats, 16)) < rng.uniform(0, 1, (n * repeats, 1))).astype(float)
    known[::repeats] = 1  # also retain complete examples
    return known


def main():
    if (ARTIFACTS/'release.json').exists():
        raise SystemExit('A trained demo release is active. Run the legacy notebook study in isolation; see docs/MODEL_TRAINING.md.')
    seed = 42
    rng = np.random.default_rng(seed)
    x, y, split = dataset()
    tr, va, te = (np.array(split[k]) for k in ['train', 'validation', 'test'])
    scaler = StandardScaler().fit(x[tr])
    z = scaler.transform(x)
    repeats = 24
    train_x = np.repeat(z[tr], repeats, axis=0)
    train_y = np.repeat(y[tr], repeats)
    val_x = np.repeat(z[va], repeats, axis=0)
    val_y = np.repeat(y[va], repeats)
    val_mask = masks(np.random.default_rng(71), len(va), repeats)
    val_input = np.concatenate([val_x * val_mask, val_mask], axis=1)
    model = MLPClassifier(hidden_layer_sizes=(32, 16), random_state=seed,
                          batch_size=64, learning_rate_init=.001, alpha=.01)
    best, patience, history = -np.inf, 0, []
    for epoch in range(1, 201):
        known = masks(rng, len(tr), repeats)
        model.partial_fit(np.concatenate([train_x * known, known], axis=1), train_y, classes=[0, 1])
        probability = model.predict_proba(val_input)[:, 1]
        auc = float(roc_auc_score(val_y, probability))
        history.append({'epoch': epoch, 'train_loss': float(model.loss_), 'validation_auc': auc})
        if auc > best + 1e-5:
            best, checkpoint, best_epoch, patience = auc, copy.deepcopy(model), epoch, 0
        else:
            patience += 1
        if patience >= 25:
            break
    model = checkpoint
    val_probability = model.predict_proba(val_input)[:, 1]
    threshold = float(max(np.arange(.1, .901, .025), key=lambda t: (
        balanced_accuracy_score(val_y, val_probability >= t), -abs(.5 - t))))
    arrays = {'mean': scaler.mean_, 'scale': scaler.scale_}
    for i, (w, b) in enumerate(zip(model.coefs_, model.intercepts_)):
        arrays[f'w{i}'], arrays[f'b{i}'] = w, b
    np.savez_compressed(ARTIFACTS / 'masked_classifier.npz', **arrays)
    write(ARTIFACTS / 'masked_classifier.json', {
        'fields': CLASS_FIELDS, 'threshold': threshold, 'seed': seed,
        'best_epoch': best_epoch, 'input': '16 standardized values multiplied by mask + 16 mask flags',
        'scaler_fit': 'train only', 'split_file': 'results/classifier_split.json',
        'known_feature_validation': '24 masks per validation row, fixed seed 71',
    })
    predictor = MaskedPredictor()
    raw_va = np.repeat(x[va], repeats, axis=0)
    assert np.allclose(predictor.scores(raw_va, val_mask), val_probability)
    write(RESULTS / 'masked_history.json', history)

    # Precompute all eight-question subsets without consulting held-out labels.
    all_known = np.zeros((256, 16))
    for mask in range(256):
        for i, field in enumerate(FIELDS):
            all_known[mask, CLASS_FIELDS.index(field)] = bool(mask & (1 << i))
    scores = predictor.scores(np.repeat(x, 256, axis=0), np.tile(all_known, (len(x), 1))).reshape(len(x), 256)

    def terminal(row, mask):
        predicted = scores[row, mask] >= threshold
        if predicted == bool(y[row]):
            return 1.
        return -1. if y[row] else -.25

    q = np.zeros((256 * BINS, FINISH + 1))
    visits = np.zeros_like(q, dtype=np.int64)
    train_rng = np.random.default_rng(123)
    learning_history = []
    episodes = 40000
    for episode in range(episodes):
        row, mask, total = int(train_rng.choice(tr)), 0, 0.
        epsilon = max(.05, .6 * (1 - episode / episodes))
        for _ in range(9):
            state = state_id(mask, scores[row, mask])
            legal = legal_actions(mask)
            action = int(train_rng.choice(legal)) if train_rng.random() < epsilon else max(legal, key=lambda a: (q[state, a], -a))
            visits[state, action] += 1
            alpha = 1 / visits[state, action] ** .6
            if action == FINISH:
                reward, target = terminal(row, mask), terminal(row, mask)
            else:
                next_mask = mask | (1 << action)
                next_state = state_id(next_mask, scores[row, next_mask])
                reward = -QUESTION_COST
                target = reward + max(q[next_state, a] for a in legal_actions(next_mask))
            q[state, action] += alpha * (target - q[state, action])
            total += reward
            if action == FINISH:
                break
            mask = next_mask
        if episode % 1000 == 0:
            learning_history.append({'episode': episode, 'reward': total, 'epsilon': epsilon})
    np.save(ARTIFACTS / 'intake_qtable.npy', q)
    np.save(ARTIFACTS / 'intake_visits.npy', visits)

    def rollout(row, strategy, confidence=(.15, .85), random=None):
        mask, asked = 0, []
        while True:
            state = state_id(mask, scores[row, mask])
            legal = legal_actions(mask)
            if strategy == 'rl':
                seen = [a for a in legal if visits[state, a] > 0]
                action = max(seen, key=lambda a: (q[state, a], -a)) if seen else legal[0]
            elif strategy == 'random':
                action = int(random.choice(legal))
            elif strategy == 'confidence' and FINISH in legal and outside_confidence_band(scores[row, mask], confidence):
                action = FINISH
            else:
                action = legal[0]
            if action == FINISH:
                return {'row': int(row), 'questions': len(asked), 'fields': asked,
                        'truth': int(y[row]), 'label': int(scores[row, mask] >= threshold),
                        'score': float(scores[row, mask]),
                        'reward': terminal(row, mask) - QUESTION_COST * len(asked)}
            asked.append(FIELDS[action])
            mask |= 1 << action

    grid = [(lo, hi) for lo in [.1, .15, .2, .25] for hi in [.65, .75, .85, .9]]
    confidence = max(grid, key=lambda c: np.mean([rollout(row, 'confidence', c)['reward'] for row in va]))
    evaluation = {}
    for name in ['rl', 'fixed', 'confidence', 'random']:
        random = np.random.default_rng(2026)
        rows = [rollout(row, name, confidence, random) for row in te]
        truth, pred = [r['truth'] for r in rows], [r['label'] for r in rows]
        evaluation[name] = {'n': len(rows), 'mean_reward': float(np.mean([r['reward'] for r in rows])),
                            'mean_questions': float(np.mean([r['questions'] for r in rows])),
                            'balanced_accuracy': float(balanced_accuracy_score(truth, pred)),
                            'f1': float(f1_score(truth, pred)),
                            'auc': float(roc_auc_score(truth, [r['score'] for r in rows])), 'cases': rows}
    write(RESULTS / 'intake_metrics.json', {
        'seed': seed, 'python': platform.python_version(), 'episodes': episodes,
        'states': 256 * BINS, 'actions': len(FIELDS) + 1, 'minimum_answers': MIN_ANSWERS,
        'question_cost': QUESTION_COST, 'fields': FIELDS, 'threshold': threshold,
        'train_n': len(tr), 'validation_n': len(va), 'test_n': len(te),
        'checkpoint_epoch': best_epoch, 'baseline_confidence_validation_selected': list(confidence),
        'reward': 'correct +1; false negative -1; false positive -0.25; each question -0.025; gamma=1',
        'history': learning_history, 'evaluation': evaluation,
        'limitation': 'One small public survey, one split. Train labels drive simulated rewards. No clinical outcome, probability calibration or independent population validation. No claim that RL is better in general.',
    })
    print(json.dumps({k: {a: b for a, b in v.items() if a != 'cases'} for k, v in evaluation.items()}, indent=2))


if __name__ == '__main__':
    main()
