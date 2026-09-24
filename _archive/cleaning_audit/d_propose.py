import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
rows = [json.loads(line) for path in sorted((ROOT / 'extract').glob('*.jsonl')) if path.name.count('.') == 1 for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
by_id = {r['stmt_id']: r for r in rows}
by_project = collections.defaultdict(list)
for r in rows:
    by_project[r['project_id']].append(r)
patches = []

def patch(r, field, new, reason):
    old = r.get(field)
    if old == new:
        return
    patches.append(dict(stmt_id=r['stmt_id'], field=field, old=old, new=new, reason=reason, agent='D'))

# The source section 5.1 begins on PDF page 10 and continues on page 11.
r = by_id['dekalb_vector-011']
patch(r, 'page', 10, 'Section 5.1 begins after the PAGE 10 marker of dekalb_vector.txt; recorded page 9 is incorrect.')

# The repeated quote contains distinct acts or terms for each row.
for parent, child, why in [
    ('cedar_google-060', 'cedar_google-072', 'same compliance wording supports separate exemption and rebate conditions'),
    ('liberty-001', 'liberty-002', 'same sentence gives developer and tenant separate annual payment obligations'),
    ('liberty-006', 'liberty-007', 'same Year 1 table line gives separate developer and tenant amounts'),
    ('liberty-008', 'liberty-009', 'same Years 2-10 table line gives separate developer and tenant amounts'),
    ('liberty-010', 'liberty-011', 'same Years 11-25 table line gives separate developer and tenant amounts'),
    ('stlouis-102', 'stlouis-103', 'same sentence gives e-waste disposal and annual proof obligations'),
    ('stlouis-125', 'stlouis-126', 'same sentence gives PUE standard and annual reporting obligations'),
]:
    r = by_id[child]
    old = r.get('uncertainty_flag')
    tag = f'shares quote with {parent}'
    new = f'{old}; {tag}' if old else tag
    patch(r, 'uncertainty_flag', new, why)

# Resolve explicit internal references only. A locator must be a full token;
# matching a parent section inside a subsection (or a statute number) is unsafe.
def norm(s):
    return re.sub(r'\s+', ' ', s.strip()).casefold()

def candidate_match(reference, locator):
    loc = locator.strip()
    if not loc:
        return None
    # Ignore generic prose locators and embedded references to other instruments.
    if not re.match(r'^(?:\d|Article\s|Paragraph\s|Recital\s|Exhibit\s|Schedule\s|Appendix\s|[IVX]+(?:\.|$))', loc, re.I):
        return None
    escaped = re.escape(loc)
    if loc[0].isdigit():
        # Numbers need a section cue, a list boundary, or to be the whole value.
        pattern = rf'(?<![\w.]){escaped}(?![\w.(])'
    else:
        pattern = rf'(?<!\w){escaped}(?![\w.(])'
    # Parenthesized letters distinguish e.g. Middlesex's 2(A) purposes
    # from its separate 2(a) payment triggers.
    flags = 0 if loc[0].isdigit() or re.search(r'\([A-Za-z]\)', loc) else re.I
    match = re.search(pattern, reference, flags)
    if not match:
        return None
    if loc[0].isdigit():
        before = reference[:match.start()]
        nearest = before[-25:]
        if not (re.search(r'(?:§|sections?|paragraphs?|arts?\.?|clauses?)\s*$', nearest, re.I)
                or re.search(r'(?:^|[;,])\s*$', nearest)
                or match.start() == 0):
            return None
    return match.start()

resolved = []
for r in rows:
    ref = r.get('cross_reference')
    if not ref:
        continue
    if r.get('cross_reference_stmt_id'):
        continue
    # An explicit same-document ID in the cross-reference wins.
    id_hits = [(m.start(), by_id[m.group()].get('stmt_id')) for m in re.finditer(r'\b' + re.escape(r['project_id']) + r'-\d+\b', ref) if m.group() in by_id]
    options = []
    if id_hits:
        options = [(pos, -100, target) for pos, target in id_hits]
    else:
        for target in by_project[r['project_id']]:
            pos = candidate_match(ref, str(target.get('locator') or ''))
            if pos is not None:
                options.append((pos, -len(str(target['locator'])), target['stmt_id']))
    if not options:
        continue
    # Tie on locator is the first statement in the document's source order.
    pos, neglen, target_id = min(options)
    target = by_id[target_id]
    patch(r, 'cross_reference_stmt_id', target_id, f"Internal reference {ref!r} matches {target['locator']!r} in {r['project_id']}; first matching row in source order.")
    resolved.append((r['stmt_id'], ref, target_id, target['locator']))

(OUT / 'd_patches.json').write_text(json.dumps(patches, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(OUT / 'd_resolved.tsv').write_text('stmt_id\tcross_reference\ttarget\ttarget_locator\n' + ''.join('\t'.join(map(str, x)) + '\n' for x in resolved), encoding='utf-8')
resolved_ids = {x[0] for x in resolved}
unresolved = [r for r in rows if r.get('cross_reference') and r['stmt_id'] not in resolved_ids]
(OUT / 'd_unresolved.tsv').write_text('stmt_id\tproject_id\tcross_reference\n' + ''.join('\t'.join((r['stmt_id'], r['project_id'], r['cross_reference'].replace('\t', ' ').replace('\n', ' '))) + '\n' for r in unresolved), encoding='utf-8')
assert len({(p['stmt_id'], p['field']) for p in patches}) == len(patches)
assert all(by_id[p['stmt_id']].get(p['field']) == p['old'] for p in patches)
assert all(by_id[p['new']]['project_id'] == by_id[p['stmt_id']]['project_id'] for p in patches if p['field'] == 'cross_reference_stmt_id')
print('patches', len(patches), collections.Counter(x['field'] for x in patches))
print('cross references', sum(bool(r.get('cross_reference')) for r in rows), 'resolved', len(resolved))
