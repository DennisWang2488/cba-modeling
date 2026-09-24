import json,csv
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parents[1]; w=base/'cleaning_work'
s=json.loads((w/'cleaning_summary.json').read_text()); qa=json.loads((w/'validation_summary.json').read_text(encoding='utf-8'))
with (base/'clauses_v1.1.csv').open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
stated=[r for r in rows if r['q_status']=='stated']; numeric=sum(bool(r['q_value_num']) for r in stated)
usd=[r for r in stated if r['q_unit']=='USD']; usd_numeric=sum(bool(r['q_value_num']) for r in usd)
unresolved=json.loads((w/'ac_unresolved.json').read_text(encoding='utf-8'))
lines=['# Cleaning report v1.1','',
'This is a descriptive, single-coder dataset cleaning pass. It does not validate legal effectiveness, coding reliability, completeness, or population representativeness. No web search was used. Original extracts and original clauses_v1.csv are preserved; all row edits are in extract_v1.1, and every changed/added source field is recorded in changelog_v1.1.csv. Dataset release v1.1 uses codebook v1.2.','',
'## Changes','',f"- Rows: {s['rows']:,}; documents: {s['documents']}; deletions: 0; statement_text edits: 0.",
f"- A/C: 60 source-field corrections across 47 rows: 25 units, 20 denominators, 11 frequencies, two quantity statuses and two values. Numeric derivation added to every source row, including explicit nulls. Final stated-quantity parse rate: {numeric}/{len(stated)} ({numeric/len(stated):.2%}); stated USD parse rate: {usd_numeric}/{len(usd)} ({usd_numeric/len(usd):.2%}).",
'- Plain-number parsing accepts currency signs, valid comma grouping and a trailing percent; formulas/ranges stay null. A printed 75% is stored as 75, not 0.75. No formula amount is silently converted to zero.',
'- The primary money table contains 152 source terms and preserves raw primary/secondary quantities. Of 39 non-null secondary quantities, 15 are reviewed USD amounts and 24 are durations, percentages, areas or other noncurrency figures. money_secondary_amounts.csv exposes all 15 monetary components with meaning and classification. These include alternatives, staged balances, deposits, rates, financial thresholds and examples; they must not be summed indiscriminately. Lancaster Degree 1/2 alternative prices are linked through separate price-definition rows, preserving both LPE and LPW amounts.',
f"- B: {s['field_changes'].get('obligor_type',0)} obligor_type corrections; obligor_canon and obligor_label added to every row. See the Task B section for distinct-label disagreement and context overrides.",
'- D: 565 parent links and 27 alternative links resolve within the same document. Seven exact-quote pairs retained and flagged, because they encode distinct duties/amounts. No forced parent-child relationship was added when it would distort the existing obligation structure. One DeKalb page corrected (dekalb_vector-011: 9 to 10).',
'- Cross-references: 339/552 rows resolved (61.41%); 213 retained unresolved. The first exact matching coded locator is used, preserving subsection letter case. This single target is a navigation aid, not an exhaustive representation of all referenced obligations.',
'- Pipeline: parameterized merge/workbook inputs; added canonical obligors, numeric value, resolved reference, both deadline fields, and explicit v1.2 version. Deterministic top-level/control/model-role rules otherwise preserved. Existing time.deadline_start/complete are now retained in CSV rather than lost behind legacy t_deadline.',
'', '## QA evidence','',
'| Document | Rows | span_not_found | rows_with_issues | Locators missing from ledger |',
'|---|---:|---:|---:|---:|']
for r in qa: lines.append(f"| {r['project_id']} | {r['rows']} | {r['span_not_found']} | {r['rows_with_issues']} | {len(r['ledger']['row_locators_not_in_ledger'])} |")
lines+=['',f"All 19 documents passed the existing normalized source-span check and v1.2 structural checks. Original extract hashes are checked before rebuilding. IDs and quotes are preserved. The validator's approximate recall screen still identifies {sum(r['uncovered_obligation_sentences'] for r in qa)} potentially uncovered obligation-like sentences; this is a noisy screen, not 771 confirmed omissions. Zero row errors does not mean complete extraction or correct semantic coding. The span matcher removes punctuation and case, so it is not a literal-byte quotation test.",
'','## Unresolved items and human decisions needed','',
'| Statement | Decision needed |','|---|---|']
for x in unresolved: lines.append(f"| {x['stmt_id']} | {x['issue']} |")
lines+=['',
'1. Decide whether a future codebook should add USD denominators per ccf, per 1,000 gallons, per equivalent rate unit, per missing job and per $100,000 revenue shortfall. They remain other; forcing them into total or per_event would lose meaning.',
'2. Verify festus-116 against surrounding source context if its monthly cadence is needed. Task A was restricted to the quoted fragment, which does not establish that cadence.',
'3. Review generic assignee frye-027 and context-specific obligor overrides. The canonical city category represents the municipal contracting side (including a county when that county is the local-government party), not necessarily an incorporated city.',
'4. Decide whether to code more sources/sections or allow broader cross-reference normalization for the 213 unresolved references. The list is cleaning_work/d_unresolved.tsv.',
'5. Inspect the recall-screen candidates and OCR ambiguities separately. For example, Middlesex source acreage appears as 69 4-acre while the earlier extraction codes 694; this pass does not alter that existing interpretation.',
'6. Review provisional map_pass control_locus and alternative_path rules before modeling. A negotiated developer obligation tagged city is not proof of unilateral city authority; alternative_path is mapped to payment/in_lieu even when the source describes a nonmonetary substitute.',
'7. Retain heterogeneous USD terms separately: transfers, caps, guarantees, damages, tax bases and thresholds are not a common payment total. Formulas and jointly triggered terms require interpretation before calibration.',
'8. Treat instrument-type grouping and enforcement ladder as descriptive coding aids. A resolution is grouped with ordinance for the requested four-way table; mixed source bundles are disclosed. Remedies are not a scientifically established one-dimensional strength scale.',
'','## Task B review','',(w/'b_report.md').read_text(encoding='utf-8').replace('# Task B: obligor normalization','').strip(),
'','## Task D evidence','', 'See cleaning_work/d_report.md for all seven duplicate verdicts, locator evidence and project-level cross-reference counts.',
'','## Independent final checks','',
'cleaning_work/qa_ac_final.json reconciles original, cleaned, CSV and embedding IDs/quotes/numbers; cleaning_work/qa_b_final.md verifies the complete edit log, workbook values, all 152 primary USD terms and same-document links. Original source quotes remain identical. Workbook contains no formulas and its revised README and affected table ranges were rendered and visually inspected. cleaning_work/qa_analysis.json independently reconciles descriptive table denominators and selected remedy classifications. Fourteen reciprocal/self cross-reference navigation cycles are retained; parent/alternative inheritance is acyclic.',
'','## Reproduction','',
'Run cleaning_work/run_cleaning.py using the existing proposal JSON files; then run build_workbook.py with --clauses clauses_v1.1.csv --codebook codebook_v1.2.json --cleaning-summary cleaning_work/cleaning_summary.json and the chosen output path. Finally run cleaning_work/f_analysis.py and cleaning_work/f9_cluster.py in their recorded Python environments. Proposal generation scripts are audit helpers, not needed to reproduce the accepted cleaned dataset.','']
(base/'CLEANING_REPORT_v1.1.md').write_text('\n'.join(lines),encoding='utf-8')
