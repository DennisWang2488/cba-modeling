# Data-center CBA project: progress since the 15 October meeting

Prepared 19 October 2026. One-page brief, followed by appendices: A, work log since 15 October; B, candidate verdicts; C, corrections to earlier material; D, spoken summary. Attachment: `model/addon_derivations_v0.pdf` (the 17 add-ons, 7 pages).

---

## Bottom line

Following your assessment on 15 October, we tested whether *any* decision problem suggested by the clause data yields a non-incremental contribution. We derived the remaining model add-ons, ran a one-week screening sprint over ten candidate problems, and had the results reviewed adversarially. **No candidate passed.** Each one maps to a known result once posed as "what should the county sign": limited commitment, real options, priority service, liquidated damages, stabilization clauses. We think the reason is structural. The agreements record *promises*, not *outcomes*. Nothing in the 24 documents shows a clause being invoked, so the data cannot show that current practice fails. Without such a failure, the only route to a contribution is a mathematical gap, and clause shapes rarely produce one.

## What was done (details in Appendix A)

1. **Model side.** All 17 add-ons to the two-stage noise benchmark are now derived. Every one is standard or close to standard (attachment). This confirms your 15 October assessment with a reason: changing one friction changes only *which* known result applies.
2. **Re-framing.** We collected 20 common beliefs about data-center deals and checked them against the clauses. We then tested three candidates against data; for example, Loudoun application timing shows about 3× the filing rate between the planning hearing and the grandfathering deadline (small n, descriptive only).
3. **Screening sprint (19 Oct).**
   - We re-verified the project's claims against the source text and corrected several of them (Appendix C).
   - Ten candidate problems went through two rounds, each assessed independently from an applied OR/OM angle and from an optimization angle. The second round's candidates came from an unprimed reading of three full agreements.
   - A final adversarial review re-ran the numerical work and checked 25 quotations.

## The one verified finding worth discussing

In the **approved** DeSoto (KS) agreement, the city's commitments bind future councils, while the developer's obligations are options:
- the developer is "entitled to specific performance" against the city (`desoto.txt:796`), and later rule changes do not apply unless the developer opts in (5.9);
- the city may not seek "specific performance of the Minimum Investment or construction of the Project" (`:776-777`);
- the developer "may terminate this Agreement at any time" (`:805`).

Similar enforceable freezes appear in DeKalb (IL) and El Paso (TX). Community money nets against public money: in Cedar Rapids (IA), the developer may withhold community payments if the city does not appropriate its rebate (6.8(d)). This describes specific documents, not prevalence. It is not in the closest practitioner study (FAS, *Before Breaking Ground*, Sept. 2026). The land-use law literature on development agreements may already know it, which we have not yet checked. A further risk: courts may refuse to enforce a freeze against legislative power, in which case the asymmetry exists only on paper.

## Two paths

- **A. Widen the scope.** Start from features specific to data centers rather than from clauses: very large, lumpy and partly interruptible load; speculative multi-site interconnection requests; cooling water; tax base without jobs. For each feature, find who decides what, using news, utility-commission filings and reports, and check how crowded the literature is. The clauses become supporting evidence. Risk: much of this (grid and load) is crowded, and our data advantage shrinks.
- **B. Stay with the agreements, add outcome data.** Write an applied paper: the verified asymmetry, a standard limited-commitment model, and outcome data, starting with Loudoun permit records on how a county manages the transition when it tightens rules. Risk: the mechanism is standard by construction, and FAS is close competition.

## Decisions we would like from you

1. **Scope.** May the project move beyond CBAs to data-center-specific decisions by counties, states and utilities, with the clause data as supporting evidence rather than the starting point?
2. **Standard.** Is an applied contribution acceptable: a verified finding about the deals, plus a standard mechanism, plus outcome data? Or must the mechanism itself be new?
3. **Next week.** If both paths are open, which first: the feature scan (A) or the Loudoun outcome data (B)?

*Method note.* The clause checks and literature screens were done with AI-assisted reading. Every quotation in this brief was re-checked against the source text, and the numerical results were re-run independently. Literature checks were web-based, so "no prior work found" is weak evidence.

---

## Appendix A. Work log since the 15 October meeting

