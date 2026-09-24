"""Reproducible clean copy, patch application, validation, mapping and merge.

HISTORICAL: this rebuilds the 22 Sept v1.1 state from dataset/extract/ and OVERWRITES extract_v1.1/, clauses_v1.1.csv and
changelog_v1.1.csv, discarding the 23-24 Sept changes. To reproduce the current data, run it and then
rebuild_20260923.py and rebuild_20260924.py in that order. Pass --yes to confirm.
"""
import sys as _sys
if __name__ == "__main__" and "--yes" not in _sys.argv:
    raise SystemExit("run_cleaning.py overwrites current data; see docstring and pass --yes")
import contextlib,csv,hashlib,io,json,shutil,sys,subprocess
from pathlib import Path
from collections import Counter
BASE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BASE)); sys.path.insert(0,str(BASE/'cleaning_work'))
import validate,map_pass
from ac_numeric import parse_q_value,build_money_table
SOURCES=dict(pima_blue='pima',middlesex='middlesex_cba',frye='frye',deforest='deforest',desoto='desoto',frederick='frederick_cba_fas',lancaster='lancaster',warrenton='warrenton',liberty='liberty',cedar_qts='cedar_qts_resolution',cedar_google='cedar_google',hermantown='hermantown',stlouis='stlouis_combined',stlouis_ord='stlouis_final',loudoun_crossmill='loudoun_crossmill',festus='festus_combined',piqua='piqua',beaverdam='beaverdam',dekalb_vector='dekalb_vector')
work=BASE/'cleaning_work'; dest=BASE/'extract_v1.1'
manifest=json.loads((work/'original_manifest.json').read_text())
assert all(hashlib.sha256((BASE/p).read_bytes()).hexdigest()==h for p,h in manifest.items()),'Original extract changed'
rows=[]; by_project={}
for pid in SOURCES:
 path=BASE/'extract'/f'{pid}.jsonl'
 rr=[json.loads(l) for l in path.read_text(encoding='utf-8').splitlines() if l.strip()]
 rows+=rr; by_project[pid]=rr
index={r['stmt_id']:r for r in rows}; originals={r['stmt_id']:r['statement_text'] for r in rows}; log=[]
def change(sid,field,new,reason,agent,old_check=None,check=False):
 obj=index[sid]; keys=field.split('.')
 for k in keys[:-1]: obj=obj.setdefault(k,{})
 old=obj.get(keys[-1])
 if check and old!=old_check and not(old is None and old_check==''):
  raise ValueError(f'Conflicting patch {sid} {field}: {old!r} != {old_check!r}')
 if field in ('statement_text','stmt_id','project_id'): raise ValueError(field)
 if keys[-1] not in obj or old!=new:
  obj[keys[-1]]=new
  log.append(dict(stmt_id=sid,field=field,old=json.dumps(old,ensure_ascii=False),new=json.dumps(new,ensure_ascii=False),reason=reason,agent=agent))
for filename in ['ac_patch_proposals.json','b_patches.json','d_patches.json']:
 for p in json.loads((work/filename).read_text(encoding='utf-8-sig')):
  change(p['stmt_id'],p['field'],p['new'],p['reason'],p['agent'],p['old'],True)
for p in json.loads((work/'ac_unresolved.json').read_text(encoding='utf-8')):
 sid=p['stmt_id']; old=index[sid].get('uncertainty_flag')
 note='Cleaning v1.1 unresolved: '+p['issue']
 change(sid,'uncertainty_flag',f'{old}; {note}' if old else note,note,'orchestrator')
for r in rows:
 change(r['stmt_id'],'q_value_num',parse_q_value(r['quantity'].get('value')),'Parse standalone numeric q_value; percentages retain printed magnitude','C-derived')
 change(r['stmt_id'],'codebook_version','v1.2','Validated against codebook v1.2','pipeline')
 assert r['statement_text']==originals[r['stmt_id']]
dest.mkdir(exist_ok=True)
for pid,rr in by_project.items():
 (dest/f'{pid}.jsonl').write_text('\n'.join(json.dumps(r,ensure_ascii=False) for r in rr)+'\n',encoding='utf-8')
 shutil.copy2(BASE/'extract'/f'{pid}.ledger.json',dest/f'{pid}.ledger.json')
with (BASE/'changelog_v1.1.csv').open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=['stmt_id','field','old','new','reason','agent']);writer.writeheader();writer.writerows(log)
reports=[]
for pid in SOURCES:
 with contextlib.redirect_stdout(io.StringIO()):
  rep=validate.main(pid,BASE.parent/'sources'/'pdftext'/f'{SOURCES[pid]}.txt',dest/f'{pid}.jsonl',dest/f'{pid}.ledger.json')
 reports.append(rep)
(work/'validation_summary.json').write_text(json.dumps(reports,indent=2,ensure_ascii=False),encoding='utf-8')
print('Validation:',[(r['project_id'],r['rows_with_issues'],r['span_not_found']) for r in reports])
assert all(r['rows_with_issues']==r['span_not_found']==r['bad_json_lines']==0 for r in reports),'Validation failure retained; inspect report'
map_pass.main([str(dest/f'{pid}.jsonl.validated.jsonl') for pid in SOURCES])
subprocess.run([sys.executable,str(BASE/'merge.py'),'--extract-dir',str(dest),'--output',str(BASE/'clauses_v1.1.csv'),'--codebook-version','v1.2'],check=True)
print('money rows',build_money_table(dest,BASE/'money_terms.csv'))
summary={'rows':len(rows),'documents':len(reports),'deleted_rows':0,'statement_text_edits':0,'field_changes':dict(Counter(x['field'] for x in log)),'changes_by_agent':dict(Counter(x['agent'] for x in log)),'changed_source_rows':len({x['stmt_id'] for x in log if x['agent'] in ['AC','B','D'] and x['field'] not in ['obligor_canon','obligor_label','cross_reference_stmt_id']})}
(work/'cleaning_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
print(json.dumps(summary,indent=2))
