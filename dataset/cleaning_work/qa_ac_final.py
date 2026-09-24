"""Independent post-merge A/C and F9 integrity audit."""
import csv
import hashlib
import importlib.metadata
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

from ac_numeric import parse_q_value

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'cleaning_work'
sys.path.insert(0, str(WORK / 'python_deps'))


def load_extract(dirname):
    result = {}
    for path in sorted((ROOT / dirname).glob('*.jsonl')):
        if path.name.endswith(('.mapped.jsonl', '.validated.jsonl')):
            continue
        for line in path.read_text(encoding='utf-8').splitlines():
            if line.strip():
                row = json.loads(line)
                if row['stmt_id'] in result:
                    raise ValueError(f'duplicate ID {row["stmt_id"]}')
                result[row['stmt_id']] = row
    return result


def digest(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def main():
    original = load_extract('extract')
    cleaned = load_extract('extract_v1.1')
    with (ROOT / 'clauses_v1.1.csv').open(encoding='utf-8-sig', newline='') as f:
        csv_rows = list(csv.DictReader(f))
    csv_by_id = {r['stmt_id']: r for r in csv_rows}
    f9 = np.load(WORK / 'f9_embeddings.npz')
    f9_ids = [str(x) for x in f9['stmt_ids']]
    with (WORK / 'f9_assignments.csv').open(encoding='utf-8', newline='') as f:
        assignments = list(csv.DictReader(f))
    proposals = json.loads((WORK / 'ac_patch_proposals.json').read_text(encoding='utf-8'))
    issues = {}
    issues['deleted_ids'] = sorted(set(original) - set(cleaned))
    issues['added_ids'] = sorted(set(cleaned) - set(original))
    issues['statement_text_changed_ids'] = sorted(k for k in original.keys() & cleaned.keys()
                                                   if original[k]['statement_text'] != cleaned[k]['statement_text'])
    issues['csv_duplicate_ids'] = [k for k, n in Counter(r['stmt_id'] for r in csv_rows).items() if n > 1]
    issues['csv_missing_ids'] = sorted(set(cleaned) - set(csv_by_id))
    issues['csv_extra_ids'] = sorted(set(csv_by_id) - set(cleaned))
    issues['csv_statement_mismatch_ids'] = sorted(k for k in cleaned.keys() & csv_by_id.keys()
                                                   if cleaned[k]['statement_text'] != csv_by_id[k]['statement_text'])
    issues['f9_missing_final_ids'] = sorted(set(cleaned) - set(f9_ids))
    issues['f9_extra_final_ids'] = sorted(set(f9_ids) - set(cleaned))
    issues['f9_duplicate_ids'] = [k for k, n in Counter(f9_ids).items() if n > 1]
    issues['f9_assignments_order_or_role_mismatch_ids'] = [row['stmt_id'] for expected_id, row in zip(f9_ids, assignments)
                                                            if row['stmt_id'] != expected_id or row['role_L1'] != cleaned[expected_id]['role_L1']]
    if len(assignments) != len(f9_ids):
        issues['f9_assignments_length_mismatch'] = [len(assignments), len(f9_ids)]
    else:
        issues['f9_assignments_length_mismatch'] = []
    issues['f9_text_or_role_changed_ids'] = sorted(k for k in original.keys() & cleaned.keys() & set(f9_ids)
                                                  if original[k]['statement_text'] != cleaned[k]['statement_text']
                                                  or original[k]['role_L1'] != cleaned[k]['role_L1'])
    issues['q_value_num_mismatch_ids'] = []
    issues['q_status_mismatch_ids'] = []
    for k, row in cleaned.items():
        q = row['quantity']
        if k in csv_by_id:
            flat = csv_by_id[k]
            parsed = parse_q_value(q.get('value'))
            actual = flat.get('q_value_num', '')
            if parsed is None and actual not in ('', None):
                issues['q_value_num_mismatch_ids'].append(k)
            elif parsed is not None:
                try:
                    if float(actual) != parsed:
                        issues['q_value_num_mismatch_ids'].append(k)
                except (TypeError, ValueError):
                    issues['q_value_num_mismatch_ids'].append(k)
            if flat.get('q_status') != q.get('status') or flat.get('q_unit', '') != (q.get('unit') or '') or flat.get('q_denominator', '') != (q.get('denominator') or ''):
                issues['q_status_mismatch_ids'].append(k)
    issues['proposal_mismatches'] = []
    for p in proposals:
        obj = cleaned.get(p['stmt_id'])
        if not obj:
            issues['proposal_mismatches'].append(p['stmt_id'] + ':missing')
            continue
        for key in p['field'].split('.'):
            obj = obj.get(key) if isinstance(obj, dict) else None
        if obj != p['new']:
            issues['proposal_mismatches'].append(p['stmt_id'] + ':' + p['field'])
    old_book = json.loads((ROOT / 'codebook_v1.1.json').read_text(encoding='utf-8'))
    new_book = json.loads((ROOT / 'codebook_v1.2.json').read_text(encoding='utf-8'))
    diffs = []
    def compare(a, b, prefix=''):
        if isinstance(a, dict) and isinstance(b, dict):
            for key in sorted(a.keys() | b.keys()):
                compare(a.get(key), b.get(key), prefix + '.' + key if prefix else key)
        elif a != b:
            diffs.append(prefix)
    compare(old_book, new_book)
    expected = {'version', 'fields.quantity.unit', 'fields.quantity.denominator',
                'fields.time.frequency', 'fields.q_value_num',
                'role_definitions.R6_security_remedy', 'role_definitions.R8_governance'}
    issues['unexpected_codebook_diff_paths'] = sorted(set(diffs) - expected)
    role_fit = sorted(k for k, row in original.items()
                      if 'role' in (row.get('uncertainty_flag') or '').lower())
    output = {
        'counts': {'original': len(original), 'cleaned': len(cleaned), 'csv': len(csv_rows),
                   'f9_embeddings': len(f9_ids), 'f9_embedding_dims': int(f9['embeddings'].shape[1]),
                   'stated_cleaned': sum(r['quantity']['status'] == 'stated' for r in cleaned.values()),
                   'parsed_stated_cleaned': sum(r['quantity']['status'] == 'stated' and parse_q_value(r['quantity'].get('value')) is not None for r in cleaned.values()),
                   'stated_missing_unit': sum(r['quantity']['status'] == 'stated' and not r['quantity'].get('unit') for r in cleaned.values()),
                   'stated_missing_denominator': sum(r['quantity']['status'] == 'stated' and not r['quantity'].get('denominator') for r in cleaned.values()),
                   'absent_with_value': sum(r['quantity']['status'] == 'absent' and r['quantity'].get('value') not in (None, '') for r in cleaned.values()),
                   'codebook_diff_paths': diffs,
                   'role_fit_flag_ids': role_fit},
        'issues': issues,
    }
    (WORK / 'qa_ac_final.json').write_text(json.dumps(output, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    snapshot = next((Path.home() / '.cache' / 'huggingface' / 'hub' /
                     'models--sentence-transformers--all-MiniLM-L6-v2' / 'snapshots').glob('*'))
    config = json.loads((snapshot / 'sentence_bert_config.json').read_text(encoding='utf-8'))
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(str(snapshot), local_files_only=True)
    input_lengths = [len(tokenizer.encode(original[k]['statement_text'],
                                          add_special_tokens=True, truncation=False))
                     for k in f9_ids]
    metadata = {
        'model': 'sentence-transformers/all-MiniLM-L6-v2',
        'cached_snapshot_id': snapshot.name,
        'max_seq_length_tokens': config['max_seq_length'],
        'truncated_statement_count': sum(n > config['max_seq_length'] for n in input_lengths),
        'maximum_input_tokens': max(input_lengths),
        'embedding_dimension': int(f9['embeddings'].shape[1]),
        'n_rows': len(f9_ids), 'normalization': 'unit length',
        'ordered_stmt_id_sha256': digest('\n'.join(f9_ids)),
        'original_ordered_text_sha256': digest('\n'.join(original[k]['statement_text'] for k in f9_ids)),
        'final_ordered_text_sha256': digest('\n'.join(cleaned[k]['statement_text'] for k in f9_ids if k in cleaned)),
        'kmeans': {'k': 20, 'random_state': 42, 'n_init': 10},
        'packages': {name: importlib.metadata.version(name) for name in ['sentence-transformers', 'transformers', 'torch', 'scikit-learn', 'numpy']},
    }
    (WORK / 'f9_metadata.json').write_text(json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'counts': output['counts'], 'issue_counts': {k: len(v) for k, v in issues.items()}}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
