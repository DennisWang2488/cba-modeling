# 01 Evidence and decisions (Agent 1)

Date: 2026-10-19. Inputs: research map (2026-10-18), `00_source_access.md`, `inputs/`, `dataset/projects_registry_v1.csv`, and the source texts under `sources/pdftext/` and `sources/pima/`. The clause CSV was used only to find locators. Every quotation below was re-read in the text file at the line given.

**Labels.** [V] verified in a text-layer source; [V-ocr] verified in OCR text (character errors are kept as they appear); [V-img] read from a rendered page image of the source PDF (Festus p.7 only); [M] stated in the map or the project notes and not re-verified here; [H] my inference; [U] unresolved. "Status" gives the registry status first and then what the text itself shows.

**Bottom line.** The map's direction holds: in the development and incentive agreements, the public side commits away future regulatory and fiscal discretion, and those commitments are verbatim in the texts. Four map statements need correcting before they reach the advisor.
- The "near-identical moratorium clause" appears in **four** documents, not three: El Paso 14.9 is word-for-word Piqua V.4. Beaver Dam is the *least* similar of them, and the parties' counsel differ in every document, so the text cannot show who wrote the template.
- The Cedar QTS withholding clause is **6.3(d)/6.8(d)**, not 6.5(d). 6.5(d) is Cedar Google's numbering.
- The "$1B" is a **lesser-of cap** on tax-increment rebates, not a subsidy amount.
- The Loudoun III.E post-construction remediation happens **after** the certificate of occupancy (CO), not before opening as the baseline model assumes.

Everything here is a contractual promise. Apart from Pima's resolution and memos, nothing below is evidence of operational practice.

---

## A. Evidence ledger

### A1. Public-side constraints: rule freezes and moratorium bans

