"""Add three documents to the corpus, 11 Oct 2026.

  pima_acquisition  Pima County "Project Blue" land-sale Acquisition Agreement CT2500000038 (Humphrey's Peak Properties).
                    Holds the binding jobs, wage, liquidated-damage and buy-back terms; pima_blue codes only the MOA.
                    Source text: sources/pima/acquisition_agreement_CT2500000038.txt
  cedar_qts_full    QTS Cedar Rapids Amended & Restated Development Agreement (full text, OCR of sources/cedar_qts_full.pdf
                    with dataset/ocr_pdf.py). cedar_qts codes only the approval resolution.
                    Source text: sources/pdftext/cedar_qts_full.txt
  wallingford       Wallingford CT Qualified Data Center Host Municipality Fee Agreement (Gotspace), 2021, unsigned copy.
                    Source text: sources/pdftext/wallingford.txt

Raw extracts (codebook v1.2 fields) are in dataset/extract/<pid>.jsonl + .ledger.json.
Steps (idempotent):
  1. derive obligor_canon/label, q_value_num, cross_reference_stmt_id, codebook_version -> dataset/extract_v1.1/<pid>.jsonl
  2. validate and map_pass the three new documents only (existing documents are unchanged, so they are not re-run)
  3. merge (codebook v1.3), money table, decision variables
  4. check that every existing row is unchanged; changelog lines ROWS_ADDED per document and new obligor labels
Run: python dataset/cleaning_work/add_pima_cedar_wallingford_20261011.py
Then: python dataset/build_workbook.py
"""
import contextlib, csv, io, json, re, subprocess, sys
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parent
sys.path.insert(0, str(BASE)); sys.path.insert(0, str(BASE / 'cleaning_work'))
import validate, map_pass
from ac_numeric import build_money_table, parse_q_value

work = BASE / 'cleaning_work'; dest = BASE / 'extract_v1.1'
AGENT = '20261011_add_pima_cedar_wallingford'
NEW = {
    'pima_acquisition': ROOT / 'sources' / 'pima' / 'acquisition_agreement_CT2500000038.txt',
    'cedar_qts_full': ROOT / 'sources' / 'pdftext' / 'cedar_qts_full.txt',
    'wallingford': ROOT / 'sources' / 'pdftext' / 'wallingford.txt',
}
REASON = {
    'pima_acquisition': 'Pima County Project Blue land-sale Acquisition Agreement CT2500000038 added as project pima_acquisition (binding jobs/wage/damages/buy-back terms); coded under codebook v1.3',
    'cedar_qts_full': 'QTS Cedar Rapids Amended & Restated Development Agreement (full text, OCR) added as project cedar_qts_full; coded under codebook v1.3',
    'wallingford': 'Wallingford CT Host Municipality Fee Agreement (Gotspace, 2021, unsigned copy) added as project wallingford; coded under codebook v1.3',
}

BEFORE = work / 'snapshots' / 'clauses_v1.1_before_20261011_add.csv'
if not BEFORE.exists():
    BEFORE.write_bytes((BASE / 'clauses_v1.1.csv').read_bytes())

# 1. derived fields, as in add_elpaso_20260924.py
omap_path = BASE / 'obligor_map.csv'
omap = {r['obligor']: r for r in csv.DictReader(omap_path.open(encoding='utf-8-sig'))}
new_labels = []
for pid in NEW:
    rows = [json.loads(l) for l in (BASE / 'extract' / f'{pid}.jsonl').read_text(encoding='utf-8').splitlines() if l.strip()]
    ledger = json.loads((BASE / 'extract' / f'{pid}.ledger.json').read_text(encoding='utf-8'))
    by_loc = {}
    for r in rows:
        by_loc.setdefault(r['locator'], r['stmt_id'])
    for r in rows:
        m = omap.get(r.get('obligor'))
        if m is None:
            canon = r.get('obligor_type') if r.get('obligor_type') in ('developer', 'city', 'tenant', 'third_party', 'both', 'none') else 'both'
            m = {'obligor': r.get('obligor'), 'obligor_canon': canon, 'obligor_label': r.get('obligor')}
            omap[r.get('obligor')] = m; new_labels.append((pid, m))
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
    (dest / f'{pid}.jsonl').write_bytes(('\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n').encode('utf-8'))
    (dest / f'{pid}.ledger.json').write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding='utf-8')
    print(pid, 'rows', len(rows), 'xref resolved', sum(1 for r in rows if r['cross_reference_stmt_id']))
