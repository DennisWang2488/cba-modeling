# 06 Research decision log (internal)

Running log for the 2026-10 sprint. Each entry records the evidence, the decision, the confidence, and what would change it. The integration step adds the final entries.

---

## 2026-10-19 · Loudoun timing does not match the baseline model

- **Evidence [V]:** Loudoun Cross Mill III.E.b: the post-construction noise study is due "within 6 months after the issuance of each certificate of occupancy" (`sources/pdftext/loudoun_crossmill.txt:576-579`). Correction therefore happens during operation, after the CO. Upfront mitigation is bonded before site-plan approval and installed before the first CO (`:601-602`). Source: Agent 1 ledger A7.
- **Effect on the model:** the baseline in `model/advisor_model_v0.tex` §3 assumes the shortfall is corrected before opening. That timing is not Loudoun's. The Loudoun timing is already covered by `model/requirement_game_v0.tex` Extension 1, the no-gate regime, where residents bear harm *h* per day of non-compliant operation (map add-on no. 3, judged standard: costly-sanction logic).
- **Decision:** record the mismatch; do not revise the model during the sprint (one change at a time). A comment has been added to `advisor_model_v0.tex` at the timing row and the assumptions paragraph.
- **Open question:** whether a later model version should make the no-gate timing the baseline, since it is the observed one. Wallingford (40 days after the CO) and Frye (annual studies after operation begins) have the same timing.

## 2026-10-19 · Construction-period harm: not modelled before; on its own likely standard

- **Question (user):** more upfront mitigation means a longer build, and residents bear extra harm during construction. Is this a model direction, and was it tried?
- **Finding [V, repo files]:** never modelled. `advisor_model_v0.tex` explicitly "abstracts from construction-period harm". None of the 17 add-ons, `ext_drafts/` or GRAVEYARD covers it. In the current model the extra construction days *d* enter only as delayed benefits, *v·d*.
- **Assessment [H]:** added on its own, it only changes the per-day cost of *d* from *v* to *v + h_c*, which is a change of parameter. It would matter only if the same residents trade construction-period harm against operating-period harm, and the developer, who cares only about the opening date, biases the requirement in a predictable direction. That is still requirement design (GRAVEYARD A2).
- **Reopen condition:** clauses that regulate construction-period harm (construction hours, construction noise limits) and are written together with, and constrain, the upfront mitigation requirement.
- **Decision:** passed to Agents 2 and 3 as part of D5. Not pursued separately.

## 2026-10-19 · Process rules for the A/B round (agreed with user)

- All five Agent 1 decision problems (D1–D5) go to Agents 2 and 3. D5 includes the construction-period harm question.
- A candidate counts as "interesting" only if it passes all five hard gates in the sprint brief. The default verdict is "standard" or "unverified".
- At most one loop back. If every candidate is killed, the second round's candidates come from the user's own reading of two or three source documents and a half-page statement of what is going on in these deals, not from new agent generation.
- After the second round, whatever the outcome, go to Agent 4 and integration. A result in which all candidates are killed is itself a result to bring to the advisor.

## 2026-10-19 · Round 1 (Agents 2 and 3): no candidate passed all five gates; loop back

- **Result:** both tracks, working independently, kept only D1, with the second slot left empty. Track A: D1 as transition design when a county tightens rules (gates G3 and G5 weak; the kill test needs the LOLA extracts). Track B: D1 as a county selling freezes ahead of its own rule. Proposition 1 is proved and standard. Conjectures C1 and C2 were refuted numerically. C3 (case-by-case approval over-sells freezes and kills the rule) holds in 54 of 54 cells, but it is unproved, its originality is unverified, and no clause prices a freeze. The lead re-ran `scripts_trackB/freeze_policy.py` and the numbers reproduce.
- **Gate verdict:** no candidate passed gate 3 in either track.
- **Decision (user):** go back to step 1 under the agreed rule. The second-round candidates come from the user's own reading (`07_reading_guide.md`). Agent 4 is not run on D1 separately. D1 and C3 remain on the record as round-1 output.
- **Reopen condition for D1/C3:** a document linking the size of community benefits to regulatory exposure, or a proof of C3 together with a literature check that does not find it.

## 2026-10-19 · Frederick status resolved; 09 (lead's reading) received; 08 not yet written