| # | Claim / project / section | Status | Verbatim quotation (file:line) | Counterparty | Trigger | Enforceability | Money | Label |
|---|---|---|---|---|---|---|---|---|
| A1.1 | DeKalb 5.6: post-signing measures do not apply | Adopted. Text: Ordinance 2025-050, effective date Dec 8, 2025 (`dekalb_vector.txt:51`); clerk certification dated Jan 6, 2026 (`:2474`) | "No ordinance, resolution, policy or other measure enacted after the Effective Date that relates directly or indirectly to the Property, the Project or to fees associated with or the timing, sequencing or phasing of the development or construction of the Project shall apply to the Property or this Agreement, unless:" (`dekalb_vector.txt:448-451`) | JJK 343, LLC (`:52-53`) | Any new city measure touching the project, its fees or its timing | Company is the beneficiary. The exception needs all of: written findings, "narrowly tailored", "demonstrable and immediate threat to the public health and safety", citywide application, and no material change to vested rights (`:451-457`). Remedies per `dekalb_vector-073` [M] | None | [V-ocr] |
| A1.2 | Beaver Dam 7(f), same subject | Signed. Text: City acknowledgement notarized Dec 2024 (`beaverdam.txt:795-801`); Company acknowledgement block blank in this copy (`:815-819`) | "It is not the City's practice to, nor will it, adopt ordinances, resolutions, policies or other measures that would directly or indirectly apply to the projects or to fees associated with or the timing, sequencing or phasing of the development or construction of the projects" (`beaverdam.txt:454-457`). The "(f)" label is lost in OCR | Degas, LLC (`:6`) | City adopts a project-specific measure | A city covenant not to adopt, rather than a non-application rule. Exception: health/safety, and "generally applicable and not specific to certain projects or industries" (`:458-459`) | None | [V-ocr] |
| A1.3 | Piqua V.4, same subject | Registry: scanned copy; only page 1 checked; signature unverified | "No ordinance, resolution, policy or other measure enacted after the Effective Date that relates directly or indirectly to the Project or to fees associated with … shall apply to the Property or this Agreement, unless it is (i) reasonably found by the City to be necessary to the public health and safety of the residents of the City" (`piqua.txt:350-354`) | J5 LLC d/b/a Shaytura LLC (`:8`) | As A1.1 | Health/safety and citywide exception only (`:354-356`) | None | [V-ocr] |
| A1.4 | El Paso 380: 14.2 (no rule changes), 14.5 (vested right), 14.9 (moratoria) | Executed (council approval 2023-12-04) | 14.2: "The City shall not add or modify any Applicable City Rule, including any zoning, land use or building regulation, with" [line lost in OCR] "Land, the Company or the data center industry or in a manner that adversely affects the Project" (`elpaso_380.txt:1094-1097`). 14.5: "The Company has the vested right to develop and operate the Project pursuant to Chapter 245 of the Texas Local Government Code" (`:1118-1119, 1124`) | Seafox-Wurldwide LLC (`:10`, `:36`) | City rule changes that target the project or the industry | 14.9 has the same text as Piqua V.4 (`:1154-1164`). 14.4: staff shall not "recommend or support any new Taxes" applicable solely to the project (`:1107-1108`) | None | [V-ocr]. 14.2 is incomplete because of OCR [U] |
| A1.5 | Festus I.I.E: rules frozen at the effective date, including "sound" | Approved; residents' lawsuit (registry) | "the zoning, land use, subdivision, permitting, building. sound, road, utility, and related development standards … shall be … in effect on the Effective Date" (`festus_combined.txt:469-473`). Proviso: "provided that nothing herein shall be construed as a limitation on the police powers of the City or the legislative authority of the Council to adopt regulations applicable to the Project, subject to the rights vested in Developer pursuant to Missouri law" (`:480-483`) | CRG Acquisition, LLC (ordinance caption, `:4`) | "Subsequent Changes", which include any "moratorium, or new enactment" (`:487`) | Opens with "To the fullest extent permitted by applicable law" (`:468`). The police-power proviso makes this **weaker** than DeKalb or El Paso: the freeze reaches only as far as Missouri vested-rights law | None | [V-ocr] |
| A1.6 | Lancaster 12.2: pending data-center zoning will not apply | Draft. Text: "___ day of November, 2025" (`lancaster.txt:8`) | "The City, by executing this Agreement and by doing so prior to the date that it has scheduled or will schedule public hearings on the proposed legislation, acknowledges and agrees that the design, construction and operation of the Lancaster AI Hub shall not be affected or impacted by such legislation" (`lancaster.txt:851-859`) | LPE 01 PROPCO LLC and two other owners (`:9-12`) | Adoption of the pending zoning amendments | For Hub West the exemption holds only if plans are submitted within two years (`:858-861`). This resolves the concern in `00_source_access` §3: the clause opens with a staff acknowledgment but **is** a freeze | None | [V]. A draft is a proposal, not practice |
| A1.7 | DeSoto 5.9: changes in applicable rules | Approved. Text header: "FINAL - REDACTED" (`desoto.txt:8`) | "No addition to, or modification of, the Applicable Rules adopted or effective after the Effective Date shall be applied to the Project unless agreed to in writing by the Parties or unless it is necessary to the public health and safety of residents of the City and is generally applicable on" a City-wide basis (`desoto.txt:393-395, 400`) | Mount Sunflower Properties, LLC (`:6`) | Any later rule change | **One-way ratchet:** "the Developer may, in its sole discretion, give the City written notice of its election to have any subsequent change in the Applicable Rules applied" (`:400-402`). The developer chooses which new rules bind | None | [V] |
| A1.8 | DeSoto Exh. H.E(1): water priority in a shortage | As A1.7 | "If any water shortage is declared by the City, the City will grant the Project first priority classification in uninterrupted use of the Water System and Sewer System and only residential users, public buildings and services, and health care facilities shall take precedence" (`desoto.txt:1815-1818`) | As A1.7 | City declares a shortage | Also: "the City will not reduce the flow of water to the Property or the Project below the capacities agreed upon in Appendix 1" (`:1819-1820`). The developer becomes a third-party beneficiary of the City–RWD #7 water agreements (`:1680-1682`) | Developer funds the improvements (`:1672-1674`) | [V]. Correction: report 02 says only residents' *indoor potable* use ranks first. The text also ranks public buildings and health care above the project |
| A1.9 | Frederick 8.3: "Impairing Actions" are county breach | **Rejected** 2026-09-14. Text: "___ day of _________________, 20 26" (`frederick_cba_fas.txt:8`) | "Any County action after the Effective Date that imposes a noise limitation on the Property more restrictive than 55 dBA violates Section 8.3 of this Agreement." (`:474-475`). 8.3 itself is at `:1065-1074` (this confirms the section exists, which `00` left open) | Quantum Maryland, LLC (`:9`) | Any county downzoning, reclassification, or new capacity/performance limit | Owner gets all 8.2 remedies, and its deadlines toll day for day (`:1074-1079`). 8.3 does not limit the County's power "to legislate … to protect the general health, safety and welfare" (`:1080-1083`) | Via 8.2 (see A2.1) | [V]. Proposal only |
| A1.10 | Port Washington; DeForest (in report 02's list of 10) | PW: public version, signature unverified. DeForest: **withdrawn** | PW: interests "consistent with the 1-3 Technology Campus District ordinance as adopted on May 6, 2025, are vested" (`port_washington.txt:180-182`). DeForest 6(L): "the Village cannot surrender its governmental authority by contract" (`deforest.txt:671-674`) | — | — | PW only acknowledges existing zoning. DeForest *reserves* public authority: a counterexample, and withdrawn | — | [V]. Both are weak members of the "10" |
| A1.11 | (Not in the map) Pima County moratorium, Res. 2026-56 | Adopted 2026-09-22 (`moratorium_resolution_2026-56.txt:266`) | "This moratorium shall apply to future development of new data centers where permits have not been issued" (`:212-213`). Findings: "a clear and imminent danger to the health and safety of the community" (`:177`) | n/a (public act) | 120-day pause (`:46`) | Grandfathers permitted projects. Its findings are written in the "imminent danger" language that DeKalb-type exceptions require [H] | — | [V]. **The only item in this ledger that records an action actually taken** |

### A2. Reverse hostage (public action triggers a payment back to the developer or lets it withhold)

| # | Project / section | Status | Quotation | Trigger | Enforceability / remedy | Money | Label |
|---|---|---|---|---|---|---|---|
| A2.1 | Frederick 9.4 (+ 8.2) | **Rejected proposal**; execution date blank | "Should any moratorium or moratoria caused by the County … last more than ninety (90) days in the aggregate, Owner shall be entitled to a return of all funding provided to the County pursuant to Sections 4.5 and 4.6 of this Agreement." (`frederick_cba_fas.txt:1212-1215`). 8.2(2): on termination "County shall reimburse Owner for the monetary value of all Community Benefits delivered prior to the date of default" (`:1052-1054`) | County-caused moratorium (including "de facto": any block on plats, permits or site plans, `:1203-1207`) of more than 90 days in aggregate | Owner may seek specific performance, mandamus, termination with reimbursement, or damages that include loss of property value (`:1049-1063`) | §4.5 nominal ≈ $111M, of which ≈ $56M certain cash [M, phase0 §5]. The map's earlier "$81M" is wrong per phase0 | [V]. Evidence of what a developer asked for, not of practice |
| A2.2 | DeSoto 3.2(b), 8.3 | Approved | "In the event that a series of IRBs for any phase of the Project is not approved by a future governing body of the City … the City agrees to reduce or rebate other fees, taxes, charges, assessments or other impositions proportionately for such phase so that Developer’s cost of operation would be the same had such IRBs been approved." (`desoto.txt:200-203`; repeated in 8.3 at `:816-819`) | Future council refuses a per-phase IRB, which is considered "at approximately Substantial Completion of each such building" (`:189-191`) | Not an event of default (`:815-816`). The City is not obligated to pledge revenues "attributable to public improvements and/or land outside the Project Site" (`:819-821`), so compensation is capped at project-site impositions [H] | Compensating fee/tax reductions, not a refund | [V] |
| A2.3 | Cedar QTS: the map says "6.5(d)"; **actually 6.3(d) (grants) and 6.8(d) (rebates)** | Approved. Text: "Execution Version" (`cedar_qts_full.txt:2`); notary blocks dated Nov–Dec 2025 (`:1588-1779`) | "the Developer and all of the Property Owners collectively shall have the right to terminate this Agreement or to withhold the Community Betterment Fund payment up to the amount of the Economic Development Rebate not paid by theCity." (`cedar_qts_full.txt:1244-1247`); same for grants at `:1157-1164`. Cedar QTS 6.5 is "Reduction of Grant Payments" (jobs) (`:1174`). The 6.5(d) numbering belongs to Cedar Google (`cedar_google.txt:686-691`) | **Fiscal**, not regulatory: council non-appropriation, or court invalidation | Non-appropriation is "under no circumstances" a default (`:1241`); after a 10.6 termination "no damages shall be deemed to accrue" for non-funding (`:1456-1458`) | Offsets the community payment against the city's rebate or grant | [V-ocr]. Map citation wrong |
| A2.4 | Counterexample: Festus IV.T | Approved | "no Force Majeure Event shall excuse, delay, reduce, offset, or suspend any obligation to pay money under this Agreement, including the Community Development Payments" (`festus_combined.txt:845-847`); FM includes "changes in applicable law, moratoria" (`:839`) | — | — | Payments survive moratoria | [V-ocr] |

### A3. "Enforcement follows money, not harm"

| # | Instance | Status | Quotation | Reading | Label |
|---|---|---|---|---|---|
| A3.1 | Cedar QTS 5.2(b)/6.5(a): jobs shortfall stops a grant and is not a default | Approved | failure "shall be governed exclusively by Sections 6.5 and 6.9 hereof and shall not constitute an Event of Default" (`cedar_qts_full.txt:760-761`); fewer than 15 FTE means "the City shall have no obligation to make the next Economic Development Grant payment" (`:1175-1177`) | Jobs are enforced only through the city's own payment | [V-ocr] |
| A3.2 | El Paso 4.3 | Executed | "Nothing in this Agreement shall be construed to require the Company to achieve the Employment Commitment" (`elpaso_380.txt:449-450`) | Same | [V-ocr] |
| A3.3 | Pima acquisition 17.6.3 | Signature status not verified [U]; the county signature line looks empty in OCR (`acquisition_agreement_CT2500000038.txt:1040`) | "$ 12,500.00, with a maximum amount of $250,000.00 per 6-month period"; aggregate "shall not exceed $1,000,000.00"; "sole and exclusive remedies" (`:977-985`) | Priced, capped option | [V-ocr] |
| A3.4 | Loudoun III.E (noise): no monetary consequence | Approved 5-4 (registry; the text is the pre-vote action item, `loudoun_crossmill.txt:1-3`) | "The Zoning Administrator may interpret and enforce the Pre and Post Construction Noise Studies and any necessary noise mitigation measures." (`:632-634`) | Harm side: enforcement is administrative with no stated sanction | [V] |
| A3.5 | **Counter-evidence: non-money levers exist** | Cedar QTS approved; El Paso executed | Cedar QTS 10.2: "The City may withhold the Certificate of Occupancy for the particular Data Center" for any Event of Default (`cedar_qts_full.txt:1423`). El Paso 312 §6.10: on termination for missed investment or completion, "Company must pay the City any taxes that were abated" (`elpaso_312.txt:766-772`) | The pre-CO lever is not tied to money. STATE §6 and the cross-topic table say "no clause recaptures incentives"; **El Paso 312 §6.10 contradicts that**, although its trigger is construction/investment, not operation | [V-ocr] |

Assessment: the instances are verified. The generalization "only jobs/investment carry graduated consequences" is [H], built on a single coder's issue tables. The data cannot rule out that harm standards are enforced through ordinances outside the contracts, which report 02 itself concedes.

### A4. Community payments conditional on abatements; Cedar QTS $18M and "up to $1B"

| # | Item | Quotation | Reading | Label |
|---|---|---|---|---|
| A4.1 | Cedar QTS $18M | "$300,000 annually for each Project Phase"; begins "no later than December 1 of the fiscal year the City first receives incremental taxes from the Project Phase"; aggregate "will not exceed $18,000,000.00" (`cedar_qts_full.txt:1263-1275`). Resolution: "a maximum aggregate payment amount of $18 million" (`cedar_qts_resolution.txt:60`) | Up to **7** phases are allowed (`resolution:54`). At $6M per phase the $18M cap **binds after 3 phases** [H, arithmetic]. The payment is a *precondition of the developer's* grants and rebates (`:1109-1111`, `:1208-1209`). The fund benefits "the community, including the Company and its employees", and the Company gives input on its use (`:1266-1267`, `:1278`) | [V-ocr] / [V] |
| A4.2 | "Up to $1B" for the developer | Grants "shall not exceed the lesser of: (i) the amount of available incremental taxes under the formulas … ; or (ii) $1,000,00o,000.00" and are "payable from and secured solely and only by incremental taxes" from the property (`cedar_qts_full.txt:1084-1088`). Resolution: each rebate is "70% of the tax increment" (`cedar_qts_resolution.txt:63-64`) | **A ceiling on rebating the project's own new taxes, not a subsidy amount.** Comparing $18M with $1B (the map's "1.8%") compares a cap with a cap. The electric-franchise-fee rebates (75%, §6.7, `:1182-1186`) come on top | [V-ocr]. Map overstated |
| A4.3 | Festus: payment conditional on abatement | "(iii) Notwithstanding anything herein to the contrary, no Community Development Payment shall be due to the City if the Project does not receive a personal property tax abatement pursuant to the Port Authority Documents." (festus.pdf p.7; the OCR text breaks off at `festus_combined.txt:231`). Payments are "separate from, and in addition to, any PILOT Payments" (p.7 §3) | Abatement is granted by the Port Authority, not the City | [V-img] |
| A4.4 | "7 of 10 annual-payment projects" | See B3 | Partly definitional: 3 of the 7 are PILOTs or host fees *in lieu of* the abated tax | [M], audited in B3 |

