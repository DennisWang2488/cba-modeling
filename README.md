# DDid — folder index

City-side model of US data-center community benefits agreements. All paths are relative to this folder.

**Main model document:** `model/timeline_and_players_v0.tex` (players, decisions, inspection and timeline; sent to the advisor for alignment). `model/stylized_v0.tex` is the simplest stylized model (up-front requirement and measure-then-correct; county minimises community harm subject to developer participation); `model/restart_v0_requirement_and_correction.tex` is the same setting with a welfare weight on the developer's cost.

| Folder | What is in it |
|---|---|
| `model/` | Current model documents (the three above). |
| `model/alpha_extension/` | Community-trust extension (α_j as the price of adaptive commitments), 2026-10-21 to 10-23: four GPT research notes v0.1–v0.4, the prompts, the replies, a discussion log, and a teaching HTML. See its `README.md`. |
| `dataset/` | The clause dataset and the pipeline that builds it (see below). |
| `dataset/review/` | Human-review sheets: `spot_check_control_30.xlsx` (in progress), `spot_check_30.xlsx` (not started). |
| `dataset/cleaning_work/` | Rebuild, cleaning and analysis scripts, the patch files they read, and their QA outputs cited in `CLEANING_REPORT_v1.1.md`. |
| `lit/` | Papers (PDF), `lit/lit-search/` (search results), `lit/reports/` (literature and theory reports 01-14 and the 2026-09-17 synthesis; `14_adversarial_cba_rights_review.md` is the 2026-10-21 adversarial review of the freeze / community-enforcement question). |
| `sources/` | Source PDFs; `sources/pdftext/` holds the page-marked text the pipeline reads. |
| `notes/` | Local only, not versioned. Current advisor email, clause tables checked against source text, and `archive_2026-10/`. See `notes/README.md`. |
| `_archive/` | Everything not needed to work forward. `MANIFEST_2026-09-24.md` and `MANIFEST_2026-10-13.md` list every move; earlier model versions are in `_archive/model_2026-10/`. |

## Dataset: current files

- `clauses_v1.1.csv`: 3,572 coded statements from 24 documents (codebook v1.4), including El Paso (513 rows: Ch.380 agreement, Ch.312 tax abatement and road development agreement, coded as one project) and the 2026-10-11 additions (`pima_acquisition`, `cedar_qts_full`, `wallingford`; script `dataset/cleaning_work/add_pima_cedar_wallingford_20261011.py`).
- `projects_registry_v1.csv`: 49 rows (43 plus six 2026-10/11 rejection cases added from news on 2026-11-03, tier C, not coded) (search results plus documents added later, such as the 2017 St. Louis ordinance and El Paso's 2023 agreement; the 2024–2026 range bounds the search, it does not exclude older documents we find). Column `fas_indexed` maps rows to the 10 agreements in FAS, *Before Breaking Ground* (Sept 2026).
- `codebook_v1.4.json` (current; adds verification value `plan_approval`), `codebook_v1.3.json`, `label_overrides_v1.csv` (reviewed row labels), `changelog_v1.1.csv` (every field change), `decision_variables_v1.csv`, `money_terms.csv`, `money_secondary_amounts.csv`, `obligor_map.csv`.
- `analysis_v1.1.md` and `analysis_tables/` (F1–F9), `CLEANING_REPORT_v1.1.md` (with addenda), `lancaster_menu_reconciliation_2026-09-23.md`.
- `extract/` (raw extraction) and `extract_v1.1/` (cleaned extraction, the pipeline input).

## Rebuilding

Run from this folder:

```
python dataset/cleaning_work/rebuild_20260924.py      # validate -> map_pass -> merge -> money table -> decision variables -> changelog (20 documents)
python dataset/cleaning_work/add_elpaso_20260924.py   # adds El Paso from dataset/extract/elpaso.jsonl and reruns the same steps for all 21
python dataset/cleaning_work/f_analysis.py            # descriptive tables F1-F8 and analysis_v1.1.md
python dataset/build_workbook.py                      # dataset/CBA_clause_data.xlsx
python dataset/cleaning_work/registry_fix_20260924.py # registry corrections (idempotent)
```

`run_cleaning.py` rebuilds the 22 Sept state from `extract/` and overwrites current data; it refuses to run without `--yes`.

## Not versioned

`dataset/cleaning_work/node_modules/`, `python_deps/` (tool dependencies) and LaTeX byproducts in `model/`, and `notes/`.
