# Cleaning report v1.1

This is a descriptive, single-coder dataset cleaning pass. It does not validate legal effectiveness, coding reliability, completeness, or population representativeness. No web search was used. Original extracts and original clauses_v1.csv are preserved; all row edits are in extract_v1.1, and every changed/added source field is recorded in changelog_v1.1.csv. Dataset release v1.1 uses codebook v1.2.

## Changes

- Rows: 2,197; documents: 19; deletions: 0; statement_text edits: 0.
- A/C: 60 source-field corrections across 47 rows: 25 units, 20 denominators, 11 frequencies, two quantity statuses and two values. Numeric derivation added to every source row, including explicit nulls. Final stated-quantity parse rate: 381/420 (90.71%); stated USD parse rate: 130/152 (85.53%).
- Plain-number parsing accepts currency signs, valid comma grouping and a trailing percent; formulas/ranges stay null. A printed 75% is stored as 75, not 0.75. No formula amount is silently converted to zero.
- The primary money table contains 152 source terms and preserves raw primary/secondary quantities. Of 39 non-null secondary quantities, 15 are reviewed USD amounts and 24 are durations, percentages, areas or other noncurrency figures. money_secondary_amounts.csv exposes all 15 monetary components with meaning and classification. These include alternatives, staged balances, deposits, rates, financial thresholds and examples; they must not be summed indiscriminately. Lancaster Degree 1/2 alternative prices are linked through separate price-definition rows, preserving both LPE and LPW amounts.
- B: 18 obligor_type corrections; obligor_canon and obligor_label added to every row. See the Task B section for distinct-label disagreement and context overrides.
- D: 565 parent links and 27 alternative links resolve within the same document. Seven exact-quote pairs retained and flagged, because they encode distinct duties/amounts. No forced parent-child relationship was added when it would distort the existing obligation structure. One DeKalb page corrected (dekalb_vector-011: 9 to 10).
- Cross-references: 339/552 rows resolved (61.41%); 213 retained unresolved. The first exact matching coded locator is used, preserving subsection letter case. This single target is a navigation aid, not an exhaustive representation of all referenced obligations.
- Pipeline: parameterized merge/workbook inputs; added canonical obligors, numeric value, resolved reference, both deadline fields, and explicit v1.2 version. Deterministic top-level/control/model-role rules otherwise preserved. Existing time.deadline_start/complete are now retained in CSV rather than lost behind legacy t_deadline.

## QA evidence

| Document | Rows | span_not_found | rows_with_issues | Locators missing from ledger |
|---|---:|---:|---:|---:|
| pima_blue | 40 | 0 | 0 | 0 |
| middlesex | 27 | 0 | 0 | 0 |
| frye | 43 | 0 | 0 | 0 |
| deforest | 122 | 0 | 0 | 0 |
| desoto | 254 | 0 | 0 | 0 |
| frederick | 186 | 0 | 0 | 0 |
| lancaster | 144 | 0 | 0 | 0 |
| warrenton | 24 | 0 | 0 | 0 |
| liberty | 32 | 0 | 0 | 0 |
| cedar_qts | 14 | 0 | 0 | 0 |
| cedar_google | 209 | 0 | 0 | 0 |
| hermantown | 201 | 0 | 0 | 0 |
| stlouis | 56 | 0 | 0 | 0 |
| stlouis_ord | 26 | 0 | 0 | 0 |
| loudoun_crossmill | 141 | 0 | 0 | 0 |
| festus | 140 | 0 | 0 | 0 |
| piqua | 208 | 0 | 0 | 0 |
| beaverdam | 183 | 0 | 0 | 0 |
| dekalb_vector | 147 | 0 | 0 | 0 |

All 19 documents passed the existing normalized source-span check and v1.2 structural checks. Original extract hashes are checked before rebuilding. IDs and quotes are preserved. The validator's approximate recall screen still identifies 771 potentially uncovered obligation-like sentences; this is a noisy screen, not 771 confirmed omissions. Zero row errors does not mean complete extraction or correct semantic coding. The span matcher removes punctuation and case, so it is not a literal-byte quotation test.

## Unresolved items and human decisions needed