### A5. Near-identical moratorium language, side by side

Method: I extracted each clause body, removed the heading, lowercased it, stripped punctuation, and ran word-level `difflib` (script in scratchpad; not committed).

| Pair | Similarity ratio | Words matched in order |
|---|---|---|
| Piqua V.4 vs **El Paso 14.9** | **0.99** | 91 of 92 vs 92 (the only differences are OCR "(i)/(ii)") |
| DeKalb 5.6 vs Piqua V.4 | 0.73 | 88 of 149 vs 92: DeKalb = Piqua text + "the Property," + about 57 added words that narrow the exception |
| DeKalb vs Beaver Dam | 0.49 | 60 of 149 vs 94 |
| Beaver Dam vs Piqua | 0.69 | 64 of 94 vs 92 |

What is identical across all four: "…directly or indirectly … to fees associated with or the timing, sequencing or phasing of the development or construction of the [P]roject[s] … unless … reasonably found by the City … necessary to the public health and safety of the residents of the City … (except to the extent necessary in the event of a natural disaster)".

How they differ:
- **Beaver Dam** is a promise by the city ("It is not the City's practice to, nor will it, adopt…", `beaverdam.txt:454`). The other three say measures "shall [not] apply".
- **DeKalb** adds written findings, "narrowly tailored", "demonstrable and immediate threat", and a vested-rights proviso (`dekalb_vector.txt:451-457`). This makes it the hardest to override.

