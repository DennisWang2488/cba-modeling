# 02 Track A: applied OR/OM assessment (Agent 2)

Date: 2026-10-19. Inputs: sprint brief; `01_evidence_and_decisions.md` (ledger, D1–D5); `06_research_decision_log.md`; research map (2026-10-18); `inputs/planning/GRAVEYARD.md`; `inputs/planning/phase0_result.md` and `inputs/phase0/03_loudoun_timing.md`; `model/addon_derivations_v0.tex`; `model/requirement_game_v0.tex`; FAS *Before Breaking Ground* (`lit/fas_download/Before-Breaking-Ground.txt`); source texts in `sources/`. Web sources were opened on 2026-10-19 unless marked otherwise. I did not read `03_track_B.md`.

**Labels.** [V] I read it in a primary contract or regulatory text (file:line given). [V-web] I read it in a public document or news page that I opened today. [M] stated in the map or the project notes; I did not re-verify it. [L] I read it in the cited scholarly work (an abstract or the first pages, as stated). [H] my inference. [U] unresolved.

## 0. Bottom line

I assessed D1, D2 and D5 and am keeping **one** card, D1, as *KEEP-conditional*. Re-framed, D1 is about how a county designs the transition when it tightens data-center rules: when eligibility vests, how long the lock-in window lasts, and whether grandfathering is conditioned on harm. It is the only candidate with a decision that a named body is taking right now. Loudoun's Board enacted a pause on 2026-09-16 and on 2026-10-06 tabled a repeal of its 2025 grandfathering after a $60M litigation warning. It is also the only candidate where a public dataset (Loudoun LOLA) can kill it within a week.

Its core mechanism is standard. Announced regulation accelerates development (Jou & Lee 2009; Lueck & Michael 2003; Haehl & Spinler 2018), and grandfathering trade-offs are textbook law and economics (Kaplow 1986; Shavell 2008). The prescription "adopt an interim moratorium to stop a race of diligence" is already in a New York State planning guide. A paper would therefore have to rest on two things. The first is measuring the lock-in window. The second is an interaction specific to CBAs that I could not find in prior work: project-specific development-agreement freezes signed *while general legislation is pending* [H, unverified]. The second rests on a single draft clause (Lancaster 12.2).

I did not fill the second card slot on purpose. D2 has already been derived and judged standard (add-on II.7), and FAS already gives its practitioner prescription. D5 does not meet its reopen condition. I found **no** construction-hour or construction-noise clause in the 36 source texts or the 3,572 coded statements. So construction-period harm stays a reparameterization (§3).

The strongest reason I may be wrong about keeping D1 is that the Loudoun "rush" may be only *acceleration* of projects already in the pipeline. In that case the design of the transition changes when projects arrive but not how many, and the card dies. That is the kill test in §1.

---

## 1. Concept card: transition design when tightening data-center rules (from D1)

**Graveyard status.** This card reopens phase-0 candidate 2 (announcement → rush) and touches B5 ("how much do moratoria delay", answered by SemiAnalysis). The GRAVEYARD has no explicit row for candidate 2, and B8 killed only the "December peak" signal. The reopen condition I claim is narrower. The object here is not how much moratoria delay. It is how much a transition rule *admits under the old rules*, and how project-specific freezes (DA clauses) interact with a pending general rule. B5's answer (the GW delayed) is silent on that. If the reviewer reads candidate 2 as covering the DA interaction too, this card is a reopen without a new idea and should be killed.

**Practitioner and actual decision.** The practitioner is a county board or city council that is tightening rules for data centers. The decision is not "how strict should the new rule be". It is the **transition design**:
- (a) which event vests eligibility under the old rules: an application under review on date X, a permit issued, or substantial construction;
- (b) how long the window is between the first public signal and the cutoff;
- (c) whether grandfathering is conditioned on harm proxies;
- (d) whether to sign project-specific agreements with freeze clauses while the general rule is pending;
- (e) later, whether to revoke grandfathering.