- **Frederick status [V-web, news]:** the County Executive (Fitzwater) rejected the proposed DRRA on 2026-09-14, 13 days after celebrating it on 2026-09-01, and extended the moratorium to 2027-07-01. News reports say her letter objected in part to provisions that would have shielded the project from future local laws, i.e. the freeze. The developer (Catellus) has sued over the moratorium. It argues that the County Council, not the Executive, holds zoning authority. FAS lists Frederick as "executed" (`Before-Breaking-Ground.txt:359`), but it wrote this before the rejection, so the registry is right. Sources: foxbaltimore.com "SUN: Frederick data center deal promises $110M" and "Data center lawsuit alleges Frederick County executive…" (not yet opened at full text; based on search summaries).
- **09 (lead's reading):** Frederick recital 12 / 13 / 9.1C state the freeze-for-benefits exchange verbatim (about $100M plus a density cut from 18.3M to 15M sq ft, in exchange for a commitment to "refrain from changing the County Zoning Laws"). Re-checked at `frederick_cba_fas.txt:89-117, 1162-1166` [V]. 09 states that it is primed toward D1 and is not independent.
- **Process:** the agreed rule says the round-2 candidates come from the user's own reading (`08_my_reading_notes.md`), which does not exist yet. 09 is a cross-check, not a substitute, unless the user decides otherwise.
- **07 corrected:** DeSoto Article 5/6 titles, the Exhibit H line (1649), and the Frederick status.

## 2026-10-19 · Process change (user): blind agent reading replaces the user's own reading

- **Decision (user):** the user will not read the legal documents. A fresh agent with no prior context reads Cedar QTS, DeSoto and Frederick from an isolated copy, with no access to the repo, the map, 01–09 or the web, and writes `10_blind_reading.md`.
- **Consequence:** the round-2 candidates are again agent-derived. This removes the priming that 09 admits to, but does not supply the user's own judgment. Agent 4 must be told this.
- **In parallel:** construction-period harm is examined once more (`11_construction_harm.md`). The variant tested is compression of construction (night or weekend work) against construction-period harm, with a county hour cap. It is killed if construction hours are set by general ordinance rather than negotiated in the agreements.

## 2026-10-19 · Construction-period harm: KILL

- **Evidence:** `11_construction_harm.md`. Construction hours are regulated by general ordinance or state rule in 4 of 5 jurisdictions checked (Loudoun §654.02(d)(7); De Soto §8-603(c); Chandler §11-10.2, from a 2016 copy; Maryland COMAR 26.02.03.02). The Cedar Rapids Ch. 56 copy, also from 2016, has no construction rule. No agreement waives these rules. The compression variant reduces to a Kelley (1961) time–cost trade-off plus a Pigouvian term.
- **Decision:** KILL. Not a contract decision (gate 5 fails), and standard (gate 3 fails). Round 2 proceeds with R2-1 and R2-2 (`12_round2_candidates.md`).
- **Reopen:** an agreement that waives or modifies the general construction-noise ordinance in exchange for something.

## 2026-10-19 · Round 2 results

- **Track A (`13`):** no cards. R2-1 KILL, gate 3: the clauses map onto the stabilization-clause typology (Shemberg 2008), and full compensation is the setting of Blume–Rubinfeld–Shapiro (1984) and Kaplow (1986). R2-2 KILL, gate 3: the approved texts carve out third-party risk instead of guaranteeing it. The surviving fragment, the DeSoto water priority, is round-1 D4 again.
- **Track B (`14`):** card K1 (Frederick 9.4 aggregate-days refund), recommended KILL. Proposition 1 is proved and elementary. C4 is refuted by a three-period counterexample; the lead re-ran `r2_c4_tiny.py` and it reproduces. C5 is numerical only. R2-2 is standard (priority service, over-reliance).
- **Corrections to `12`:** the 9.4 refund counts only County-caused moratoria. DeSoto's priority and repair promises cover only the city's own system.

## 2026-10-19 · Adversarial review (`04`): no KEEP

- **Verdicts:**
  - one conditional PIVOT: Track A's round-1 D1, transition design when a county tightens rules, tested on Loudoun permit data. Blocked here: the LOLA extracts are on the user's machine, and the public endpoint returned 404;
  - DeSoto water priority: descriptive only;
  - KILL: R2-1, R2-2 as posed, B1/C3, K1, D2, D3, D5 and construction-period harm.
- **Overturned argument, not a verdict:** Track A's claim that approved deals price a change of mind cheaply ("the screen worked") is contradicted by specific-performance clauses enforceable against the city (DeSoto `:796`; DeKalb 10.1; El Paso immunity waiver). The consequential-damages waivers come from about four drafting lineages, not seven independent documents. "DeSoto overrides its water ordinance" is overstated (§15-505 lets the council restrict classes "wholly or in part").
- **Reproduction:** the scripts reproduce, and 25 of 25 quotations match. C5's "17,160 of 17,160" is mostly vacuous: only 14% of those cases have an interior peak.
- **Diagnosis (meta-question):** the failure lies mostly in the question form (every candidate was posed as normative single-planner optimization) and the search method (web abstracts are biased toward finding a neighbouring framework). Underneath both: the data contain promises, not outcomes, so gate 3's "failure of existing practice" cannot be satisfied from the clause data.
- **Strongest descriptive finding:** in approved agreements, the public side binds successor councils to freezes the developer can enforce by specific performance, while the developer's obligations are options: no specific performance of construction (DeSoto `:776-777`), exit at will (`:805`), and community money that nets against public money (Cedar QTS 6.8(d)). The lead verified the DeSoto lines. It is not in FAS. **Caveats:** (i) land-use law on development agreements (freezes in exchange for exactions) is old (`inputs/belief_search/02`), so the novelty of the asymmetry framing is unverified; (ii) under the reserved-powers doctrine courts may not enforce freezes against legislation [U]; a one-day legal-research check settles it.

## 2026-10-19 · Integration and decision

- **Sprint outcome.** No candidate passes the five gates. The sprint brief anticipated this as a possible result, and it is reported as such.
- **User's re-framing (2026-10-19):** CBAs may be the wrong place to start. Start instead from what is specific to data centers (load, interconnection, speculative requests, water, tax base without jobs), using news, regulatory filings, reports and the academic literature, with the clauses as supporting evidence. **Lead's view:**
  - this agrees with the red team's diagnosis (outcome data are needed);
  - but it carries two risks: the grid and load literatures are crowded, and the exclusive data advantage is lost;
  - proposed method: features × decision maker × crowdedness, with the clause data used where it fits. One link [H]: data-center features (speed-to-power, multi-site shopping) may explain *why* the public side accepts asymmetric commitments.
- **Advisor brief (`05`):** three decision questions:
  1. scope beyond CBAs;
  2. whether an applied contribution with a standard mechanism is acceptable;
  3. which path comes first next week.

  The user chose to omit the red team's question on the user reading the documents.
- **Confidence:**
  - high that the 17 add-ons and the round-1/2 candidates are standard as posed (two tracks plus a red team, with scripts reproduced);
  - medium on the diagnosis;
  - low on the novelty of the asymmetry finding, which is unverified against the land-use law literature.

## Next experiments (pending advisor decisions)

1. **Legal check (1 day):** case law on enforcing development-agreement freezes against legislative acts in KS, IL and TX (DeSoto, DeKalb, El Paso). Plus the land-use law literature on development agreements and contract zoning, to check the asymmetry framing.
2. **If path B:** recover the Loudoun LOLA extracts (`notes/planning/phase0/loudoun/`, about 6.4 MB on the user's machine) and run Track A's Test A. For about 16 window filings, look for earlier records on the same parcel before the first public signal. If 75% or more have them, the card dies.
3. **If path A:** a new sprint (not a round 3). Run a feature scan over news, state PUC large-load tariff dockets, FERC large-load material and LBNL/EPRI reports. For each feature, give the decision maker, evidence that the decision happened, a literature crowdedness check, and whether the clause data apply. At most five candidates, then Tracks A/B and a red team as before. The red team's lesson applies: pose at least one candidate as a *positive* (why does X happen) question, and require full-text rather than abstract-level prior-art checks for any kill.
4. **Model file:** decide whether `advisor_model_v0` §3 adopts the observed no-gate timing or is retired as a benchmark. Left open until the scope decision.

## 2026-10-19 · Advisor communication: email plus three attachments (replaces sending `05`)

- **Decision (user):** `05_advisor_brief.md` is too long and too complex for the advisor. It is kept as internal background. What will be sent is the email in `advisor_email/email.md`, based on a draft from another session, plus three attachments:
  1. `1_model_extensions.pdf` (= `model/addon_derivations_v0.pdf`);
  2. `2_screening_summary.pdf` (1 page);
  3. `3_clause_patterns.pdf` (1 page).
- **Correction to the other session's draft:** it said "16 of the projects explicitly exclude third-party beneficiaries". Re-counted against the source text, the figure is **15 of 24** coded documents:
  - 5 approved or executed: Beaver Dam, Cedar QTS, DeKalb, El Paso, Festus;
  - 4 with unverified signature status: Cedar Google, Piqua, Port Washington, Pima land sale;
  - 6 draft, unsigned, withdrawn or rejected.

  Frye has no such clause. DeSoto has no exclusion; instead it makes the *developer* a third-party beneficiary of the city's water agreements (Exhibit H, `desoto.txt:1681`).
- **Added to the email:** the lopsided-commitment pattern (DeSoto 5.9, 8.2, 8.3); the "promises not outcomes" diagnosis; and a note that the grid-access literature is crowded.