The template covers a whole block of sections, not one clause. Each document has the sequence Alternative Energy → Project Approvals → Moratoria → Timeframes and Staffing → Other Approvals (`beaverdam.txt:445-469`; `dekalb_vector.txt:418-458`; `piqua.txt:343-366`; `elpaso_380.txt:1137-1165`). The DeKalb and El Paso vested-rights wording also matches ("maintain, remodel, renovate, rehabilitate, rebuild, replenish, or replace", `dekalb_vector.txt:319-321`; `elpaso_380.txt:1124-1125`).

Who wrote it: the four developer entities differ, and so does developer counsel: Quarles & Brady (`beaverdam.txt:627-628`), Tabangay & Turner (`dekalb_vector.txt:682-684`), Vorys (`piqua.txt:836-837`), Winstead (`elpaso_380.txt:1003`). Beaver Dam's Exhibit J was "drafted by" Stafford Rosenbaum (`beaverdam.txt:1412-1414`), the **City's** counsel (`:620-623`). So "developer-side template" is [H]. A common upstream source, such as one end-user's term sheet, is plausible but not shown in any text [U]. The map calls these "three counties"; all four are cities.

### A6. Residents are not parties

- **Pima 15.10** is in the **land-sale (acquisition) agreement**: "This is not a third-party beneficiary contract." (`pima/acquisition_agreement_CT2500000038.txt:781`) [V-ocr].
- The Pima **MOA** has no third-party clause either way. Its community-relevant enforcement is weak: neither party may "compel specific performance", and for the Section 3 renewable-energy commitment "no monetary damages, penalties, or specific performance shall be available as a remedy" (`pdftext/pima.txt:272-286`). The county signature is blank (`:293-298`) [V].

