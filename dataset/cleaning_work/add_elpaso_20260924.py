"""Add El Paso (Meta / Wurldwide "Project Seafox") to the corpus, 24 Sept 2026.

FAS ("Before Breaking Ground", Sept 2026) treats three El Paso documents together as one agreement; so do we (one project_id,
like Festus): the Chapter 380 Economic Development Program Agreement (OCR), the Chapter 312 tax abatement agreement (OCR) and the
Stan Roberts Sr. Avenue road development agreement with its Dec 2023 council resolution (text layer). Downloaded from fas.org.

Steps (idempotent):
  1. concatenate sources/pdftext/elpaso_380.txt, elpaso_312.txt, elpaso_road.txt -> elpaso_combined.txt, pages renumbered 1..N
  2. merge the three coded parts (380 / 312 / DA) -> dataset/extract/elpaso.jsonl + ledger, stmt_ids renumbered elpaso-001..,
     parent / alternative / cross-reference ids rewritten
  3. derive obligor_canon/label, q_value_num, cross_reference_stmt_id, codebook_version -> dataset/extract_v1.1/elpaso.jsonl
  4. validate all 21 documents, map_pass, merge, money table, decision variables
  5. changelog: existing rows must be unchanged apart from rule consequences (logged); added rows are logged as one line
Run: python dataset/cleaning_work/add_elpaso_20260924.py [<folder with elpaso_380/312/DA .jsonl and .ledger.json>]
Without the folder, steps 1-2 are skipped and the committed dataset/extract/elpaso.jsonl is used (normal rebuild: run after
rebuild_20260924.py, which rebuilds the other 20 documents).
"""
import contextlib, csv, io, json, re, subprocess, sys
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parent
sys.path.insert(0, str(BASE)); sys.path.insert(0, str(BASE / 'cleaning_work'))
import validate, map_pass
from ac_numeric import build_money_table, parse_q_value

PARTS = Path(sys.argv[1]) if len(sys.argv) > 1 else None
TXT = ROOT / 'sources' / 'pdftext'
work = BASE / 'cleaning_work'; dest = BASE / 'extract_v1.1'
AGENT = '20260924_add_elpaso'
SOURCES = dict(pima_blue='pima', middlesex='middlesex_cba', frye='frye', deforest='deforest', desoto='desoto', frederick='frederick_cba_fas',
               lancaster='lancaster', warrenton='warrenton', liberty='liberty', cedar_qts='cedar_qts_resolution', cedar_google='cedar_google',
               hermantown='hermantown', stlouis='stlouis_combined', stlouis_ord='stlouis_final', loudoun_crossmill='loudoun_crossmill',
               festus='festus_combined', piqua='piqua', beaverdam='beaverdam', dekalb_vector='dekalb_vector', port_washington='port_washington',
               elpaso='elpaso_combined')

if PARTS is not None:
    # 1. combined text
    out, n = [], 0
    for name in ('elpaso_380', 'elpaso_312', 'elpaso_road'):
        pages = re.split(r'=====PAGE \d+=====\n?', (TXT / f'{name}.txt').read_text(encoding='utf-8'))[1:]
        for p in pages:
            n += 1
            out.append(f'=====PAGE {n}=====\n{p}')
    (TXT / 'elpaso_combined.txt').write_text(''.join(out), encoding='utf-8')
    print('combined pages', n)

    # 2. merge parts, renumber
    rows, ledger = [], {'sections': [], 'skipped': []}
    for part in ('380', '312', 'DA'):
        rows += [json.loads(l) for l in (PARTS / f'elpaso_{part}.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
        lg = json.loads((PARTS / f'elpaso_{part}.ledger.json').read_text(encoding='utf-8'))
        ledger['sections'] += lg.get('sections', []); ledger['skipped'] += lg.get('skipped', [])
        if lg.get('note'):
            ledger.setdefault('notes', {})[part] = lg['note']
    rows.sort(key=lambda r: (int(r['page']), int(r['stmt_id'].rsplit('-', 1)[1])))
    ids = {r['stmt_id']: f'elpaso-{i:03d}' for i, r in enumerate(rows, 1)}
    assert len(ids) == len(rows), 'duplicate stmt_id across parts'
    for r in rows:
        r['stmt_id'] = ids[r['stmt_id']]
        for f in ('parent_stmt_id', 'alternative_of'):
            if r.get(f):
                r[f] = ids[r[f]]
        r['project_id'] = 'elpaso'
    for s in ledger['sections']:
        s['rows'] = [ids[x] for x in s['rows']]
    for s in ledger['skipped']:
        s['reason'] = re.sub(r'elpaso-\d{3}', lambda m: ids[m.group(0)], s['reason'])
    raw = BASE / 'extract' / 'elpaso.jsonl'
    raw.write_text('\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n', encoding='utf-8', newline='\n')
    (BASE / 'extract' / 'elpaso.ledger.json').write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding='utf-8')

raw = BASE / 'extract' / 'elpaso.jsonl'
rows = [json.loads(l) for l in raw.read_text(encoding='utf-8').splitlines() if l.strip()]
ledger = json.loads((BASE / 'extract' / 'elpaso.ledger.json').read_text(encoding='utf-8'))

# 3. derived fields, as for the other documents
omap_path = BASE / 'obligor_map.csv'
omap = {r['obligor']: r for r in csv.DictReader(omap_path.open(encoding='utf-8-sig'))}
new_labels = []
by_loc = {}
for r in rows:
    by_loc.setdefault(r['locator'], r['stmt_id'])
for r in rows:
    m = omap.get(r.get('obligor'))
    if m is None:
        canon = r.get('obligor_type') if r.get('obligor_type') in ('developer', 'city', 'tenant', 'third_party', 'both', 'none') else 'both'
        m = {'obligor': r.get('obligor'), 'obligor_canon': canon, 'obligor_label': r.get('obligor')}
        omap[r.get('obligor')] = m; new_labels.append(m)
    r['obligor_canon'], r['obligor_label'] = m['obligor_canon'], m['obligor_label']
    q = r.get('quantity') or {}
    r['q_value_num'] = parse_q_value(q.get('value')) if q.get('status') == 'stated' else None
    r['cross_reference_stmt_id'] = None
    prefix = r['locator'].split(':')[0] + ':' if ':' in r['locator'] else ''
    for tok in re.split(r'[,;]\s*|\s+and\s+', str(r.get('cross_reference') or '')):
        tok = re.sub(r'^(Section|Sections|§|Article)\s*', '', tok.strip()).strip()
        for cand in (prefix + tok, tok):
            if tok and cand in by_loc and by_loc[cand] != r['stmt_id']:
                r['cross_reference_stmt_id'] = by_loc[cand]; break
        if r['cross_reference_stmt_id']:
            break
    r['codebook_version'] = 'v1.3'
(dest / 'elpaso.jsonl').write_text('\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n', encoding='utf-8', newline='\n')
(dest / 'elpaso.ledger.json').write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding='utf-8')
if new_labels:
    with omap_path.open('a', encoding='utf-8', newline='') as f:
        csv.DictWriter(f, fieldnames=['obligor', 'obligor_canon', 'obligor_label']).writerows(new_labels)
