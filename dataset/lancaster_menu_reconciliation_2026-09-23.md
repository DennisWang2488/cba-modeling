# Lancaster clean-energy menu: reconciliation, 23 September 2026

Source: Lancaster CBA draft §3.3.1 to §3.3.6 (`sources/pdftext/lancaster.txt`, lines 300 to 365). Earlier notes: `clean_energy_menu_question_2026-09-15.md`, `clean_energy_menu_screening_model_2026-09-15.md` and `clean_energy_menu_numerical_eval_2026-09-15.md`.

## What the text says

| Path | Condition (shown before operations start) | What the owner owes | Rows |
|---|---|---|---|
| 3.3.1 standard | all electricity from clean sources | nothing further | lancaster-024 |
| 3.3.2 | a contract of at least 10 years for 100% clean electricity | nothing; §3.3 is treated as met for the whole 20-year term | lancaster-025 |
| 3.3.3 | a contract of at least 10 years for at least 80% | Degree 1 payment: **LPE $2.5M, LPW $5M** | lancaster-026 (price in lancaster-032) |
| 3.3.4 | a contract of at least 10 years for at least 60% | Degree 2 payment: **LPE $5M, LPW $10M** | lancaster-028 (price in lancaster-033) |
| 3.3.6 | none of the above | full 100% compliance, enforced under Article 9 | lancaster-035 |
| 3.3.5 security | $10M letter of credit; reduced by $2.5M for each building that meets 3.3.2; never below $5M until all three buildings are on a path | | lancaster-030, -031, -034 |

## Reconciliation

1. **"100%, or 80% + $5M, or 60% + $10M" is right for LPW only.** For LPE the amounts are half: $2.5M and $5M. The 15 September notes, the dataset rows and `f5_priced_standard_alternatives.csv` all carry both campuses; they agree with the source. The status page example ("$5M if only 80% clean energy") dropped the LPE figure and is corrected.
2. **Per building or per campus for LPE is still open.** §3.3.5 gives the amount "with respect to LPE"; LPE has two buildings, LPW one. The dataset codes the price rows as `per_building`, which is one reading; both rows now carry an uncertainty flag. Two facts lean toward per building, neither settles it: the liability in 3.3.3 and 3.3.4 is stated "with respect to such DC Building"; and under the per-building reading, Degree 1 for all three buildings is 2 × $2.5M + $5M = $10M, exactly the letter of credit. Against it: the letter of credit falls by $2.5M for any compliant building, including LPW's.
3. **The numerical evaluation already treats this as reading A (per campus) vs reading B (per building)**, and the gap matters: under reading A the LPE implied shortfall price is half the LPW price for about the same energy. Nothing in that note needs to change; it should cite this file for the open point.
4. **Two features the short summary hides**, both in the 15 September notes and both kept: the 100% path needs only a 10-year contract to satisfy a 20-year term, and coverage can be met with renewable certificates from anywhere in the US.

## In-lieu audit (same day)

The rule had tagged 52 rows as `in_lieu` (money paid instead of meeting a standard). After reading each quote, 3 are: lancaster-026, lancaster-028 and frederick-066 (the owner pays the County's estimated right-of-way and infrastructure cost instead of building it). None of the 12 De Soto rows involves money replacing a standard. All 52 verdicts, with reasons, are in `label_overrides_v1.csv`; the changes are logged in `changelog_v1.1.csv` under agent `20260923_rebuild`.

Left for a human: frederick-041 ($10M cash in place of an in-kind recreation commitment, coded transfer); stlouis-011 and stlouis-131 (buying local renewable certificates instead of meeting the renewable goal, coded as a nonmonetary standard alternative); warrenton-008 (missing a jobs target triggers extra PILOT payments under bond documents we do not have).