A keyword search across all 37 source texts found a no-third-party-beneficiary clause in 16 coded projects: Beaver Dam, Cedar Google, Cedar QTS, DeForest (withdrawn), DeKalb, El Paso (all three documents), Festus, Frederick (rejected), Hermantown (draft), Lancaster (draft), Liberty (unsigned), Piqua, Port Washington, Wallingford (unsigned), and the Pima acquisition agreement [V/V-ocr; locations in the grep output]. Festus IV.U is the bluntest: "may only be enforced by City and Developer" (`festus_combined.txt:849`).

No such clause was found in DeSoto, Frye, Loudoun, Middlesex, the Pima MOA, St. Louis or Warrenton. Nothing searched was a clause *granting* residents enforcement rights. Three nuances:
- Frederick 10.13 bars public third-party-beneficiary status "without the written consent of the County" (`frederick_cba_fas.txt:1353-1356`), so the county could grant it.
- **DeSoto makes the developer a third-party beneficiary** of the City's water agreements (`desoto.txt:1680-1682`).
- Liberty has a nonprofit (Liberty Institute) as a contract **party** (`liberty.txt:5-8`), but unsigned.

The map says "no project requires resident consent". I found no such requirement in the texts. The registry lists Columbia GA as "contingent on Nov 2026 referendum" (news only; no text) [U].

### A7. Loudoun Cross Mill III.E (the baseline)