| Date | Work | Result | Verdict | File |
|---|---|---|---|---|
| 15 Oct | Requirement game: separating requirement from compliance; opening gate; weak post-opening enforcement with a bond; community stake; community fund | Gate optimal iff harm ≥ delay loss (with payments); costly-sanction logic without. The conjectured "community stake" reversal is false | Standard; the bond result is too close to Xu, Zhao & Petruzzi (2021) | `model/requirement_game_v0.pdf` |
| 15 Oct | Extension drafts A–C: decaying leverage; compensation vs correction; performance-contingent fund | A: two wedges; B: what matters is the payment basis; C: no such clause exists | Close to standard; "at most an application" | `model/ext_drafts/` |
| 15 Oct | 20 common beliefs (B1–B20) from media, advocacy, industry and think tanks; 9 checked against clause data | Strongest: in development and incentive agreements, the public side is bound about as much as the developer (rule freezes, moratorium bars, resource priority) | Descriptive; partly known in land-use law | `sprint_2026-10/inputs/belief_search/` |
| 15 Oct | Phase-0 kill checks on three candidates | Annual community payments are often scheduled by abatement year (2 strict cases verified: Cedar QTS, Festus); Loudoun filings rose about 3× between hearing and deadline; parallel siting failed its toy test | Candidates 1–2 kept for screening; 3 shelved | `sprint_2026-10/inputs/phase0/` |
| 16 Oct | Project state, shelved directions with reopen conditions, search plan | Shared basis for the screening | — | `sprint_2026-10/inputs/planning/` |
| 18 Oct | Seven remaining add-ons derived: upgrades under load growth; interim curtailment; cross-dimension effects; long-run jobs; pre-construction study; developer motives; fiscal enforcement | Each reduces to a known result: capacity expansion, value of information, measure congruity, deferred-payment hostages, etc. | All standard; 17 of 17 | `model/addon_derivations_v0.pdf` |
| 19 Oct | Evidence ledger: map claims re-checked against source text | 18 verified, 5 unverifiable, 6 corrected (Appendix C) | — | `sprint_2026-10/01_evidence_and_decisions.md` |
| 19 Oct | Round 1: five decision problems (moratorium timing; annual appropriation; phased build-out; water priority; post-CO noise), each assessed by two independent tracks | Best: county sells freezes ahead of its own rule. One proposition proved (standard); two conjectures refuted numerically; one survives numerically (case-by-case approval over-sells freezes) | None passes; originality unverified | `02_track_A.md`, `03_track_B.md` |
| 19 Oct | Construction-period harm (more mitigation means a longer build) | Construction hours are set by general ordinance in 4 of 5 jurisdictions; no agreement modifies them | KILL: not a contract decision; time–cost trade-off | `11_construction_harm.md` |
| 19 Oct | Round 2 from an unprimed full reading of Cedar QTS, DeSoto and Frederick: pricing the government's future change of mind; promising what one does not control | Maps onto stabilization clauses (Shemberg 2008), regulatory takings (Blume–Rubinfeld–Shapiro 1984; Kaplow 1986), priority service (Chao–Wilson 1987), liquidated damages | KILL | `10_blind_reading.md`, `13_*`, `14_*` |
| 19 Oct | Adversarial review of everything above | Scripts reproduce; 25 of 25 quotations match; one conditional PIVOT (Loudoun transition design, needs permit data) | No KEEP | `04_red_team.md` |

## Appendix B. Candidate verdicts (adversarial review)

| Candidate | Verdict | Strongest objection |
|---|---|---|
| Transition design when a county tightens rules (Loudoun) | PIVOT, conditional | Core mechanism standard; needs parcel-level permit data to show that grandfathering changes how many projects arrive, not only when |
| County sells rule freezes ahead of its own rule | KILL | Standard selection and knapsack structure; no clause shows what a freeze costs |
| Pricing the government's future change of mind | KILL | Every clause has a counterpart in the stabilization-clause typology |
| Frederick 90-day aggregate moratorium refund | KILL | Liquidated-damages logic; the clause is in a rejected proposal |
| Promising what one does not control (water, State approvals) | KILL | Approved texts carve out third-party risk instead of guaranteeing it |
| Water priority in shortage (DeSoto) | Descriptive only | One approved document; quantities redacted; priority service is standard |
| Annual appropriation; phased build-out; post-CO noise; construction-period harm | KILL | Limited commitment; time-to-build options; inspection games; time–cost trade-off |

## Appendix C. Corrections to earlier material

- **Loudoun timing.** The post-construction noise study is due "within 6 months after the issuance of each certificate of occupancy". Correction therefore happens during operation, not before opening as the two-stage benchmark assumes. The requirement game's no-gate case covers the observed timing. A note has been added to the model file.
- **Frederick status.** The County Executive rejected the proposal on 14 September 2026, after initially endorsing it; reports cite the shield from future local laws. FAS lists it as executed, but its report predates the rejection.
- **Cedar Rapids.** The $1B figure is a "lesser of" cap on rebating the project's own incremental taxes, not a subsidy amount. The withholding clause is 6.8(d) (6.5(d) was a different agreement's numbering).
- **"Near-identical moratorium clause".** It appears in four documents, not three (El Paso 14.9 matches Piqua V.4 word for word). Beaver Dam's version was drafted by the city's own counsel, so "developer template" is unproven.
- **Counts.** Earlier counts included rejected, withdrawn and draft documents. On approved or executed documents only, "rule freezes in at least 10 of 21 projects" becomes 6, and "repeated verification in 12 of 38 issue–project pairs" becomes 6 of 13. None is a prevalence estimate.

## Appendix D. Spoken summary (about 2½ minutes)

> Since our last meeting I took your point about incremental contributions seriously and tried to test it rather than argue with it.
>
> First, I finished deriving every add-on we had listed. There are seventeen now, and all are standard or close to standard. The reason is simple: as long as the question is how the county should write a requirement, each new friction only changes which known result applies.
>
> Second, I ran a one-week screen over ten candidate problems that come from the clause data, not from the model: when a county should announce a moratorium, whether a council should keep funding an incentive, water priority in a shortage, construction-period harm, and others. Each was assessed from an applied angle and an optimization angle separately, and then reviewed adversarially. None survived. Each mapped to something known: limited commitment, real options, stabilization clauses, priority service.
>
> I think the underlying reason is that these agreements record promises, not outcomes. We have no case where a clause was actually used. So we can't show that current practice fails, and without that, a contract model has little to say that is new.
>
> One finding did hold up. In approved agreements like De Soto's, the city binds future councils with rule freezes the developer can enforce in court, while everything the developer owes is optional: it can't be forced to build, and it can leave at any time. That is verified line by line, though the land-use law literature may already know it.
>
> So I'd like your view on three things. Can I widen the project beyond CBAs, to decisions that are specific to data centers, such as load, interconnection and water, using news and regulatory filings, with the clauses as supporting evidence? Would an applied paper be acceptable, meaning this finding, a standard model and outcome data? And if both are open, which should I do first next week?
