import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = sorted((ROOT / 'extract').glob('*.jsonl'))
FILES = [p for p in FILES if p.name.count('.') == 1]
rows = [json.loads(line) for path in FILES for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
by_id = {r['stmt_id']: r for r in rows}
by_project = collections.defaultdict(list)
for row in rows:
    by_project[row['project_id']].append(row)

print('ROWS', len(rows), 'PROJECTS', len(by_project), 'UNIQUE IDs', len(by_id))
for field in ('parent_stmt_id', 'alternative_of'):
    links = [(r, r[field]) for r in rows if r.get(field)]
    bad = [(r, target) for r, target in links if target not in by_id or by_id[target]['project_id'] != r['project_id']]
    print('LINKS', field, len(links), 'BAD', len(bad))
    for r, target in bad:
        print(' BAD', r['stmt_id'], r['page'], repr(r['locator']), repr(target), repr(r.get('cross_reference')))

by_text = collections.defaultdict(list)
for r in rows:
    by_text[r['statement_text']].append(r)
dups = [group for group in by_text.values() if len(group) > 1]
print('DUP GROUPS', len(dups), 'EXTRA ROWS', sum(len(g)-1 for g in dups))
for group in dups:
    for r in group:
        print(' DUP', r['stmt_id'], r['page'], repr(r['locator']), 'parent=',r.get('parent_stmt_id'), 'alt=',r.get('alternative_of'), 'aim=',repr(r['aim']), 'unc=',repr(r.get('uncertainty_flag')))
    print(' TEXT', repr(group[0]['statement_text'][:500]))

cross = [r for r in rows if r.get('cross_reference')]
print('CROSS COUNT', len(cross))
for r in cross:
    print(' CROSS',r['stmt_id'],r['project_id'],r['page'],repr(r['locator']),repr(r['cross_reference']))