| Step | Text | Quote (`loudoun_crossmill.txt`) |
|---|---|---|
| Standard | 55 dB(A) at the lot line of contiguous lots that permit single-family homes (zoning-defined, not occupancy-defined) | "shall be 55 dB(A)" (`:552-554`) |
| Pre-construction | Study before the first site plan; if it exceeds the limit, mitigation is shown on the site plan, "bonded prior to approval of said site plan, and installed prior to the first certificate of occupancy" | `:560-562`, `:590-602` |
| Post-construction | Study "within 6 months after the issuance of each certificate of occupancy" | `:577-580` |
| Remediation | Affidavit within 60 days; installation "within 60 days thereafter"; follow-up study within 60 days; certificate within 60 days | `:609-628` |
| Enforcement | Zoning Administrator "may interpret and enforce"; all evidence is affidavits from the owner's consultant | `:565-567`, `:632-634` |

Corrections to the map:
1. The map's model says remediation "must be completed before opening" ("补完才能开业"). The text puts the post-construction study and remediation **after** CO, during operation. Only *pre-construction* mitigation is gated by CO. The baseline's delay-cost structure (vβ per dB before opening) therefore does not describe III.E [V; the model implication is H].
2. The remediation clause cross-references "Proffer II.D.b." (`:610`), apparently a drafting error for III.E.b [V].
3. No repeat testing is required after the follow-up study.

---

## B. The three map counts

**B1. "At least 10 of 21 projects freeze rules" (report 02).**
- Denominator: 21 data-center projects = 24 coded IDs minus the duplicates (cedar_qts/cedar_qts_full, pima_blue/pima_acquisition) and the 2017 St. Louis TIF ordinance [H, reconstructed]. It **includes** drafts, rejected, withdrawn and unsigned documents.
- Reproduction: all 10 cited clauses exist (A1.1–A1.10). A keyword search ("moratori", "vested", "subsequent change", "interim control") of the remaining 11 found none, so 10 reproduces as a count of documents containing such language.
- Strict version: drop Frederick (rejected), DeForest (withdrawn, and it reserves authority), Lancaster (draft) and Port Washington (acknowledgment only). That leaves **6**: Beaver Dam, DeKalb, El Paso, DeSoto, Festus, and Piqua (signature unverified). Festus is qualified by its police-power proviso.
- These are documents found by search plus the FAS list, not a sample. **Not a prevalence.**

**B2. "12 of 38 issue × project pairs have repeated verification" (cross-topic table).**
- Reproduced exactly. From `commitments_cross_topic_2026-10-11.csv`, keep core rows (harm_limiting or benefit_delivery, minus definition, cost_sharing, ordinance-reference and other) and count a pair as "yes" if any core row is: 38 pairs, 12 yes.
- The 38 include Lancaster, DeForest, Frederick, Wallingford, Hermantown, Port Washington, Pima MOA and the St. Louis term sheet. DeForest (water) and Hermantown (water) are among the 12 "yes".
- Restricting to registry-approved/executed documents gives **6 of 13**. On harm topics alone (noise, water, trees) it is 3 of 8, and all three "yes" come from Frye ordinance references or Loudoun tree monitoring.
- Two caveats:
  - The registry says Frye is "Approved", while the cross-topic notes call it unsigned [U].
  - The related "3,208 statements have no verification" reproduces (3,208 of 3,572), but the denominator includes 731 constitutive rows (definitions etc.) for which verification does not apply.

**B3. "7 of 10 annual-payment projects tie payments to abatement" (phase0/02).**
- Reproducible only with a reconstruction. The report's table headed "14 projects" has **15 rows**. Dropping 4 front-loaded projects (Frederick, Middlesex, Lancaster, Pima MOA) and St. Louis (timing unstated) leaves 10: Liberty, Port Washington, DeForest, Cedar Google, Cedar QTS, Piqua, DeSoto, Festus, Wallingford, Warrenton. The 7 are the last seven.
- Problems:
  - (i) DeSoto and Piqua are **PILOTs** and Wallingford is a host fee in lieu of tax, so being tied to abatement is true by definition.
  - (ii) Warrenton is a Ch.100 *plan*, its payments are triggered by bond issuance and the state exemption, and its terms sit in bond documents we do not have.
  - (iii) The 10 include withdrawn DeForest and unsigned Liberty and Wallingford.
- Strict version: payments that are *not* themselves tax substitutes, in approved documents, and contingent on an incentive. That is **2 verified (Cedar QTS, Festus)**, plus Cedar Google (public version, signature unverified).

---

## C. Players and stages (short)

