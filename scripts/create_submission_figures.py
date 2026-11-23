"""Plots for the release supplement, using current measured metrics."""
import json
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11})


def main():
    intake = json.loads((ROOT / 'results/intake_metrics.json').read_text(encoding='utf-8'))
    system = json.loads((ROOT / 'results/system_metrics.json').read_text(encoding='utf-8'))
    figure, axes = plt.subplots(1, 3, figsize=(13, 4.5))
    names = list(intake['evaluation'])
    for axis, key, label in zip(axes, ['mean_questions', 'mean_reward', 'balanced_accuracy'],
                                ['Số câu hỏi trung bình', 'Reward mô phỏng', 'Balanced accuracy']):
        values = [intake['evaluation'][name][key] for name in names]
        bars = axis.bar(names, values, color=['#247f83', '#8498aa', '#b3c4b7', '#d2b9a1'])
        axis.bar_label(bars, fmt='%.3f', padding=4, fontsize=9)
        axis.set_title(label)
        axis.set_ylim(0, 9 if key == 'mean_questions' else max(values) * 1.2)
        axis.tick_params(axis='x', rotation=20)
    figure.suptitle('Khảo sát từng bước · 38 mẫu test · một seed\nReward có chi phí hỏi và trọng số lỗi; chưa có đánh giá lâm sàng', fontsize=12)
    figure.tight_layout()
    figure.savefig(DOCS / 'intake_results.png', dpi=170)
    plt.close(figure)

    figure, axis = plt.subplots(figsize=(8.5, 4.5))
    names = list(system['architectures'])
    values = [system['architectures'][name]['correct'] for name in names]
    bars = axis.bar(['Chỉ truy xuất', 'Bỏ agent an toàn', 'Luồng đầy đủ'], values,
                    color=['#8498aa', '#b3c4b7', '#247f83'])
    axis.bar_label(bars, labels=[f'{v}/22' for v in values], padding=5)
    axis.set(ylim=(0, 26), ylabel='Số tình huống đúng',
             title='Bộ kiểm tra phát triển · 22 tình huống\nKiểm tra luồng và nguồn, không phải benchmark độc lập')
    figure.tight_layout()
    figure.savefig(DOCS / 'system_ablation.png', dpi=170)
    plt.close(figure)

    figure, axis = plt.subplots(figsize=(12, 8))
    axis.set(xlim=(0, 12), ylim=(0, 10))
    axis.axis('off')
    boxes = {
        'db': (2, 9, 3.3, .9, 'DB công khai · SQLite\n250 mẫu UCI / 442 Diabetes'),
        'web': (9.8, 9, 3.4, .9, 'Web + sách · 16 thẻ\nNIDDK / WHO'),
        'models': (2, 7.2, 3.3, 1, 'Hai MLP đầy đủ\nMasked MLP thiếu biến'),
        'kb': (9.8, 7.2, 3.4, 1, 'KB · Neo4j / SQLite\nTF-IDF + đồ thị + RRF'),
        'rl': (2, 5.25, 3.3, 1, 'Q-learning khảo sát\n2.048 trạng thái · 9 hành động'),
        'qa': (9.8, 5.25, 3.4, 1, 'Q-learning hỏi đáp\n8 trạng thái · 3 hành động'),
        'co': (6, 3.3, 5.7, 1.15, 'Coordinator + 8 agent chuyên trách\nSafety trước xử lý · nguồn + trace sau xử lý'),
        'ui': (6, 1.1, 5.7, 1, 'FastAPI + Web tiếng Việt\nPhiên RAM · lượt giao dịch · hết hạn / xóa')}
    for x, y, w, h, title in boxes.values():
        axis.add_patch(FancyBboxPatch((x-w/2, y-h/2), w, h, boxstyle='round,pad=.08',
                                      facecolor='#f4f7f9', edgecolor='#253f52'))
        axis.text(x, y, title, ha='center', va='center', fontsize=10)
    for a, b in [('db', 'models'), ('web', 'kb'), ('models', 'rl'), ('kb', 'qa'),
                 ('models', 'co'), ('rl', 'co'), ('qa', 'co'), ('co', 'ui')]:
        x, y, w, h, _ = boxes[a]
        xx, yy, ww, hh, _ = boxes[b]
        axis.add_patch(FancyArrowPatch((x, y-h/2), (xx, yy+hh/2), arrowstyle='-|>',
                                       mutation_scale=14, color='#536678', connectionstyle='arc3,rad=.02'))
    figure.tight_layout()
    figure.savefig(DOCS / 'architecture_v1.1.png', dpi=170, bbox_inches='tight')
    plt.close(figure)
    print('Created 3 release figures from current results.')


if __name__ == '__main__':
    main()