Each of these decisions has a source:
- Loudoun, 2025: grandfathering covered applications "already under review as of Feb. 12, 2025" and "applies exclusively to proposed data centers located more than 500 feet from residential areas" (Holland & Knight client alert, 2025-04-04) [V-web].
- Loudoun, 2026: a pause on legislative applications, plus an attempt to end grandfathering for cases that have not vested. "At least 17 land use cases representing more than 11 million square feet of development are 'grandfathered'". The County Attorney advised that "Virginia law does not allow a blanket moratorium on the processing of administrative applications" (Loudoun County press release, 2026-09-16) [V-web]. On 2026-10-06 the County Attorney warned that removal "could cost the county $60 million in litigation" and the chair tabled the item (FOX 5 DC, 2026-10-06) [V-web; single news report].
- Pima, Res. 2026-56: the cutoff is "where permits have not been issued for site improvements such as grading, paving, flood control or for building construction" (`sources/pima/moratorium_resolution_2026-56.txt:211-213`) [V].
- Lancaster 12.2: the City signs "prior to the date that it has scheduled or will schedule public hearings on the proposed legislation" and agrees the Hub "shall not be affected or impacted by such legislation" (`lancaster.txt:851-859`) [V]. This is a **draft**: a proposal, not practice.

**Benchmark policy.** Loudoun 2024–25, timeline [M, phase0/03, from county pages and McGuireWoods]:
- Board hears the project plan: 2024-02-06.
- Planning Commission hearing: 2024-09-24.
- Board hearing, which is also the cutoff: 2025-02-12. The cutoff is for applications "under review", and only for sites more than 500 ft from residential areas.
- Adoption: 2025-03-18.

So the cutoff sat roughly 12 months after the first public signal.

**Plausible failure mode.** The window admitted a pulse of by-right projects that the county then tried to unwind.
- New or change-of-use data-center site plans ran at about 1.1 per 30 days before 2024-02-05, about 3.6 per 30 days between the hearing and year-end 2024, and about 0.3 per 30 days after the cutoff [M, phase0/03].
- Five warehouse-to-data-center conversions appear only in Oct–Nov 2024, and one law firm filed seven zoning verifications in a single day [M].
- Eighteen months later the Board faced at least 17 grandfathered cases and a quoted $60M litigation exposure if it revoked them [V-web].

[H] The transition design, not the stringency of the new standard, set how much development happens under the old by-right rules. That stock is irreversible.

**Competing objectives.**
- Resident protection: proximity, noise, water.
- Legal exposure: vested rights; DA breach, where Frederick 8.3 makes a stricter noise limit an outright breach, `frederick_cba_fas.txt:474-475` [V, rejected proposal]; and DeKalb 5.6's override requires a "demonstrable and immediate threat" finding [V-ocr].
- Procedural obligations: required public hearings; Virginia's 12-month clock for legislative applications [V-web].
- Tax base.
- Developer certainty, which is what the freeze clauses buy.

**Measurable outcomes.**
- Filings, square feet (MW where the record states it) and grandfathered cases admitted during the window, relative to the counterfactual pre-signal rate.
- The share of admitted square feet in distance bands from residential parcels.
- The lag from first notice to the effective date.
- Unwind outcomes: whether revocation is attempted, the litigation cost, any settlement.
- For freeze DAs: how many were executed while legislation was pending.

**Implementable intervention** (a decision rule a county attorney could adopt):
- (i) Set the cutoff at the first formal public notice where state vesting law allows it. The feasible set is state-specific: Rhode Island vests "substantially complete" applications filed before enactment, Utah vests complete applications, and New York requires substantial construction and expenditure (search summary of state sources, §1 prior art) [V-web for the NY DOS guide; the others are a secondary summary, U].
- (ii) Condition grandfathering on harm proxies, generalizing Loudoun's 500 ft condition to cooling type or a filed noise study.
- (iii) A standing policy that project-specific freeze clauses carve out legislation already pending at signing. This is the inverse of Lancaster 12.2.
- (iv) An interim pause on legislative approvals from first notice. Loudoun adopted this in 2026, after the fact.

