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
