"""Rebuild of 23 Sept 2026: control_locus rule v2, in_lieu audit, three alternative_of link fixes.

Steps: fix links in extract_v1.1 (idempotent) -> validate all 20 documents -> map_pass -> merge -> money table
-> append every changed field (old vs new clauses_v1.1.csv) to changelog_v1.1.csv. No quote is touched.
Run from anywhere: python dataset/cleaning_work/rebuild_20260923.py
"""
import contextlib, csv, io, json, subprocess, sys
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE)); sys.path.insert(0, str(BASE / 'cleaning_work'))
import validate, map_pass
from ac_numeric import build_money_table

SOURCES = dict(pima_blue='pima', middlesex='middlesex_cba', frye='frye', deforest='deforest', desoto='desoto', frederick='frederick_cba_fas',
               lancaster='lancaster', warrenton='warrenton', liberty='liberty', cedar_qts='cedar_qts_resolution', cedar_google='cedar_google',
               hermantown='hermantown', stlouis='stlouis_combined', stlouis_ord='stlouis_final', loudoun_crossmill='loudoun_crossmill',
               festus='festus_combined', piqua='piqua', beaverdam='beaverdam', dekalb_vector='dekalb_vector', port_washington='port_washington')
work = BASE / 'cleaning_work'; dest = BASE / 'extract_v1.1'
BEFORE = work / 'snapshots' / 'clauses_v1.1_before_20260923.csv'
AGENT = '20260923_rebuild'

# 1. link corrections found in the in_lieu audit, each checked against the quote by the orchestrator
LINKS = {
    'deforest-029': ('deforest-026', 'deforest-028', 'alternative_of pointed to an energy-report row; the alternative concerns the electric-infrastructure payment in the same 5(F)'),
    'deforest-086': ('deforest-083', 'deforest-084', 'alternative_of pointed to an accounting row; the reclamation routes define the 5(V) decommissioning duty'),
    'desoto-024': ('desoto-013', 'desoto-023', 'alternative_of pointed to an IRB abatement row; the water-service election is an alternative to the 4.1 water service plan'),
}
log = []
for pid in {k.rsplit('-', 1)[0] for k in LINKS}:
    f = dest / f'{pid}.jsonl'
    rows = [json.loads(l) for l in f.read_text(encoding='utf-8').splitlines() if l.strip()]
    for r in rows:
        if r['stmt_id'] in LINKS:
            old, new, why = LINKS[r['stmt_id']]
            assert r.get('alternative_of') in (old, new), r['stmt_id']
            r['alternative_of'] = new
            log.append(dict(stmt_id=r['stmt_id'], field='alternative_of', old=json.dumps(old), new=json.dumps(new), reason=why, agent=AGENT))
    f.write_text('\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n', encoding='utf-8')

# 1b. Lancaster menu reconciliation (see lancaster_menu_reconciliation_2026-09-23.md): the per_building denominator on the
# two price-definition rows is one reading of 3.3.5; the text does not settle whether the LPE amount is per building or per campus.
FLAG = ('3.3.5 states the amount "with respect to LPE" and "with respect to LPW"; per_building is one reading. '
        'LPE has two DC Buildings, LPW one, so per building vs per campus changes LPE totals twofold. Unresolved; see lancaster_menu_reconciliation_2026-09-23.md.')
f = dest / 'lancaster.jsonl'
rows = [json.loads(l) for l in f.read_text(encoding='utf-8').splitlines() if l.strip()]
for r in rows:
    if r['stmt_id'] in ('lancaster-032', 'lancaster-033'):
        assert r.get('uncertainty_flag') in (None, '', FLAG)
        r['uncertainty_flag'] = FLAG
        log.append(dict(stmt_id=r['stmt_id'], field='uncertainty_flag', old=json.dumps(None), new=json.dumps(FLAG), reason='clean-energy menu reconciliation: LPE per-building vs per-campus reading unresolved', agent=AGENT))
f.write_text('\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n', encoding='utf-8')

# 2. validate
reports = []
for pid, src in SOURCES.items():
    with contextlib.redirect_stdout(io.StringIO()):
        reports.append(validate.main(pid, BASE.parent / 'sources' / 'pdftext' / f'{src}.txt', dest / f'{pid}.jsonl', dest / f'{pid}.ledger.json'))
print('Validation:', [(r['project_id'], r['rows_with_issues'], r['span_not_found']) for r in reports])
assert all(r['rows_with_issues'] == r['span_not_found'] == r['bad_json_lines'] == 0 for r in reports), 'validation failure'
(work / 'validation_summary.json').write_text(json.dumps(reports, indent=2, ensure_ascii=False), encoding='utf-8')

# 3. map, merge, money table
map_pass.main([str(dest / f'{pid}.jsonl.validated.jsonl') for pid in SOURCES])
subprocess.run([sys.executable, str(BASE / 'merge.py'), '--extract-dir', str(dest), '--output', str(BASE / 'clauses_v1.1.csv'), '--codebook-version', 'v1.2'], check=True)
print('money rows', build_money_table(dest, BASE / 'money_terms.csv'))

# 4. changelog: every changed derived field, with the rule or review that changed it
old = pd.read_csv(BEFORE, dtype=str, keep_default_na=False).set_index('stmt_id')
new = pd.read_csv(BASE / 'clauses_v1.1.csv', dtype=str, keep_default_na=False).set_index('stmt_id')
assert list(old.index) == list(new.index), 'row set changed'
assert (old.statement_text == new.statement_text).all(), 'a quote changed'
ov = pd.read_csv(BASE / 'label_overrides_v1.csv', dtype=str, keep_default_na=False).set_index('stmt_id')
for field in ('top_level', 'payment_subclass', 'control_locus', 'model_role'):
    for sid in new.index[old[field] != new[field]]:
        if field == 'control_locus':
            why = 'control_locus rule v2: who can change this number in the next contract (map_pass.py)'
        elif sid in ov.index:
            why = f"in_lieu audit {ov.loc[sid, 'verdict']}: {ov.loc[sid, 'reason']}"
        else:
            why = 'map_pass rule v2 consequence (alternative_path is payment only when money is involved; in_lieu only when it replaces a standard)'
        log.append(dict(stmt_id=sid, field=field, old=json.dumps(old.loc[sid, field] or None), new=json.dumps(new.loc[sid, field] or None), reason=why, agent=AGENT))
# idempotent: entries from an earlier run of this script are replaced, never duplicated
prior = pd.read_csv(BASE / 'changelog_v1.1.csv', dtype=str, keep_default_na=False, encoding='utf-8-sig')
prior = prior[prior.agent.ne(AGENT)]
pd.concat([prior, pd.DataFrame(log)], ignore_index=True).to_csv(BASE / 'changelog_v1.1.csv', index=False, encoding='utf-8-sig')
summary = pd.DataFrame(log).groupby('field').size().to_dict() if log else {}
(work / 'rebuild_20260923_summary.json').write_text(json.dumps({'changes_by_field': summary, 'rows': len(new)}, indent=2), encoding='utf-8')
print('changelog rows appended:', len(log), summary)