**Data needed and actual access.**
- Loudoun LOLA permit records: public ArcGIS REST. Phase 0 downloaded 20,538 records on 2026-10-15 [M]. Today the county ArcGIS server answered publicly, but the path `COL/LOLA_DATA/MapServer` returned 404, so the service has to be found again [V, 2026-10-19]. The phase-0 extracts (`notes/planning/phase0/loudoun/`) are on the user's machine, not this one.
- Parcel and zoning GIS for distance to residential land: probably public on the same server [H, not checked].
- The list of grandfathered cases and the County Attorney memo: the press release says the memo was released publicly, but I did not find it [U].
- Pima: the resolution text [V]; the pipeline of permitted projects [U].
- Prince William's 90-day grace period (ending around late December 2026): case system not identified [U].
- Cross-jurisdiction transition rules: FAS tracks 42 local actions, 14 of them moratoria (`Before-Breaking-Ground.txt:278`) [V], but publishes no clause data. The ordinances themselves are public; coding them is manual.
- No interviews exist and none are assumed.

**What result would change a practitioner's decision.**
- Suppose window admissions are large relative to a year of post-rule flow and are concentrated near residential land. Then a county should move the cutoff to first notice, pause at first notice, and refuse freeze DAs while legislation is pending. Loudoun's 2026 pause suggests the Board already learned this the costly way.
- Suppose instead the window mostly accelerated projects already in the pipeline, or the 500 ft condition already screened out the harmful ones. Then counties can deliberate openly with long lags at little cost. That is also actionable, and argues against reflexive emergency moratoria.

**One-week disconfirming test** (parcel-level, with LOLA):
- **Test A (induced entry versus acceleration).** For each of the roughly 16 window site plans and 5 conversions, look up records on the same PIN dated before 2024-02-06 (ZCOR, earlier site plan, rezoning). Also compute the filing rate between 2024-02-06 and 2024-09-24, which phase 0 did not report.
  - *Kill* if at least 75% of window filings had a pre-signal pipeline record. The design then shifts when projects arrive, not how many.
- **Test B (has practice already absorbed the intervention?).** Match the window filings to residential distance bands.
  - *Kill as research* (it is already practice) if the 500 ft condition excluded essentially all near-residential window filings.
- **Threats to the test.** It is unclear whether the date field is the submission date or the acceptance date [M]. The keyword match misses project code names [M]. Counts are small.

**Managerial insight, separated from standard prescriptions.**
- *Standard; a referee would recognise it.* Announcement accelerates irreversible development. Moratoria exist to prevent a "race of diligence". Grandfathering slows turnover and can be efficient after past compliance. "Cut off at announcement or adopt a stop-gap ordinance" is planning-manual advice. None of this can be the contribution.
- *Possibly distinctive [H, unverified].* When project-specific DAs are available, a county's bilateral contracts and its pending general rule are substitutes as routes to vesting. Each freeze signed during deliberation removes a project from the future rule. It also turns the cost of later revision from vested-rights litigation into contract damages, which Frederick 8.3/9.4 would even have priced.
  - The implication a practitioner would act on: negotiating a *richer* CBA during a pending ordinance can leave residents *worse* off, because the benefit is paid for with freedom over the very rule under deliberation.
  - Evidence for the sequencing is a single draft clause (Lancaster 12.2). DeKalb's freeze (effective 2025-12-08) has not been dated against any DeKalb rulemaking [U].
  - This half of the card could die on evidence alone, even if Test A passes.

