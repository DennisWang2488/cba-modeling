# DDid — folder index

All paths in notes and scripts are relative to this folder.

| Folder | What is in it |
|---|---|
| `attachments/` | Files sent to the advisor (workbook, status page, research log, spot checks, model note). Pipeline scripts write here. |
| `correspondence/` | Emails to the advisor and the zipped attachment bundles that went with them. |
| `notes/` | Meeting notes, dataset guide, research-direction notes, continuation prompts. |
| `dataset/` | CBA clause dataset: extracts, codebooks, builds, analysis tables. |
| `dataset/cleaning_work/` | Cleaning, QA and rebuild scripts plus their working outputs. |
| `dataset/cleaning_work/snapshots/` | `*_before_YYYYMMDD` copies taken before each rebuild; `rebuild_*.py` diff against these. |
| `model/` | Stylized model note (canonical copy; `attachments/` has the sent copy). |
| `reports/` | Literature and theory reports (01–07) and the 2026-09-17 synthesis. |
| `sources/` | Source PDFs; `sources/pdftext/` holds the page-marked text the pipeline reads. |
| `early_exploration/` | 2026-09-05 to 09-16 work: Lancaster noise inventory, clean-energy menu, toy model. |
| `_archive/` | Exact duplicates removed from their original spot (kept, not deleted). |

## Fixed locations (do not move)

- `meeting_note_2026-09-17.html` stays at the top level: `dataset/update_docs*.py` rewrite it there.
- `dataset/extract*/`, `dataset/cleaning_work/`, `sources/pdftext/`, `attachments/` are hard-coded in the scripts.
- `dataset/cleaning_work/node_modules/` and `python_deps/` are tool dependencies; not in git.

## Running scripts

Run from this folder, e.g. `python dataset/cleaning_work/rebuild_20260924.py`.