| Link | Stage | Source |
|---|---|---|
| Developer ↔ city/county: development agreement with freeze, approvals timetable and expedited review | Approvals | DeKalb 5.6–5.7, El Paso 14.3/14.8 [V-ocr] |
| City council → developer: per-phase IRB/abatement votes; non-appropriation | Approvals → operation | DeSoto 3.2(b) [V]; Cedar QTS 6.3/6.8 [V-ocr] |
| State law constrains what the county can grant or bind | Approvals | El Paso 14.5 (Tex. LGC ch. 245) [V-ocr]; DeSoto 3.2 (K.S.A. 12-1740, school levy cannot be abated, `desoto.txt:192`) [V]; Pima moratorium under A.R.S. §11-833 (`:108-109`) [V] |
| Separate public body grants the abatement | Approvals | Festus: Port Authority Documents [V-img] |
| Utility ↔ developer, bypassing the county | Interconnection | Pima memo: TEP filing an ESA "for up to 286 Megawatts" and "Prior to today, the County was unaware of the efforts between TEP and Beale" (`camemo_tep_esa_filing_2025-08-25.txt:14-16`) [V] |
| City as water utility ↔ project | Operation | DeSoto Exh. H.E(1) [V] |
| Developer → city: community payment flows (city decides allocation) | Operation | Cedar QTS 6.10; Festus I.B.2 "sole discretion" (`festus_combined.txt:234-235`) [V] |
| Residents → contract | Enforcement | Excluded as third-party beneficiaries (A6). Residents act only through litigation (Festus, Middlesex: registry [M]) or politics (Pima moratorium findings [V]) |
| Zoning administrator → owner | Enforcement | Loudoun III.E.c.iii [V] |
| Developer exit at will | Operation / enforcement | DeSoto 8.3 "may terminate this Agreement at any time" (`desoto.txt:805-806`) [V]; Cedar QTS 10.6–10.7 "free to proceed with the construction and operation" (`:1461-1462`) [V-ocr] |
| Siting competition among jurisdictions | Siting | No contract text shows it [H] |

---

## D. Decision problems (five)

Each one names a party that actually makes the choice, with a clause showing the choice exists. Labels refer to the evidence above.

**D1. When and how to change the rules: the county/city moratorium and its announcement.**
- **Decision maker:** county board or city council (Pima, Lancaster, Loudoun).
- **Controls:** whether to adopt a moratorium or rule change; its scope (grandfathering cut-off: "permits … not issued"); findings; sequencing relative to signing development agreements (Lancaster signs "prior to" scheduling hearings).
- **Timing:** announcement → hearing → effective date; development agreements signed in between become frozen.
- **Constraint:** existing agreements exempt their projects unless written imminent-threat findings are made (DeKalb 5.6); state statute (A.R.S. §11-833).
- **Objective:** protect residents and infrastructure without breaching the agreements already signed.
- **Observed difficulty:** each signed agreement shrinks what a later moratorium can reach. Loudoun applications rose about 3× between the hearing and the grandfather deadline [M, phase0/03, small n].
- **Sources:** A1.1, A1.6, A1.11.
- **Graveyard:** reopens candidate 2 (announcement → rush) and touches B5 (how much moratoria delay). It is new only if the object is the *joint* timing of rule change and contract signing [H].

**D2. Whether to appropriate the incentive each year, on operating phases.**
- **Decision maker:** city council (Cedar Rapids; DeSoto for the IRB series).
- **Controls:** appropriate or not the grant/rebate each year; approve or refuse each phase's IRB; CO withholding (pre-CO only).
- **Timing:** annual, per phase, for 20 years.
- **Constraint:** non-appropriation lets the developer withhold the community payment or terminate (Cedar QTS 6.3(d)/6.8(d)); DeSoto must offset a refused IRB with fee reductions; the developer can exit at will and keep operating.
- **Objective:** net revenue and compliance (jobs).
- **Observed difficulty:** the only post-operation lever is the incentive itself, which the contract ties to jobs, not to harm (A3).
- **Sources:** A2.2, A2.3, A3.1, A3.5.
- **Graveyard:** this **is** phase-0 candidate 1 (from B6). A referee would recognise conditional subsidies and clawbacks as standard.

