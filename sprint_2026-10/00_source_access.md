# 00 Source access check（Step 0）

Date: 2026-10-19. Input for Agent 1. The only check here is whether each source the map cites **exists and can be located in the text**. Clause meaning, trigger, enforceability and money flows are not checked; that is Agent 1's job.

Labels: [V-loc] = the section number or keyword was found in the source text at the line given (meaning not read); [M] = stated only in the research map (2026-10-18); [U] = not found or not accessible.

## 1. Files the map cites that are not in this repo

The map's "仓库里还没做的小事" section says this round's model files were never committed. None of the following is in this container, so Agent 4 cannot spot-check the 17 add-ons against their derivations:

- `model/advisor_model_v0.tex` (§3–4 baseline model)
- `model/requirement_game_v0.tex`
- `model/addon_derivations_v0.tex` / `.pdf` (summary of the 17 add-ons)
- `model/addons/`, `model/ext_drafts/`, `model/stylized_v0.tex`
- `notes/planning/phase0_result.md` (phase-0 summary: payments and tax abatements, developer exit rights)
- "subagent report 02" (source of the map's counts: "at least 10 of 21 projects", "12 of 38", "7 of 10")
- the issue tables checked against source text (noise, water, jobs), under `notes/`

Without these, Agent 4 can check the 17 add-ons only against the one-line summaries in the map's "17 个附加组件" tab, and every count in the map stays [M].

## 2. Main sources named in the sprint

| Project | Text file | Format | Status (registry) | Caveat |
|---|---|---|---|---|
| Cedar QTS (A&R DA) | `pdftext/cedar_qts_full.txt`; resolution `pdftext/cedar_qts_resolution.txt` | OCR | Approved | Registry: RapidOCR drops some lines |
| DeSoto (Mount Sunflower DA) | `pdftext/desoto.txt` (2,923 lines) | text layer | Approved | Header reads "FINAL - REDACTED"; no PDF in `sources/` |
| Loudoun Cross Mill proffers | `pdftext/loudoun_crossmill.txt`; `loudoun_crossmill.pdf` | text layer | Approved 5-4 | Registry doc date 2025-07-15 |
| Frederick DRRA | `pdftext/frederick_cba_fas.txt` | text layer | Rejected by county 2026-09-14 | Execution date blank ("___ day of ____, 20 26"), i.e. an unsigned proposal; obtained via FAS |
| DeForest pre-annexation | `pdftext/deforest.txt` | text layer | Withdrawn 2026-01-20 | Draft |
| Wallingford host fee | `pdftext/wallingford.txt` | text only | Unsigned; execution date blank | Schedule A missing (line 26 refers to "attached schedule A") |
| Middlesex CBA | `pdftext/middlesex_cba.txt` (150 lines) | text layer | Approved 2-0; unsigned copy; in litigation | CBA text only; the MDA and side letter are not in `pdftext/` |

## 3. Can the clauses behind the map's anomalies be located?

| Map claim | Location | Result |
|---|---|---|
| Frederick 9.4: de facto moratorium, refund to developer | `frederick_cba_fas.txt:394` "shall constitute a de facto moratorium, as defined in Section 9.4" | [V-loc]; rejected proposal |
| DeSoto 3.2(b): city compensates if future council withholds later bond series | `desoto.txt:156` "3.2 Industrial Revenue Bonds" | [V-loc] for 3.2; subsection (b) not checked |
| DeSoto 5.9: changes in applicable rules | `desoto.txt:393` "5.9 Changes in Applicable Rules. No addition to, or modification of, the Applicable Rules…" | [V-loc] |
| DeSoto: "first priority" during a water shortage | `desoto.txt:1816` "the City will grant the Project first priority classification" | [V-loc] |
| Cedar 6.5(d): developer may withhold community payment when city stops rebates | `cedar_qts_full.txt:1174` §6.5 "Reduction of Grant Payments"; `:1246` "…Community Betterment Fund payment up to the amount of the Economic Development Rebate not paid" | [V-loc]; check that line 1246 belongs to 6.5(d) |
| Cedar: $18M community fund | `cedar_qts_resolution.txt:57-60` "20 annual Community Betterment Payments per Project Phase … $300,000 per completed Project Phase … maximum aggregate payment amount of $18 million" | [V-loc] |
| Cedar: up to $1B in developer subsidies | not searched | [M] |
| DeKalb 5.6 moratoria clause | `dekalb_vector.txt:448` "5.6 Moratoria or Interim Control Ordinances. No ordinance, resolution, policy or other…" | [V-loc]; OCR |
| Beaver Dam, same clause | `beaverdam.txt:454` "Moratoria or Interim Control Ordinances. It is not the City's practice to, nor will it,…" | [V-loc]; OCR; **opening differs from DeKalb/Piqua**, so the map's "almost identical" needs a side-by-side comparison |
| Piqua, same clause | `piqua.txt:350` "V.4 Moratoria or Interim Control Ordinances. No ordinance, resolution, policy or…" | [V-loc]; scanned OCR |
| Festus I.I.E vested rights | `festus_combined.txt:476` "shall have such vested and ongoing rights"; `:487` "…moratorium, or new enactment" | [V-loc] for the keywords; section number I.I.E not matched; OCR |
| Lancaster 12.2 | `lancaster.txt:848` "Section 12.2 The Parties further acknowledge that the staff of the City of Lancaster…" | [V-loc]; draft; **opening is a staff acknowledgment, which may not be a rule freeze; needs reading** |
| El Paso 14.2 / 14.5 | `elpaso_380.txt:1092` "14.2 Compliance With and Changes in Applicable City Rules"; `:1112` "14.5 Entitlement to Develop" | [V-loc]; OCR |
| Pima excludes third-party beneficiaries | `pima/acquisition_agreement_CT2500000038.txt:781` "15.10 No Third-Party Beneficiaries. This is not a third-party beneficiary contract." | [V-loc]; **the clause is in the land-sale agreement, not the community-benefit MOA**; signature status unverified |
| Loudoun III.E: 55 dB(A) at residential boundary | `loudoun_crossmill.txt:554` "…shall be 55 dB(A)" | [V-loc] |

## 4. Notes for Agent 1

- Use `dataset/clauses_v1.1.csv` only to find clauses (stmt_id → page/locator). Every quotation must come from the text files above, because the coding was done by one person.
- For OCR sources, label a confirmed quote [V-ocr], not [V]. If precision matters, spot-check the line against the PDF.
- Not checked here: whether Frederick 8.3 exists (the regex "8\.3" also matched "18.3 million"); the map's three counts ("at least 10 of 21 projects", "12 of 38", "7 of 10"), all [M] until report 02 is available.
