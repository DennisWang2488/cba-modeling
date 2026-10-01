# Pima County / Project Blue: primary sources

Downloaded 2026-10-01. Each `.pdf` has a `.txt` next to it. Files marked OCR were scans and were converted with tesseract 5.3.4 at 300 dpi, so numbers in those files should be checked against the PDF before quoting.

The MOA text extracted earlier is `../pdftext/pima.txt`; `moa_CT2500000087.pdf` here is the same contract.

## Pima County (Legistar, Board of Supervisors)

Base URL for attachments: `https://legistar.granicus.com/pima/attachments/`

| File | Date | What it is | Legistar matter | Attachment id |
|---|---|---|---|---|
| `acquisition_agreement_CT2500000038` (OCR) | 2025-06-17 | Acquisition Agreement, County → Humphrey's Peak Properties LLC, with the BOSAIR summary page | 20027 | 59cc1cd5-71f8-474f-9af9-ffda82e4f55c |
| `camemo_projectblue_update_2025-06-13` (OCR) | 2025-06-13 | CA memo on wastewater discharge (water-cooled design) | 20027 | 378c27fa-0b70-4451-9e2e-33c823b1b5fd |
| `slides_2025-06-16` (OCR) | 2025-06-16 | Staff slides for the 06-17 hearing | 20027 | 9532c07c-cdd0-47a1-a00b-0bf2e630f7d8 |
| `camemo_tep_rate_increase_2025-06-19` (OCR) | 2025-06-18 | CA memo + TEP CEO letter on the rate case timing | 20027 | d314d15b-b6ed-4dba-9740-dfb748f2f57c |
| `zoning_datacenters_dist3` | 2025-06-30 | Dist. 3 item: zoning text amendment for data centers | 20113 | 051808c9-ccde-4cfc-8e0e-4a3439755651 |
| `boh_recommendation_dist3` | 2025-11-19 | Board of Health motion (due-diligence ordinance before closing) | 20673 | 6a07b122-ed8d-47d9-98f7-14716f0053de |
| `camemo_binding_moa` | 2025-12-10 | CA memo on the MOA; includes the MOA draft, **Attachment A = 09-18 memo**, **Attachment B = 11-06 memo with Beale's letter** | 20735 | 44ed2f5c-2972-479c-aaf7-564b7d48b25b |
| `moa_agenda_item` | 2025-12-16 | Agenda item version of the same packet | 20735 | 2f6b1c11-b211-4679-bfb7-92a960b6d27d |
| `moa_CT2500000087` | 2025-12-16 | MOA contract record CT2500000087 | 20735 | e80f2622-1740-4a84-825f-9354ca868118 |
| `camemo_land_sale_proceeds` (OCR) | 2026-02-20 | Addendum request | 21001 | 89a96ec7-df1f-4067-9dd1-e78da981905f |
| `camemo_land_sale_proceeds_2026-02-27` (OCR) | 2026-02-27 | Proposed use of $20,855,849 net proceeds | 21001 | 0455f8da-1e88-4887-b572-7b5139543a36 |
| `camemo_land_sale_proceeds_2026-03-18` | 2026-03-18 | Revised allocation | 21001 | 7c14e0a6-7452-40de-bb0b-0065130367c0 |
| `moratorium_dist3` | 2026-08-05 | Dist. 3 item: 120-day data center moratorium | 21703 | 302b7384-758e-4db0-9cb8-43fc4c5b70b3 |
| `moratorium_resolution_2026-56` | 2026-09 | Resolution 2026-56, moratorium | 21867 | 12c764f2-f432-4394-ade0-5a388cc6cdbd |

Legistar matter list: `https://webapi.legistar.com/v1/pima/matters/{id}/attachments`. Public comment letters attached to these matters were not downloaded.

## Pima County (County Administrator memos on pima.gov / CivicPlus)

Base URL: `https://content.civicplus.com/api/assets/`

| File | Date | What it is | Asset id |
|---|---|---|---|
| `camemo_tep_esa_filing_2025-08-25` | 2025-08-25 | County learns of the TEP–Beale ESA filing the same day | 6b2dfc39-d95c-4377-a177-b52d05985e5d |
| `camemo_notice_to_close_waive_2025-11-12` | 2025-11-12 | Buyer's 11-10 notice waiving §9.6.1–9.6.3 | e4c5b952-adea-4ab6-874a-ee7c4e87b559 |
| `camemo_trap_skeet_relocation_2025-11-17` | 2025-11-17 | Final report and cost estimate, Trap & Skeet relocation | e9039fee-53f6-4b41-97e9-913c49013183 |
| `camemo_update_on_closing_2025-12-24` | 2025-12-24 | Closing update: §9.6.5 lot-split waiver, assignment to Bobcat B1 LLC | 7c75a978-756a-4ef6-9bb1-c08396da774d |

## Arizona Corporation Commission, Docket E-01933A-25-0187 (`acc/`)

PDF URL: `https://docket.images.azcc.gov/{image number}.pdf`. Document list: POST `https://efiling.azcc.gov/api/edocket/documentSearchRequest` with `docketNumber`. The docket has 131 documents; public comments were not downloaded.

| File | Filed | What it is |
|---|---|---|
| `2025-08-25_tep_application_esa_E000045992` | 2025-08-25 | TEP application + redacted ESA (dated 2025-07-21) |
| `2025-09-05_tep_notice_of_filing_E000046226` | 2025-09-05 | TEP notice |
| `2025-11-19_staff_memo_proposed_order_E000047688` | 2025-11-19 | Staff memo and proposed order |
| `2025-11-20_staff_amended_order_E000047706` | 2025-11-20 | Staff amended proposed order |
| `2025-11-20_tep_response_E000047699`, `2025-11-24_…E000047778`, `2025-11-25_…E000047799` | 2025-11 | TEP responses to commissioner letters |
| `2025-11-26_tucson_motion_intervene_E000047841` | 2025-11-26 | City of Tucson motion to intervene |
| `2025-12-01_staff_notice_E000047917` | 2025-12-01 | Staff notice of filing |
| `2025-12-10_decision_81587_0000215738` | 2025-12-10 | **Decision No. 81587** with Walden dissent letter |
| `2025-12-29_tucson_rehearing_E000048435` | 2025-12-29 | Tucson application for rehearing |
| `2026-01-05_ag_rehearing_E000048509` | 2026-01-05 | AG (State of Arizona) application for rehearing, corrected |
| `2026-02-25_ag_notice_of_appeal_E000049669` | 2026-02-25 | AG notice of appeal |
| `2026-08-19_tep_notice_of_filing_E000053823` | 2026-08-19 | **ESA re-filed with fewer redactions**: termination payment and security schedules are now visible |