**D3. When to build each phase, and when to exit.**
- **Decision maker:** the developer.
- **Controls:** when to reach CO or substantial completion for each phase (this triggers IRB votes, payments and increment); whether to terminate.
- **Timing:** staged, up to 7 phases (Cedar QTS), with completion deadlines (El Paso 6.2: grant years cut if construction starts after 5 years; Pima 17.3: 60 months) and windows (Lancaster West: 2 years).
- **Constraint:** payment caps that bind part-way ($18M = 3 of 7 phases); per-phase remedies (`cedar_qts_full.txt:1420`).
- **Objective:** subsidy value minus payments.
- **Observed difficulty:** community payments start only with built phases, while entitlements vest at signing [H].
- **Sources:** A4.1, A2.2, A3.5.
- **Graveyard:** close to A6/A14 (stage-dependent levers, sequential learning) and to real-options timing. Likely standard [H].

**D4. Water allocation in a declared shortage.**
- **Decision maker:** city as water utility (DeSoto; Hermantown 4.18(a) [M]).
- **Controls:** declaring a shortage; curtailment by user class.
- **Timing:** event-driven, during operation.
- **Constraint:** the contract fixes the priority order and a flow floor ("will not reduce the flow … below the capacities agreed upon in Appendix 1").
- **Objective:** supply to residents and public facilities.
- **Observed difficulty:** the allocation rule is set years ahead, before demand is known, and the project needs "continuous evaporative cooling" (`desoto.txt:1815`).
- **Source:** A1.8. One approved document; Frederick (rejected) only.
- **Graveyard:** not reopened; B3/B4 concern electricity. Evidence is thin [H].

**D5. Post-CO noise remediation (the baseline).**
- **Decision maker:** the owner chooses mitigation; the zoning administrator decides whether to enforce.
- **Controls:** pre-construction package; post-CO measures; enforcement.
- **Timing:** pre-CO bond, then four 60-day steps after a study within 6 months of CO.
- **Constraint:** affidavits from the owner's consultant; no money sanction.
- **Objective:** 55 dB(A) at contiguous residential lots.
- **Observed difficulty:** verification is a single post-CO test plus one follow-up.
- **Source:** A7.
- **Graveyard:** reopens A1–A4 directly. Only the timing correction (remediation during operation, not before opening) is new information, and it does not change the standard character.

---

## E. Negative findings and corrections to the map

1. **Template count and attribution.** Four documents share the clause, not three; El Paso 14.9 = Piqua V.4. Beaver Dam is the least similar of the four. Developer counsel differs in all four, and Beaver Dam's Exhibit J was drafted by the City's counsel. "Developer template" is unproven [H/U]. They are cities, not counties.
2. **Cedar numbering.** The withholding clause in Cedar QTS is 6.3(d)/6.8(d); "6.5(d)" is Cedar Google's numbering.
3. **"$1B".** It is a lesser-of cap on rebating the project's own increment (70%), so the $18M vs $1B ratio is not meaningful.
4. **Loudoun baseline.** Post-construction remediation occurs after CO; the model's "fix before opening" is not in III.E.
5. **"No clause recaptures incentives"** (STATE §6, cross-topic finding 4) is contradicted by El Paso 312 §6.10 (executed), which recaptures all abated taxes for missed investment or completion.
6. **DeSoto water priority** also ranks public buildings and health care ahead of the project, not only residents' indoor potable use.
7. **"8 documents with public shall ≥ developer"** reproduces only by counting the Cedar QTS resolution and full agreement separately (7 distinct projects). It also counts subsidy payments as public obligations.
8. **Festus freeze** is subject to an express police-power proviso. It is weaker than the map's grouping implies.
9. **Could not verify:**
   - Piqua's signature and substantive clauses beyond OCR (registry: page 1 only) [U].
   - Pima acquisition signature [U].
   - Beaver Dam Company acknowledgement (blank in this copy) [U].
   - El Paso 14.2 complete text (OCR lost a line) [U].
   - DeKalb remedies and exit clause (taken from phase0 notes) [M].
   - Frederick money totals [M].
   - Columbia GA referendum [U].
   - The Loudoun 5-4 vote: the registry says so, but the text is the pre-vote item [M].
10. **Searched for and not found:**
    - Any clause granting residents enforcement or consent rights.
    - Any payment tied to a measured harm outcome (consistent with GRAVEYARD A9).
    - Any freeze or anti-moratorium language in the 11 projects outside report 02's list.
    - Any evidence in these files that a freeze, refund or withholding clause was ever **invoked**. This is the main limit: everything above is promise, not practice.
11. **Novelty, bluntly.** A referee would recognise rule freezes and vested rights in development agreements, unenforceable CBAs for third parties, and conditional subsidies with clawbacks as standard land-use and public-finance knowledge. Two things are plausibly distinctive and still unchecked: the cross-state reuse of an identical clause block, and the pairing of fiscal non-appropriation with withholding of community payments [H].
