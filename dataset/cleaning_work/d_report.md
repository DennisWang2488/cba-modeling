# Task D audit: seams, locators, exact quotes, and cross-references

Scope: 2,197 base JSONL statements across 19 documents. This proposal leaves `extract/` unchanged. Apply `d_patches.json` to the working copy of the extracts and append its records to the shared changelog. No statement text or rows are changed or deleted.

## Seam links

All 565 non-null `parent_stmt_id` values and all 27 non-null `alternative_of` values resolve to an existing statement in the same document. This includes the seven documents coded in halves: desoto, frederick, lancaster, cedar_google, hermantown, beaverdam, and dekalb_vector. Dangling links found: 0; repaired: 0.

## Locators and pages

There are 488 `(project_id, locator)` groups containing multiple atomic rows. Reuse is normal where a clause contains several obligations. Ninety-eight of those groups span multiple PDF pages, usually because a section continues across a page break. I found one unambiguous page error among the targeted collision examples: `dekalb_vector-011` has locator `5.1` and page `9`, but section 5.1 starts after the `=====PAGE 10=====` marker and the `ARTICLE V` heading in `sources/pdftext/dekalb_vector.txt`, then continues to page 11. Patch its page to 10. The other DeKalb rows with locator 5.1 are on page 11 and belong to the same section. Rows under DeKalb sections 4.5 and 5.5(a) have distinct locators and are not conflated. No section number needs changing on this evidence.

The Middlesex source at `sources/pdftext/middlesex_cba.txt`, pages 1 and 3, calls the legal subdivisions `Lots 1A, 1B, 1C, 2 and 3` in background paragraph B, but the six payment triggers in paragraph 2(a)-(f) expressly say `Campus 1`, `Campus 2`, `Campus 3` and `Building 1, Campus 1/2/3`. The dataset locators for these triggers match the lowercase paragraph labels. No locator or source-wording correction is justified. The distinction between lots and campuses may need substantive review outside this locator task.

## Exact quote duplicates

Seven two-row groups have identical `statement_text`. All seven represent distinct coded duties or amounts. No deletion is justified. The second row of each pair receives an appended `shares quote with <stmt_id>` uncertainty flag; existing flag text is preserved.

| Shared quote rows | Reason for retaining both |
| --- | --- |
| cedar_google-060 / cedar_google-072 | The same material-compliance language conditions different benefits: an exemption under 6.2(c) and a rebate under 6.4(d)(ii). These are parallel conditions, not an accidental duplicate. |
| liberty-001 / liberty-002 | The one sentence covers the developer's annual payment and its duty to cause each tenant to pay. |
| liberty-006 / liberty-007 | The Year 1 table line contains separate developer and tenant amounts: $1m and $2m. |
| liberty-008 / liberty-009 | The Years 2–10 table line contains separate developer and tenant annual amounts: $500k and $1m. |
| liberty-010 / liberty-011 | The Years 11–25 table line contains separate developer and tenant annual amounts: $250k and $500k. |
| stlouis-102 / stlouis-103 | The sentence requires certified e-waste disposal and annual proof of disposal. The proof row is already linked to the disposal row by `parent_stmt_id`. |
| stlouis-125 / stlouis-126 | The sentence requires a PUE standard and annual reporting. The reporting row is already linked to the standard row by `parent_stmt_id`. |

The Liberty amount rows have separate parent links to the developer and tenant payment schedules, so changing them to point to one another would distort that structure. The Cedar Google pair likewise appears in distinct benefit clauses; forcing a parent-child link would misrepresent the clauses.

## Cross-reference resolution

Of 552 rows with `cross_reference`, 339 (61.4%) have a proposed `cross_reference_stmt_id`, always pointing to the first row of an explicitly named locator in the same document. For multiple named targets, the first target with an exact coded locator is used. Full proposed links, their source strings, and target locators are in `d_resolved.tsv`. Parent sections are not inferred from a child locator: e.g. `Section 6.2` does not resolve to `6.2(a)`. Parenthesized letter case is preserved, so Middlesex `Paragraph 2(A)` (purpose) cannot be substituted for `Paragraph 2(a)` (payment trigger).

| Project | Cross-references | Resolved |
| --- | ---: | ---: |
| beaverdam | 26 | 12 |
| cedar_google | 70 | 30 |
| cedar_qts | 1 | 0 |
| deforest | 20 | 8 |
| dekalb_vector | 25 | 6 |
| desoto | 75 | 58 |
| festus | 10 | 0 |
| frederick | 46 | 26 |
| frye | 3 | 3 |
| hermantown | 37 | 15 |
| lancaster | 67 | 47 |
| liberty | 13 | 13 |
| loudoun_crossmill | 18 | 7 |
| middlesex | 23 | 22 |
| pima_blue | 25 | 23 |
| piqua | 55 | 45 |
| stlouis | 11 | 10 |
| stlouis_ord | 23 | 13 |
| warrenton | 4 | 1 |
| **Total** | **552** | **339** |

The remaining 213 references are deliberately unresolved because they name an external agreement/statute/plan, an exhibit not represented by a coded locator, or a parent section that has no exact locator among the rows. Examples: `beaverdam-115` points to a separate Water and Sewer Agreement; `cedar_google-001` names Article VI but no row has that exact locator; `dekalb_vector-007` names 4.4(a)-(c) but only a parent 4.4 locator is coded; `middlesex-002` names background paragraphs A-H but only Recital A is coded; `piqua-053` names a separate Water and Wastewater Agreement. These are not dangling ID links. They require either new source coding or a broader normalization policy to resolve further.

## Proposal verification

`d_patches.json` contains 347 field changes: 339 `cross_reference_stmt_id`, seven `uncertainty_flag`, and one `page`. Each record includes `stmt_id`, `field`, `old`, `new`, `reason`, and `agent: D`. The same-document target check and original-value check should be run by the integrator when applying it to `extract_v1.1/`.
