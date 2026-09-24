"""Local sentence embedding audit of role_L1, using unchanged statement_text."""
import csv
import json
import os
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEPS = ROOT / 'cleaning_work' / 'python_deps'
if DEPS.exists():
    sys.path.insert(0, str(DEPS))
os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TRANSFORMERS_OFFLINE'] = '1'

import numpy as np
from sklearn.cluster import KMeans
from sentence_transformers import SentenceTransformer


def load_rows():
    rows = []
    for path in sorted((ROOT / 'extract').glob('*.jsonl')):
        if path.name.endswith(('.mapped.jsonl', '.validated.jsonl')):
            continue
        for line in path.read_text(encoding='utf-8').splitlines():
            if line.strip():
                rows.append(json.loads(line))
    assert len(rows) == 2197, len(rows)
    return rows


def role_fit_uncertain(row):
    # The original flags use several phrasings: "no role maps", "does not fit",
    # and "role could arguably be", as well as the literal "role fit".
    return 'role' in (row.get('uncertainty_flag') or '').lower()


def main():
    rows = load_rows()
    out = ROOT / 'cleaning_work'
    snapshots = list((Path.home() / '.cache' / 'huggingface' / 'hub' /
                      'models--sentence-transformers--all-MiniLM-L6-v2' / 'snapshots').glob('*'))
    if not snapshots:
        raise RuntimeError('all-MiniLM-L6-v2 is not cached locally')
    model = SentenceTransformer(str(snapshots[0]), local_files_only=True)
    x = model.encode([r['statement_text'] for r in rows], batch_size=64,
                     normalize_embeddings=True, show_progress_bar=True, convert_to_numpy=True)
    np.savez_compressed(out / 'f9_embeddings.npz', embeddings=x.astype('float32'),
                        stmt_ids=np.array([r['stmt_id'] for r in rows]))
    km = KMeans(n_clusters=20, random_state=42, n_init=10)
    labels = km.fit_predict(x)
    with (out / 'f9_assignments.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['stmt_id', 'project_id', 'cluster', 'role_L1', 'role_fit_uncertainty'])
        for row, label in zip(rows, labels):
            writer.writerow([row['stmt_id'], row['project_id'], int(label), row['role_L1'],
                             int(role_fit_uncertain(row))])
    summary = []
    for label in range(20):
        indices = np.flatnonzero(labels == label)
        counts = Counter(rows[i]['role_L1'] for i in indices)
        role_fit_count = sum(role_fit_uncertain(rows[i]) for i in indices)
        dists = np.linalg.norm(x[indices] - km.cluster_centers_[label], axis=1)
        central = indices[np.argsort(dists)[:3]]
        top_count = max(counts.values())
        item = {
            'cluster': label, 'n': len(indices), 'role_distribution': dict(sorted(counts.items())),
            'largest_role_share': round(top_count / len(indices), 4),
            'mixed_role_flag': top_count / len(indices) <= 0.6,
            'role_fit_uncertainty_count': role_fit_count,
            'role_fit_uncertainty_share': round(role_fit_count / len(indices), 4),
            'role_fit_dominated_flag': role_fit_count / len(indices) > 0.5,
            'central_statements': [{k: rows[i].get(k) for k in ['stmt_id', 'role_L1', 'statement_text']} for i in central],
        }
        summary.append(item)
    (out / 'f9_clusters.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    with (out / 'f9_clusters.csv').open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['cluster', 'n', 'largest_role_share', 'mixed_role_flag',
                                               'role_fit_uncertainty_count', 'role_fit_uncertainty_share',
                                               'role_fit_dominated_flag', 'role_distribution',
                                               'central_stmt_ids'])
        writer.writeheader()
        for item in summary:
            writer.writerow({**{k: item[k] for k in writer.fieldnames if k not in {'role_distribution', 'central_stmt_ids'}},
                             'role_distribution': json.dumps(item['role_distribution'], sort_keys=True),
                             'central_stmt_ids': ';'.join(x['stmt_id'] for x in item['central_statements'])})
    print(json.dumps({'rows': len(rows), 'clusters': len(summary),
                      'mixed_clusters': [s['cluster'] for s in summary if s['mixed_role_flag']],
                      'role_fit_dominated_clusters': [s['cluster'] for s in summary if s['role_fit_dominated_flag']]}, indent=2))


if __name__ == '__main__':
    main()