if new_labels:
    raw = omap_path.read_bytes()
    nl = '\r\n' if b'\r\n' in raw else '\n'
    known = {r['obligor'] for r in csv.DictReader(io.StringIO(raw.decode('utf-8-sig')))}
    add = [m for _, m in new_labels if m['obligor'] not in known]
    if add:
        buf = io.StringIO()
        csv.DictWriter(buf, fieldnames=['obligor', 'obligor_canon', 'obligor_label'], lineterminator=nl).writerows(add)
        sep = b'' if raw.endswith(b'\n') else nl.encode()
        omap_path.write_bytes(raw + sep + buf.getvalue().encode('utf-8'))

# 2. validate and map the new documents
reports = []
for pid, src in NEW.items():
    with contextlib.redirect_stdout(io.StringIO()):
        reports.append(validate.main(pid, src, dest / f'{pid}.jsonl', dest / f'{pid}.ledger.json'))
bad = [(r['project_id'], r['rows_with_issues'], r['span_not_found'], r['bad_json_lines']) for r in reports
       if r['rows_with_issues'] or r['span_not_found'] or r['bad_json_lines']]
print('Validation: documents', len(reports), 'rows', sum(r['rows'] for r in reports), 'documents with issues', bad)
assert not bad, 'validation failure'
map_pass.main([str(dest / f'{pid}.jsonl.validated.jsonl') for pid in NEW])

# 3. merge, money table, decision variables
subprocess.run([sys.executable, str(BASE / 'merge.py'), '--extract-dir', str(dest), '--output', str(BASE / 'clauses_v1.1.csv'), '--codebook-version', 'v1.3'],
               check=True, stdout=subprocess.DEVNULL)
print('money rows', build_money_table(dest, BASE / 'money_terms.csv'))
subprocess.run([sys.executable, str(BASE / 'build_decision_variables.py')], check=True, stdout=subprocess.DEVNULL)

# 4. changelog
old = pd.read_csv(BEFORE, dtype=str, keep_default_na=False, encoding='utf-8-sig').set_index('stmt_id')
new = pd.read_csv(BASE / 'clauses_v1.1.csv', dtype=str, keep_default_na=False, encoding='utf-8-sig').set_index('stmt_id')
kept = new.loc[old.index]
changed = [(sid, f) for f in old.columns for sid in old.index[old[f] != kept[f]]]
assert not changed, f'existing rows changed: {changed[:10]}'
log = []
for pid in NEW:
    n = int(new.project_id.eq(pid).sum())
    log.append([f'{pid}-*', 'ROWS_ADDED', json.dumps(None), json.dumps(n), REASON[pid], AGENT])
# obligor labels first used by the new documents (recomputed each run, so a rerun logs the same lines)
seen = set(old.obligor)
for pid in NEW:
    for o in sorted(set(new.loc[new.project_id.eq(pid), 'obligor']) - seen):
        seen.add(o)
        log.append(['obligor_map', 'obligor_label_added', json.dumps(None), json.dumps(o),
                    f"new label from {pid}, canon {omap[o]['obligor_canon']} from obligor_type", AGENT])
cl = BASE / 'changelog_v1.1.csv'
prior = list(csv.reader(io.StringIO(cl.read_bytes().decode('utf-8-sig'))))
prior = [r for r in prior if r and r[-1] != AGENT]
buf = io.StringIO()
csv.writer(buf, lineterminator='\n').writerows(prior + log)
cl.write_bytes(b'\xef\xbb\xbf' + buf.getvalue().encode('utf-8'))
print('rows before', len(old), 'after', len(new), 'changelog lines', len(log))
