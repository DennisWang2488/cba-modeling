"""Read-only candidate inventory for v1.2 enum and quantity review."""
import glob
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows():
    for path in sorted((ROOT / 'extract').glob('*.jsonl')):
        if path.name.endswith(('.mapped.jsonl', '.validated.jsonl')):
            continue
        for line in path.read_text(encoding='utf-8').splitlines():
            if line.strip():
                yield json.loads(line)


def main():
    out = ROOT / 'cleaning_work' / 'ac_candidates.tsv'
    with out.open('w', encoding='utf-8') as f:
        f.write('stmt_id\tstatus\tvalue\tunit\tdenominator\tduration\tfrequency\tflag\tstatement_text\n')
        for row in rows():
            q = row.get('quantity') or {}
            t = row.get('time') or {}
            st = row.get('statement_text') or ''
            flag = row.get('uncertainty_flag') or ''
            signal = q.get('unit') in {'days', 'other'} and (q.get('unit') == 'other' or re.search(r'\b(years?|months?|hours?)\b', str(t.get('duration')) + ' ' + st, re.I) is not None)
            signal |= q.get('denominator') == 'other'
            signal |= t.get('frequency') == 'annual' and re.search(r'\b(monthly|quarterly)\b', st, re.I) is not None
            signal |= re.search(r'\b(unit|frequency|enum)\b', flag, re.I) is not None
            signal |= q.get('status') == 'stated' and q.get('unit') == 'USD' and q.get('denominator') in (None, 'other')
            if signal:
                cells = [row['stmt_id'], q.get('status'), q.get('value'), q.get('unit'), q.get('denominator'), t.get('duration'), t.get('frequency'), flag, st]
                f.write('\t'.join(str(x).replace('\t', ' ').replace('\n', ' ') if x is not None else '' for x in cells) + '\n')
    print(out)


if __name__ == '__main__':
    main()
