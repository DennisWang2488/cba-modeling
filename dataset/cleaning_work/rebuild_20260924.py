"""Rebuild of 24 Sept 2026: three human decisions, two misfire overrides, codebook v1.3.

Human decisions (reviewer, 2026-09-24):
  stlouis-011, stlouis-131  buying local RECs is a non-monetary alternative path, not a payment (REC rule, codebook v1.3)
  frederick-041             $10M cash replacing an in-kind commitment is in_lieu; alternative_of -> frederick-040
  warrenton-008             labels unchanged; uncertainty_flag added
Known misfires, fixed as rows in label_overrides_v1.csv (no keyword rule widened):
  cedar_google-021          control_locus developer -> negotiated (maintenance covenant)
  piqua-062                 dv_exclude DV13 (electric 'distribution', not community money)
Steps: extract edits (idempotent) -> validate all 20 documents -> map_pass -> merge (codebook v1.3) -> money table
-> decision variables -> changelog (agent 20260924_human). No quote is touched.
Run: python dataset/cleaning_work/rebuild_20260924.py
"""
import contextlib, io, json, subprocess, sys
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
BEFORE = work / 'snapshots' / 'clauses_v1.1_before_20260924.csv'
AGENT = '20260924_human'
HUMAN = 'human decision 2026-09-24'

# 1. extract-level edits
EDITS = {
    'frederick-041': ('alternative_of', None, 'frederick-040',
                      f'{HUMAN}: $10M cash replaces the in-kind construction commitment of frederick-040; link needed for the in_lieu rule'),
    'warrenton-008': ('uncertainty_flag', None, 'depends on bond document not in corpus',
                      f'{HUMAN}: labels left as is; the additional PILOTs are set in the Bond documents, which are not in the corpus'),
}
log = []
for pid in sorted({k.rsplit('-', 1)[0] for k in EDITS}):
    f = dest / f'{pid}.jsonl'
    rows = [json.loads(l) for l in f.read_text(encoding='utf-8').splitlines() if l.strip()]
    for r in rows:
        if r['stmt_id'] in EDITS:
            field, old, new, why = EDITS[r['stmt_id']]
            assert r.get(field) in (old, '', new), (r['stmt_id'], r.get(field))
            r[field] = new
            log.append(dict(stmt_id=r['stmt_id'], field=field, old=json.dumps(old), new=json.dumps(new), reason=why, agent=AGENT))
    f.write_text('\n'.join(json.dumps(r, ensure_ascii=False) for r in rows) + '\n', encoding='utf-8', newline='\n')

# 2. validate
reports = []
for pid, src in SOURCES.items():
    with contextlib.redirect_stdout(io.StringIO()):
        reports.append(validate.main(pid, BASE.parent / 'sources' / 'pdftext' / f'{src}.txt', dest / f'{pid}.jsonl', dest / f'{pid}.ledger.json'))
bad = [(r['project_id'], r['rows_with_issues'], r['span_not_found'], r['bad_json_lines']) for r in reports
       if r['rows_with_issues'] or r['span_not_found'] or r['bad_json_lines']]
print('Validation: documents', len(reports), 'rows', sum(r['rows'] for r in reports), 'documents with issues', bad)
assert not bad, 'validation failure'
(work / 'validation_summary.json').write_text(json.dumps(reports, indent=2, ensure_ascii=False), encoding='utf-8')

# 3. map, merge, money table, decision variables
map_pass.main([str(dest / f'{pid}.jsonl.validated.jsonl') for pid in SOURCES])
subprocess.run([sys.executable, str(BASE / 'merge.py'), '--extract-dir', str(dest), '--output', str(BASE / 'clauses_v1.1.csv'), '--codebook-version', 'v1.3'], check=True)
print('money rows', build_money_table(dest, BASE / 'money_terms.csv'))
subprocess.run([sys.executable, str(BASE / 'build_decision_variables.py')], check=True, stdout=subprocess.DEVNULL)

# 4. changelog: every changed derived field, with the review that changed it
old = pd.read_csv(BEFORE, dtype=str, keep_default_na=False).set_index('stmt_id')
new = pd.read_csv(BASE / 'clauses_v1.1.csv', dtype=str, keep_default_na=False).set_index('stmt_id')
new = new[new.project_id.isin(SOURCES)]  # documents added later (elpaso) are logged by their own script
assert list(old.index) == list(new.index), 'row set changed'
assert (old.statement_text == new.statement_text).all(), 'a quote changed'
ov = pd.read_csv(BASE / 'label_overrides_v1.csv', dtype=str, keep_default_na=False, encoding='utf-8-sig').set_index('stmt_id')
for field in ('top_level', 'payment_subclass', 'control_locus', 'model_role'):
    for sid in new.index[old[field] != new[field]]:
        why = f"{ov.loc[sid, 'reviewed_by']}: {ov.loc[sid, 'reason']}" if sid in ov.index else 'rule consequence of a linked row change'
        log.append(dict(stmt_id=sid, field=field, old=json.dumps(old.loc[sid, field] or None), new=json.dumps(new.loc[sid, field] or None), reason=why, agent=AGENT))
changed_version = (old.codebook_version != new.codebook_version).sum()
if changed_version:
    # one summary line instead of 2,450 identical rows
    log.append(dict(stmt_id='ALL', field='codebook_version', old=json.dumps(old.codebook_version.iloc[0]), new=json.dumps(new.codebook_version.iloc[0]),
                    reason=f'codebook v1.3 (control_locus definition, in_lieu rule, REC rule); applies to all {changed_version} rows', agent=AGENT))
for sid in ('stlouis-011', 'stlouis-131'):
    # decision confirms the existing labels; recorded so the review is traceable
    log.append(dict(stmt_id=sid, field='review', old=json.dumps('needs_human'), new=json.dumps('confirmed: standard, no payment_subclass'),
                    reason=f"{HUMAN}: {ov.loc[sid, 'reason']}", agent=AGENT))
for sid, row in ov[ov.dv_exclude.ne('')].iterrows():
    log.append(dict(stmt_id=sid, field='decision_variable_membership', old=json.dumps(row.dv_exclude), new=json.dumps(None),
                    reason=f"{row.reviewed_by}: {row.reason}", agent=AGENT))
prior = pd.read_csv(BASE / 'changelog_v1.1.csv', dtype=str, keep_default_na=False, encoding='utf-8-sig')
prior = prior[prior.agent.ne(AGENT)]
pd.concat([prior, pd.DataFrame(log)], ignore_index=True).to_csv(BASE / 'changelog_v1.1.csv', index=False, encoding='utf-8-sig', lineterminator='\n')
summary = pd.DataFrame(log).groupby('field').size().to_dict()
(work / 'rebuild_20260924_summary.json').write_text(json.dumps({'changes_by_field': summary, 'rows': len(new),
    'control_locus': new.control_locus.value_counts().to_dict(),
    'payment_subclass': new.payment_subclass.replace('', 'null').value_counts().to_dict()}, indent=2), encoding='utf-8')
print('changelog rows appended:', len(log), summary)
