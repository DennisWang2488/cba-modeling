from pathlib import Path
import pandas as pd
import json,csv
x=pd.read_csv('clauses_v1.csv',dtype=str).fillna('')
out=Path('cleaning_work')
# Canonicalize the document-specific label while preserving the exact source label separately in `obligor`.
def classify(s):
 t=s.casefold().strip()
 if t in ('','none','property','screening areas') or 'agreement (constitutive)' in t: return 'none'
 if t in {'both','parties','the parties','party','each party','either party','defaulting party','non-defaulting party','non-defaulting party','non-breaching party','objecting party','losing party','prevailing party'}: return 'both'
 if 'tenant' in t and not any(v in t for v in ['developer','company','owner','city','village','county']): return 'tenant'
 # Explicitly mixed city and private-project party labels.
 if any(v in t for v in ['city and company','city and developer','developer and city','city of beaver dam and developer','village and developer','village or developer','city officials and company officers','owner and city','city/lcra and petitioner','beale and county','beale and tep','developer, city','developer and water department','developer and each tenant','developer and its contractors','developer and large tenants','applicant (','committee (city','city / lancaster county community foundation','city and/or the institute','city and the institute']): return 'both'
 if any(v in t for v in ['city','village','township','city clerk','city commission','city council','city engineer','city manager','city official','city staff','planning commission','board','mayor','water division']):
  if any(v in t for v in ['developer','company','owner','petitioner','beale','cdp','lpe','harrisburg owner','greenfield owner']): return 'both'
  return 'city'
 if any(v in t for v in ['county','foundation','tep','water authority','water department','fire department','soil and water','collector','lienholder','mortgagee','contractor','assignee','third party','emergency service provider']): return 'third_party'
 if any(v in t for v in ['developer','company','owner','petitioner','beale','cdp','assignor','flint commerce','lot owner','property owner']): return 'developer'
 return 'none'
# Explicit mapping choices where string heuristics would collapse a distinct party role.
canonical={s:classify(s) for s in x.obligor.unique()}
# Additional established local choices.
canonical['Applicant (applicant, owners, successors, and parties developing/occupying/using the Property)']='developer' # broad property-side group, with no City named or bound.
for s in ['City and Water Department']: canonical[s]='city' # city department, not independent counterparty
for s in ['City and Jefferson County Water Authority']: canonical[s]='city'
for s in ['City and/or the Institute','City and the Institute']: canonical[s]='both'
for s in ['City / Lancaster County Community Foundation']: canonical[s]='both'
for s in ['Developer and Company','Developer and Permitted Transferee','Developer and any Permitted Transferee','Developer and successors','Developer/Company','Developer/prime contractor','Developer, its contractors and subcontractors']: canonical[s]='developer'
for s in ['Developer and each Tenant','Developer and large tenants','Developer and its contractors','Developer and Water Department','Developer, City, and Water Department']: canonical[s]='both'
for s in ['Property Owner','Property owners','Owner','Owner(s)','Owners','Owner (JJK 343, LLC)','lot owner']: canonical[s]='developer'
for s in ['qualifying private property owners']: canonical[s]='third_party'
for s in ['City','the City']: canonical[s]='city'
for s in ['County']: canonical[s]='city' # local county government is the jurisdictional public counterparty in these agreements.
for s in ['City of Beaver Dam','City of DeKalb','City of DeKalb corporate authorities','City of Beaver Dam and Developer']: canonical[s]= 'both' if 'Developer' in s else 'city'
for s in ['City Manager and City Clerk',"City's PzC Chairperson, Mayor, Clerk, and Engineer", "City's corporate authorities",'City officials and Company officers']: canonical[s]='both' if 'Company' in s else 'city'
for s in ['Assignee','assignee']: canonical[s]='third_party'
for s in ['Escrow Agent','Carroll Manor Fire Department','certain emergency service providers','contractor/respondent','lienholders','Mortgagee','MRO transferee or assignee','South St. Louis Soil and Water Conservation District','TEP','the Warren County Collector','third parties','third-party non-residential user']: canonical[s]='third_party'
canonical['Planning Commission']='third_party' # separate statutory review body, not the local government signatory.
# Rate before row-context review: distinct-label map vs present type.
pre_diff=sum(canonical[r.obligor]!=r.obligor_type for _,r in x.iterrows())
pre_rate=pre_diff/len(x)
# Per-row corrections where clause language clarifies an extracted broad label or only describes a party.
row_overrides={}
for sid in ['beaverdam-045','beaverdam-051','beaverdam-061','desoto-240','desoto-291','desoto-294']:
 row_overrides[sid]=('none','Clause is definitional, anticipatory, or recital text and imposes no obligation despite the extracted City label.')
