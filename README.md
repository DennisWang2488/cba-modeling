# DDid — folder index

City-side model of US data-center community benefits agreements. All paths are relative to this folder.

| Folder | What is in it |
|---|---|
| `dataset/` | The clause dataset and the pipeline that builds it (see below). |
| `dataset/review/` | Human-review sheets: `spot_check_control_30.xlsx` (in progress), `spot_check_30.xlsx` (not started). |
| `dataset/cleaning_work/` | Rebuild, cleaning and analysis scripts, the patch files they read, and their QA outputs cited in `CLEANING_REPORT_v1.1.md`. |
| `model/` | Stylized model note (`stylized_model_v1.md`, `.tex`, `.pdf`). |
| `notes/` | `dataset_guide_zh_2026-09-24.html`: study guide to the dataset and the model (Chinese, key terms in English). `v2_walkthrough_zh_2026-10-01.md`: step-by-step notes on v2 Propositions 2–4 and an extension on proportional forfeiture (shared vs separate deposits); numbers from `v2_proportionality_check.py`. |
| `reports/` | Literature and theory reports (01–08) and the 2026-09-17 synthesis. `08_neighbor_lit.md` covers neighboring application areas (facility siting, reclamation bonds, incentive competition) and template papers in MS/OR/MSOM/POMS. |
| `sources/` | Source PDFs; `sources/pdftext/` holds the page-marked text the pipeline reads. |
| `_archive/` | Everything not needed to work forward: advisor emails and attachments (`advisor_2026-09/`), superseded dataset versions, cleaning audit helpers, old snapshots and notes, early exploration. `_archive/MANIFEST_2026-09-24.md` lists every move. |

## Dataset: current files

- `clauses_v1.1.csv`: 2,963 coded statements from 21 documents (codebook v1.3), including El Paso (513 rows: Ch.380 agreement, Ch.312 tax abatement and road development agreement, coded as one project).
- `projects_registry_v1.csv`: 41 rows (39 found by the search, plus the 2017 St. Louis ordinance and El Paso's 2023 agreement; the 2024–2026 range bounds the search, it does not exclude older documents we find). Column `fas_indexed` maps rows to the 10 agreements in FAS, *Before Breaking Ground* (Sept 2026).
- `codebook_v1.3.json`, `label_overrides_v1.csv` (reviewed row labels), `changelog_v1.1.csv` (every field change), `decision_variables_v1.csv`, `money_terms.csv`, `money_secondary_amounts.csv`, `obligor_map.csv`.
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

`dataset/cleaning_work/node_modules/`, `python_deps/` (tool dependencies) and LaTeX byproducts in `model/`.
