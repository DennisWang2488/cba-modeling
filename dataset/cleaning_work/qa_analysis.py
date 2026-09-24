"""Independent reconciliation of the delivered descriptive tables."""
import json
from pathlib import Path
import pandas as pd
base=Path(__file__).resolve().parents[1]; tables=base/'analysis_tables'
read=lambda n:pd.read_csv(tables/n,keep_default_na=False)
d=pd.read_csv(base/'clauses_v1.1.csv',keep_default_na=False)
checks={}
f1=read('f1_composition.csv')
checks['f1_rows_reconcile']=int(f1.rows.sum())==len(d)
checks['f1_row_shares_sum_one']=all(abs(x-1)<1e-10 for x in f1.groupby('top_level').share_within_top_level.sum())
checks['f1_frederick_instrument']=read('f1_instrument_mapping.csv').set_index('project_id').loc['frederick','instrument_type']=='development agreement'
v=read('f2_verified_rows.csv')
checks['f2_verified_ids']=set(v.stmt_id)==set(d.loc[d.verification!='none_stated','stmt_id'])
for name in ['f2_verification_by_document.csv','f2_verification_by_top_level.csv']:
 t=read(name);checks[name]=t.rows.sum()==len(d) and t.none_stated.sum()==(d.verification=='none_stated').sum()
f3=read('f3_enforcement_rungs_wide.csv')
checks['f3_one_row_per_document']=len(f3)==19 and f3.project_id.is_unique
con=read('f3_consequence_rows.csv').set_index('stmt_id')
checks['f3_pima_excludes_specific']='specific performance' not in con.loc['pima_blue-033','rungs']
checks['f3_stlouis_penalties']=all('liquidated' in con.loc[x,'rungs'] for x in ['stlouis-004','stlouis-006'])
checks['f3_own_fees_not_shifting']='fee shifting' not in con.loc['cedar_google-066','rungs']
m=pd.read_csv(base/'money_terms.csv',keep_default_na=False)
checks['f4_all_money_rows']=set(read('f4_money_terms_with_triggers.csv').stmt_id)==set(m.stmt_id)
checks['f4_primary_payment_count']=read('f4_payment_trigger_by_denominator.csv').terms.sum()==(m.top_level=='payment').sum()
f5=read('f5_in_lieu_paths.csv')
checks['f5_all_inlieu_rows']=set(f5.stmt_id)==set(d.loc[d.payment_subclass=='in_lieu','stmt_id'])
for name in ['f6_top_level_by_control_locus.csv','f6_top_level_by_obligor_canon.csv']:
 checks[name]=read(name).rows.sum()==len(d)
checks['f7_all_standard_rows']=set(read('f7_standards_inventory.csv').stmt_id)==set(d.loc[d.top_level=='standard','stmt_id'])
checks['f8_all_r7_rows']=read('f8_subtype_by_trigger.csv').rows.sum()==(d.role_L1=='R7_contingent_adaptation').sum()
f9=read('f9_clusters.csv'); assignments=read('f9_assignments.csv')
checks['f9_20_clusters']=len(f9)==20 and f9.n.sum()==len(d)
checks['f9_assignments']=assignments.stmt_id.is_unique and set(assignments.stmt_id)==set(d.stmt_id)
checks['f9_3_central_per_cluster']=len(read('f9_central_statements.csv'))==60
checks={k:bool(v) for k,v in checks.items()}
result={'checks':checks,'passed':all(checks.values()),'rows':len(d),'csv_tables':len(list(tables.glob('*.csv')))}
(base/'cleaning_work'/'qa_analysis.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2));assert result['passed']