print('elpaso rows', len(rows), 'new obligor labels', len(new_labels), 'xref resolved', sum(1 for r in rows if r['cross_reference_stmt_id']))

# 4. validate, map, merge
BEFORE = work / 'snapshots' / 'clauses_v1.1_before_elpaso.csv'
if not BEFORE.exists():
    BEFORE.write_bytes((BASE / 'clauses_v1.1.csv').read_bytes())
reports = []
for pid, src in SOURCES.items():
    with contextlib.redirect_stdout(io.StringIO()):
        reports.append(validate.main(pid, TXT / f'{src}.txt', dest / f'{pid}.jsonl', dest / f'{pid}.ledger.json'))
bad = [(r['project_id'], r['rows_with_issues'], r['span_not_found'], r['bad_json_lines']) for r in reports
       if r['rows_with_issues'] or r['span_not_found'] or r['bad_json_lines']]
print('Validation: documents', len(reports), 'rows', sum(r['rows'] for r in reports), 'documents with issues', bad)
assert not bad, 'validation failure'
(work / 'validation_summary.json').write_text(json.dumps(reports, indent=2, ensure_ascii=False), encoding='utf-8')
map_pass.main([str(dest / f'{pid}.jsonl.validated.jsonl') for pid in SOURCES])
subprocess.run([sys.executable, str(BASE / 'merge.py'), '--extract-dir', str(dest), '--output', str(BASE / 'clauses_v1.1.csv'), '--codebook-version', 'v1.3'], check=True)
print('money rows', build_money_table(dest, BASE / 'money_terms.csv'))
subprocess.run([sys.executable, str(BASE / 'build_decision_variables.py')], check=True, stdout=subprocess.DEVNULL)

# 5. changelog
old = pd.read_csv(BEFORE, dtype=str, keep_default_na=False).set_index('stmt_id')
new = pd.read_csv(BASE / 'clauses_v1.1.csv', dtype=str, keep_default_na=False).set_index('stmt_id')
kept = new.loc[old.index]
assert (kept.statement_text == old.statement_text).all(), 'an existing quote changed'
log = [dict(stmt_id='elpaso-*', field='ROWS_ADDED', old=json.dumps(None), new=json.dumps(len(new) - len(old)),
            reason='El Paso (Meta/Wurldwide) Ch.380 agreement, Ch.312 tax abatement and Stan Roberts road DA added as project elpaso; coded under codebook v1.3',
            agent=AGENT)]
for field in old.columns:
    for sid in old.index[old[field] != kept[field]]:
        log.append(dict(stmt_id=sid, field=field, old=json.dumps(old.loc[sid, field] or None), new=json.dumps(kept.loc[sid, field] or None),
                        reason='consequence of adding elpaso (shared rules or obligor map)', agent=AGENT))
# obligor labels first used by elpaso (recomputed each run, so a rerun logs the same lines)
added = sorted(set(new.loc[new.project_id.eq('elpaso'), 'obligor']) - set(old.obligor))
log += [dict(stmt_id='obligor_map', field='obligor_label_added', old=json.dumps(None), new=json.dumps(o),
             reason=f"new label from elpaso, canon {omap[o]['obligor_canon']} from obligor_type", agent=AGENT) for o in added]
prior = pd.read_csv(BASE / 'changelog_v1.1.csv', dtype=str, keep_default_na=False, encoding='utf-8-sig')
prior = prior[prior.agent.ne(AGENT)]
pd.concat([prior, pd.DataFrame(log)], ignore_index=True).to_csv(BASE / 'changelog_v1.1.csv', index=False, encoding='utf-8-sig', lineterminator='\n')
print('changelog lines', len(log), 'existing rows changed', len(log) - 1 - len(added))