**Feasibility and publication contribution.** A one-county descriptive measurement plus a stylized transition model is feasible in 4–8 weeks once the LOLA extracts are back. As it stands, the natural home is urban economics or planning (JUE, RSUE, JAPA), not MS/MSOM. An OR/OM framing would need an operational object. The candidates are a queue of pending applications with statutory clocks (Virginia's 12 months) and strategic arrival timing, or harm-budgeted selection of which pipeline projects to grandfather. Both are admission control with strategic arrivals, which I expect is standard (Naor 1969 [from memory, unverified]). Contribution: modest and applied, and conditional on Test A.

**Gate results.**
1. Named decision maker and controllable decision: **pass** (Loudoun BoS, Pima BoS [V/V-web]).
2. Consequential constraint: **pass**. Vesting law, statutory clocks and irreversibility all bind; the County Attorney's warning shows it.
3. Failure mode: **weak pass**. The rush is [M] with small n; the unwind cost comes from one news report.
4. One-week test: **pass** (Tests A/B), conditional on recovering the LOLA extracts.
5. CBA connection: **weak pass**. Freeze clauses (A1.1–A1.7) define what a later rule can reach. But the Loudoun benchmark is a zoning transition, not a CBA, and the DA-sequencing hook rests on one draft.

**Scores** (1–5).

| Dimension | Score | Justification |
|---|---|---|
| Decision importance | 4 | A live decision in Loudoun (Sept–Oct 2026). FAS cites "at least 100" localities with moratoria (`:163`) [V that FAS says so]. |
| Evidentiary support | 2 | One county; the rush is [M] with about 16 filings; the DA hook is one draft. |
| Originality confidence | unverified (lean 1–2) | The mechanism is standard; the DA-sequencing interaction was not found in prior art, but the search was web-only. |
| Feasibility | 4 kill test / 2 paper | The data are public but must be found again; n is tiny for a paper. |
| Fit with optimization skills | 2 | Mostly empirical plus real options; the OR content (admission control, optimal stopping) is likely standard. |

**Closest prior art (opened 2026-10-19).**
- Jou, J.-B. & Lee, T. (2009). "How Does a Development Moratorium Affect Development Timing Choices and Land Values?" *J. Real Estate Finance and Economics* 39(3):301–315. DOI 10.1007/s11146-009-9184-0 (Crossref and IDEAS opened; no abstract shown there). From the search-result summary of the abstract: "The development moratorium reduces the developer's option value from waiting and, thus, accelerates development." [L-partial: full text not read]. *Closest theory: the window effect is this.*
- Lueck, D. & Michael, J. A. (2003). "Preemptive Habitat Destruction under the Endangered Species Act." *J. Law & Economics* 46(1):27–60. https://gwern.net/doc/economics/mechanism-design/2003-lueck.pdf (abstract read): landowners act "to avoid potential land-use regulations"; proximity to the protected species "increases the probability that the plot will be harvested". [L] *Empirical analogue of the rush.*
- Haehl, C. & Spinler, S. (2018). "Capacity expansion under regulatory uncertainty: A real options-based study in international container shipping." *Transportation Research Part E* 113:75–93. DOI 10.1016/j.tre.2018.01.003 (IDEAS abstract): "regulatory uncertainty with grandfathering ... promotes high up-front investment leading to excess capacity and increased emissions." [L] *The closest OR/OM-venue paper: grandfathering pulls investment forward.*
- Shavell, S. (2008). "On Optimal Legal Change, Past Behavior, and Grandfathering." *J. Legal Studies* 37(1):37–. https://faculty.law.harvard.edu/steven-shavell/wp-content/uploads/sites/23/2024/10/08-Shavell-LegalChGdfhrg-JLS.pdf (abstract read): "legal rules should be more stable than would be appropriate were the relevance of past behavior not recognized and ... grandfathering ... is sometimes desirable." [L]
- Kaplow, L. (1986). "An Economic Analysis of Legal Transitions." 99 *Harv. L. Rev.* 509. https://hls.harvard.edu/bibliography/an-economic-analysis-of-legal-transitions (abstract): transition policy "concerns whether, to what extent, and in what manner the impacts of policy change upon preexisting investments should be compensated or otherwise mitigated." [L]
- Stavins, R. N. (2005). "Vintage-Differentiated Environmental Regulation." RFF DP 05-59. https://www.rff.org/publications/working-papers/vintage-differentiated-environmental-regulation/ : "standards for regulated units are fixed in terms of the units' respective dates of entry"; grandfathering retards capital turnover (summary). [L]
- Teisberg, E. O. (1994). "An Option Valuation Analysis of Investment Choices by a Regulated Firm." *Management Science* 40(4):535–548. DOI 10.1287/mnsc.40.4.535 (IDEAS abstract): uncertain regulation creates an incentive to delay construction. [L] *An MS precedent for regulation-driven timing.*
- Riddiough, T. J. (1997). "The Economic Consequences of Regulatory Taking Risk on Land Value and Development Activity." *J. Urban Economics* 41(1):56–77 (IDEAS entry opened; no abstract available). Content not read [from memory, unverified: models the risk of a regulatory prohibition as an option-value effect on development timing].
- New York Dept. of State (rev. 2010). *Land Use Moratoria*, James A. Coon Local Government Technical Series. https://dos.ny.gov/land-use-moratoria (PDF read). It lists "Prevent rush to development" as a reason for moratoria and quotes a court: interim development "would ... precipitate a race of diligence between property owners ... like locking the stable after the horse is stolen". On vested rights: "Landowners who are aware that a moratorium is under consideration may act promptly to acquire 'vested rights'". [V-web] *Practitioner prior art for the prescription itself.*
- Development agreements as bargained vesting: I found only legal commentary (Kramer, "Development Agreements: To What Extent Are They Enforceable?", TTU repository; the page returned 403, so I did not read it). The search turned up no formal economic model or empirical study of DA freezes signed during pending legislation [U: web search only; no Scholar or forward-citation search].
- FAS (2026) does not analyse transition design or the timing of signing. It reports that "the county freezing zoning laws for the time of construction" was the exchange in Frederick (`:939`) and describes Frederick 8.3 "Impairing Actions" (`:1311-1315`) [V]. Status caution: FAS calls its ten agreements "executed" (`:132`), and Frederick is among them (`:359`), but the registry records Frederick as rejected on 2026-09-14.

---

## 2. Assessed but not kept as cards: D2 and D5

**D2 (annual appropriation and revocable abatement).** It is assessed and rejected; see the no-go list, rank 1. The managerial claim that "annual, revocable, locally held abatements are the only credible post-opening lever" is already derived in add-on II.7. That derivation finds the bite equals the net remaining subsidy *D = R₁ − P₁* and judges the result standard (Babich–Tang; Levin; Thomas–Worrall) (`addon_derivations_v0.tex:202-214`). The practitioner version is already FAS's headline recommendation: "not allow for tax exemptions or provide economic incentives without the opportunity to open up negotiations beyond five years" (`Before-Breaking-Ground.txt:1528-1529`) [V]. And the sign test that phase 0 named as decisive needs abatement values for at least three projects, which we still do not have (`phase0_result.md`, "最可能错在哪里" 1, the section on where we are most likely wrong).

**D5 and the user's question on construction-period harm.**

*What I searched.* I ran:
- a grep of all 36 `sources/pdftext/*.txt` files for "construction hours/noise/activit", "hours of construction", pile driving, blasting, clock-time limits, Saturday/Sunday, haul routes, dust, "during construction", "construction period/phase/traffic";
- a regex over all fields of `dataset/clauses_v1.1.csv` (3,572 rows) for construction near noise, hours, dust, vibration, traffic or night;
- a check of the noise issue table, whose search terms already included "construction hours / hours of operation / work hours" across `pdftext/`, `pima/` and `pima/acc/` (`inputs/clause_tables/noise_clause_table_2026-10-11.md:17`).

*What I found* [V]. There is **no clause limiting construction hours or construction noise** in any project. The nearest hits are:
- Lancaster 3.1.2 (draft) requires a noise mitigation plan "to address noise concerns in the design, development, construction, and operation". Its required content, however, is "the amount of noise to be produced by normal operations" (`lancaster.txt:286-294`). No construction-period standard exists, and nothing is tied to the upfront package.
- Festus makes the developer pay "all costs associated with construction access", including traffic control and road repair (`festus.txt:208`).
- Piqua schedules road works to limit "damage to such improvements from construction traffic" (`piqua.txt:1267`).
- DeForest (withdrawn) funds public-safety staffing "during construction" (`deforest.txt:356`).

These are infrastructure-cost clauses, not limits on harm to residents.

*Verdict.* The reopen condition in the decision log is not met.

*Does the idea yield anything beyond a reparameterization?* In the current structure, no [H]:
- In the full-compliance benchmark the extra construction days *d* cost *v·d*. Adding resident harm *h_c* per construction day gives *(v + h_c)·d*. That shifts the county's package threshold and nothing else.
- Under hidden effort the developer's effort *e\* = min{1, (γ + πβ)A/k}* does not involve *d*, so *h_c* cannot change the incentive result.
- If post-CO remediation also involves construction work, both branches carry *h_c*. Their ratio changes, but the problem keeps the same form.

Two variants would be qualitative, and neither has support in the data:
- (i) Construction harm falls on *different* residents (haul routes, the whole perimeter) from operating noise (the contiguous lots in Loudoun III.E). The question becomes who is protected. That is GRAVEYARD B2, whose own reopen condition (dose-response data) is not met either.
- (ii) The developer, which cares only about the opening date, can shorten *d* by running construction at night. A construction-hour limit would then bind jointly with the package. That variant needs exactly the missing clause type.

The data cannot rule out that construction hours are regulated by general municipal noise ordinances outside these agreements [H]. Nor can they rule out that upfront packages such as barrier walls are built in parallel, so that *d* is close to 0 in practice [H]. If the second is true, the idea loses even its parameter.

---

## 3. Ranked no-go list (D2–D5)

Ranking runs from closest to viable (1) to furthest (4).

1. **D2: annual appropriation and revocable abatement (Cedar QTS 6.3(d)/6.8(d); DeSoto 3.2(b)).**
   - *Reason:* already derived and judged standard (add-on II.7). FAS has already made the prescription. The decisive data (abatement values) are missing. No non-appropriation, withholding or clawback has ever been observed being invoked (ledger E.10).
   - *Reopen:* abatement values for at least three approved projects that show the sign of A − P varying, **and** one observed exercise of non-appropriation or clawback.
2. **D3: developer phasing and exit (Cedar QTS seven phases and $18M cap; El Paso 6.2; Pima 17.3).**
   - *Reason:* the decision maker is the developer, whose costs and pipeline we cannot see. Staged irreversible investment with time to build is classic real options (Majd & Pindyck 1987, J. Financial Economics [from memory, unverified]) and overlaps GRAVEYARD A6/A14. The "cap binds after 3 of 7 phases" observation is arithmetic [H], not a failure mode.
   - *Reopen:* phase-by-phase CO dates for one multi-phase project, compared with payment triggers, that show the developer timing phases around caps or IRB votes.
3. **D4: water priority in a declared shortage (DeSoto Exh. H.E(1)).**
   - *Reason:* one approved document (Frederick is rejected); no shortage declared; no curtailment observed. A priority order fixed in advance is priority-service rationing, standard in economics (Chao & Wilson 1987, AER [from memory, unverified]). GRAVEYARD B3/B4 crowding applies by analogy.
   - *Reopen:* a second approved agreement with a priority or flow-floor clause, plus a utility's drought plan that shows the clause binding.
4. **D5: post-CO noise remediation (Loudoun III.E).**
   - *Reason:* this is GRAVEYARD A1–A4 directly. Every component has been derived and judged standard (`requirement_game_v0.tex`; add-ons). The Loudoun timing correction (remediation after CO) is already covered by Extension 1. Construction-period harm is a reparameterization, and its reopen condition is not met (§2).
   - *Reopen:* as in the decision log, plus a construction-hour clause that is written together with, and constrains, the upfront package.

---

## 4. What would change these judgments

The most likely way the D1 card is wrong is that Test A shows acceleration rather than induced entry. Then what remains is "announcements pull filings forward", which is Jou & Lee and the NY DOS guide.

The most likely way the card's distinctive half is wrong is that DA freezes are almost never signed while legislation is pending. Lancaster would then be idiosyncratic, and a draft besides. A one-day check: date each of the six strict freeze documents (B1) against the host jurisdiction's rulemaking calendar.

The most likely way the abstention on D2 is wrong is that the advisor accepts an applied contribution with standard mechanisms (the map's "我可能错在哪里", "where I may be wrong"). In that case D2 has the better clause anchor, and D1 has the better live decision.

My prior-art search was web-only. I did not search Google Scholar forward citations or INFORMS full text, so "not found" is weak evidence. Originality stays **unverified** throughout.