| Statement | Decision needed |
|---|---|
| cedar_google-093 | USD denominator has a natural unit outside permitted enum or cannot be inferred |
| festus-116 | uncertainty_flag claims monthly cadence, but quoted fragment does not contain the cadence |
| hermantown-220 | USD denominator has a natural unit outside permitted enum or cannot be inferred |
| hermantown-221 | USD denominator has a natural unit outside permitted enum or cannot be inferred |
| hermantown-222 | USD denominator has a natural unit outside permitted enum or cannot be inferred |
| middlesex-016 | USD denominator has a natural unit outside permitted enum or cannot be inferred |
| stlouis-004 | USD denominator has a natural unit outside permitted enum or cannot be inferred |
| stlouis-006 | USD denominator has a natural unit outside permitted enum or cannot be inferred |

1. Decide whether a future codebook should add USD denominators per ccf, per 1,000 gallons, per equivalent rate unit, per missing job and per $100,000 revenue shortfall. They remain other; forcing them into total or per_event would lose meaning.
2. Verify festus-116 against surrounding source context if its monthly cadence is needed. Task A was restricted to the quoted fragment, which does not establish that cadence.
3. Review generic assignee frye-027 and context-specific obligor overrides. The canonical city category represents the municipal contracting side (including a county when that county is the local-government party), not necessarily an incorporated city.
4. Decide whether to code more sources/sections or allow broader cross-reference normalization for the 213 unresolved references. The list is cleaning_work/d_unresolved.tsv.
5. Inspect the recall-screen candidates and OCR ambiguities separately. For example, Middlesex source acreage appears as 69 4-acre while the earlier extraction codes 694; this pass does not alter that existing interpretation.
6. Review provisional map_pass control_locus and alternative_path rules before modeling. A negotiated developer obligation tagged city is not proof of unilateral city authority; alternative_path is mapped to payment/in_lieu even when the source describes a nonmonetary substitute.
7. Retain heterogeneous USD terms separately: transfers, caps, guarantees, damages, tax bases and thresholds are not a common payment total. Formulas and jointly triggered terms require interpretation before calibration.
8. Treat instrument-type grouping and enforcement ladder as descriptive coding aids. A resolution is grouped with ordinance for the requested four-way table; mixed source bundles are disclosed. Remedies are not a scientifically established one-dimensional strength scale.

## Task B review

- Distinct original obligor strings mapped: 112.
- Rows: 2197.
- Pre-fix disagreement rate: 31/2197 (1.4%), using the distinct-label map against existing `obligor_type`.
- Proposed `obligor_type` corrections: 18 rows.
- Unresolved: 1 row(s); `frye-027` refers generically to an assignee of whichever Party assigns, so the row-level canonical value is `both` and its ambiguity is retained.
- `obligor_label` preserves the source role wording; `desoto-116` is an exception because its source label says City while the statement text expressly assigns the right to Developer, so the derived label follows the statement.
- County maps to `city` in this corpus because the County labels refer to local governments acting as agreement counterparties (Frederick, Loudoun, and Pima); municipal city, village, and township bodies also map to `city`. Independent utilities, contractors, lienholders, and statutory commissions map to `third_party`, including the local Planning Commission as an independent statutory review body; St. Louis City Water Division is a municipal department. Mixed city/developer labels map to `both`.

`b_patches.json` contains derived columns for all rows and only the type changes needed by the reviewed row mapping. `obligor_map.csv` covers all distinct source labels.

## Task D evidence

See cleaning_work/d_report.md for all seven duplicate verdicts, locator evidence and project-level cross-reference counts.

## Independent final checks

cleaning_work/qa_ac_final.json reconciles original, cleaned, CSV and embedding IDs/quotes/numbers; cleaning_work/qa_b_final.md verifies the complete edit log, workbook values, all 152 primary USD terms and same-document links. Original source quotes remain identical. Workbook contains no formulas and its revised README and affected table ranges were rendered and visually inspected. cleaning_work/qa_analysis.json independently reconciles descriptive table denominators and selected remedy classifications. Fourteen reciprocal/self cross-reference navigation cycles are retained; parent/alternative inheritance is acyclic.

## Reproduction