row_overrides['frederick-027']=('both','The Owner must pay while the County must issue tap approvals; the statement binds both the project owner and public jurisdiction.')
row_overrides['frederick-029']=('both','The Owner must pay while the County must issue tap approvals; the statement binds both the project owner and public jurisdiction.')
row_overrides['festus-051']=('city','The clause names the City and a separate water authority, but does not bind the developer; retain city-side classification and preserve the utility authority in the label.')
row_overrides['stlouis-119']=('city','St. Louis City Water Division is a municipal department, not an independent utility actor in this statement.')
row_overrides['desoto-233']=('none','The statement defines residential-user water needs; it does not impose a Developer obligation.')
row_overrides['desoto-116']=('developer','The statement_text assigns the specific-performance right to Developer; the extracted obligor label City conflicts with that text.')
row_overrides['lancaster-034']=('both','The fund floor is expressly conditional on all three buildings meeting the standards; responsibility is joint/conditional and the existing both classification is retained.')
row_overrides['frye-027']=('both','The assignee assumes whichever assigning Party obligations apply; the statement does not identify a single party side.')
row_overrides['desoto-277']=('developer','The assignment clause expressly transfers the project Developer-side rights and obligations to Assignee.')
row_overrides['festus-138']=('developer','The assignee expressly assumes Developer obligations, so it is developer-side in this row.')
row_overrides['lancaster-093']=('developer','The statement_text names LPE Unit 1 Owner and Greenfield Owner as the parties; these are project-owner/developer-side actors, despite the extracted obligor label.')
for sid in ['hermantown-136','hermantown-144']:
 row_overrides[sid]=('none','The statement disclaims third-party or personal liability and creates no obligation for the named non-party/personnel.')
row_overrides['piqua-103']=('third_party','The Escrow Agent must return remaining escrow funds, so the text does impose an obligation on the agent.')
row_overrides['piqua-179']=('third_party','The Escrow Agent is the party acting under the disbursement mechanism; the source text supports its third-party role.')
row_overrides['desoto-219']=('developer','The named LLC itself undertakes project utility-extension work at its own cost, indicating developer-side responsibility.')
row_overrides['cedar_google-233']=('developer','The property owner consents to the project URA in the project agreement context, indicating the project-owner side.')
row_overrides['cedar_google-240']=('developer','The property owner consents to the project URA in the project agreement context, indicating the project-owner side.')
# Preserve row-specific existing joint assignments for City labels whose statement includes both City and developer-side duties.
for sid in ['desoto-011','desoto-018','desoto-021','desoto-027','desoto-029','desoto-145']:
 row_overrides[sid]=('both','Statement_text assigns linked duties or cooperation to both municipal and developer-side parties.')
for sid in ['liberty-015','liberty-016','liberty-019','liberty-022','liberty-023','liberty-025']:
 row_overrides[sid]=('both','Statement_text names both City and the Institute as actors; retain both-party classification.')
# Per-row final labels; same source string is retained unless it contradicts statement_text.
final=[]
for _,r in x.iterrows():
 c=canonical[r.obligor]; label=r.obligor
 reason='Mapped the stated party label to its role in the agreement.'
 if r.stmt_id in row_overrides:
  c,reason=row_overrides[r.stmt_id]
 if r.stmt_id=='desoto-116': label='Developer'
 final.append((r,c,label,reason))
# Save every distinct original string.
with (out/'obligor_map.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=['obligor','obligor_canon','obligor_label']);w.writeheader()
 for s in sorted(canonical,key=str.casefold):w.writerow({'obligor':s,'obligor_canon':canonical[s],'obligor_label':s})
patch=[]; changed=0
for r,c,label,reason in final:
 if r.obligor_type!=c:
  changed+=1; patch.append({'stmt_id':r.stmt_id,'field':'obligor_type','old':r.obligor_type,'new':c,'reason':reason,'agent':'B'})
 patch.append({'stmt_id':r.stmt_id,'field':'obligor_canon','old':'','new':c,'reason':reason,'agent':'B'})
 patch.append({'stmt_id':r.stmt_id,'field':'obligor_label','old':'','new':label,'reason':'Preserve document-specific role label; source obligor remains unchanged.','agent':'B'})
# Flag the assignment ambiguity in the source row metadata for downstream review.
patch.append({'stmt_id':'frye-027','field':'uncertainty_flag','old':None,'new':'assignee binds to whichever Party assigns; developer vs city-side role is context-dependent','reason':'Statement_text refers to the assigning Party generically, so preserve the unresolved party-side ambiguity.','agent':'B'})
(out/'b_patches.json').write_text(json.dumps(patch,ensure_ascii=False,indent=2),encoding='utf-8')
# Summary.
unresolved=[]
for r,c,l,why in final:
 if r.obligor=='assignee' and r.project_id=='frye': unresolved.append({'stmt_id':r.stmt_id,'reason':'Assigning Party may be either agreement party; mapped as both to preserve ambiguity.'})
(out/'b_report.md').write_text(f'''# Task B: obligor normalization

- Distinct original obligor strings mapped: {len(canonical)}.
- Rows: {len(x)}.
- Pre-fix disagreement rate: {pre_diff}/{len(x)} ({pre_rate:.1%}), using the distinct-label map against existing `obligor_type`.
- Proposed `obligor_type` corrections: {changed} rows.
- Unresolved: {len(unresolved)} row(s); `frye-027` refers generically to an assignee of whichever Party assigns, so the row-level canonical value is `both` and its ambiguity is retained.
- `obligor_label` preserves the source role wording; `desoto-116` is an exception because its source label says City while the statement text expressly assigns the right to Developer, so the derived label follows the statement.
- County maps to `city` in this corpus because the County labels refer to local governments acting as agreement counterparties (Frederick, Loudoun, and Pima); municipal city, village, and township bodies also map to `city`. Independent utilities, contractors, lienholders, and statutory commissions map to `third_party`, including the local Planning Commission as an independent statutory review body; St. Louis City Water Division is a municipal department. Mixed city/developer labels map to `both`.

`b_patches.json` contains derived columns for all rows and only the type changes needed by the reviewed row mapping. `obligor_map.csv` covers all distinct source labels.
''',encoding='utf-8')
print('distinct',len(canonical),'rows',len(x),'pre disagreements',pre_diff,pre_rate,'type changes',changed,'unresolved',len(unresolved))