Run cleaning_work/run_cleaning.py using the existing proposal JSON files; then run build_workbook.py with --clauses clauses_v1.1.csv --codebook codebook_v1.2.json --cleaning-summary cleaning_work/cleaning_summary.json and the chosen output path. Finally run cleaning_work/f_analysis.py and cleaning_work/f9_cluster.py in their recorded Python environments. Proposal generation scripts are audit helpers, not needed to reproduce the accepted cleaned dataset.

## Addendum, 23 September 2026

Rebuilt with `cleaning_work/rebuild_20260923.py` (validate -> map_pass -> merge -> money table), then `cleaning_work/f_analysis.py`, `build_decision_variables.py` and `build_workbook.py`. Rows: 2,450 from 20 documents (Port Washington included). All 20 documents pass validation with 0 issues and 0 span failures. No row deleted, no quote edited (the rebuild script asserts both). Pre-change copies of `clauses_v1.1.csv`, `map_pass.py`, `changelog_v1.1.csv`, `money_terms.csv` and `analysis_v1.1.md` are in `cleaning_work/*_before_20260923.*`. All 2,546 field changes are in `changelog_v1.1.csv` under agent `20260923_rebuild`.

- **control_locus rule v2.** The question is now "who can change this number in the next contract?" Values: `negotiated` (2,086), `city` (103), `developer` (84), `fixed_external` (177); the old values `city` / `joint` / `fixed_legal` are retired. A developer `shall` term is negotiated, not city. Discretion wording ("sole discretion", "option", "elects", "X shall determine", "determined by X") assigns the choice to the named party; a stated amount binding one side stays negotiated even if the other side decides its use. Local codes and ordinances cited as legal basis count as city; statutes, regulators and utilities as fixed_external. 2,414 rows changed value, mostly `joint`/`city` -> `negotiated`.
- **in_lieu audit.** All 52 rows were read against quote and source context. 3 remain `in_lieu` (lancaster-026, lancaster-028, frederick-066); 7 become transfers, 15 standard, 20 governance_scope, 4 consequence, 3 verification. Reviewed labels are applied last by `map_pass.py` from `label_overrides_v1.csv`. The generic rule also changed: an alternative path is a payment only when money is involved, and `in_lieu` only when it replaces a standard.
- **Link fixes.** `alternative_of` corrected for deforest-029 (-> deforest-028), deforest-086 (-> deforest-084) and desoto-024 (-> desoto-023).
- **Lancaster menu.** lancaster-032 and lancaster-033 carry a new uncertainty flag: whether the LPE price is per building or per campus is unresolved. See `lancaster_menu_reconciliation_2026-09-23.md`.
- **F6 correction.** analysis_v1.1.md F6 previously said no developer allocation discretion exists. Wrong: the screen covered payment rows only. pima_blue-019, -021 and -028 give Beale the allocation choice.
- **money_terms.csv** now has 164 stated USD terms (was 152); the increase is Port Washington, which the previous money table did not include.
- **F9** (embedding clusters) still covers the 2,197 rows coded before Port Washington; its 253 rows are not clustered.

Needs a human: frederick-041 (coded transfer, arguably in lieu), stlouis-011 and stlouis-131 (renewable certificates coded as a standard alternative), warrenton-008 (jobs shortfall triggers extra PILOTs under bond documents not in the corpus), and the Lancaster LPE per-building reading.

## Addendum, 24 September 2026 (registry)

Applied by `cleaning_work/registry_fix_20260924.py` (idempotent; prints every change). No clause row changed.

- New registry row `stlouis_ord`: the 26 statements with this project_id come from a 2017 St. Louis TIF ordinance and redevelopment agreement (Board Bill 286 CS), source file `sources/pdftext/stlouis_final.txt`. It is outside the 2024 to 2026 window and is kept in the corpus by decision of 24 September. `stlouis_final` (the 2026 TerraWatt plan, news only) is now `clause_coded = no`. The registry has 40 rows.
- New column `fas_indexed`: relation of each row to the 10 agreements compared in FAS, "Before Breaking Ground" (September 2026). We hold 8 of the 10; Marysville is missing; El Paso's agreement (registry row `elpaso_wurldwide_380`, executed December 2023) is public but outside the window and not fetched; for Cedar Rapids QTS only the approval resolution is coded. Which Marysville document FAS used is unclear.
- Descriptive text corrected in `analysis_v1.1.md` / `f_analysis.py`: Cedar Rapids (Google) added to the local governments that allocate community money.
