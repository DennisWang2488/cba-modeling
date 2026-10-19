# 11 Construction-period harm: compression versus construction-hour limits

Date: 2026-10-19. Status: one-variant kill check, as requested in `06_research_decision_log.md` (last entry). Inputs: `model/advisor_model_v0.tex` §3–4; `model/requirement_game_v0.tex` Extension 1; `02_track_A.md` §2; `03_track_B.md` §3; the sprint brief; `sources/pdftext/*.txt`; municipal codes opened on the web today.

**Labels** (sprint brief). [V] read in a primary contract or regulatory text in the repo (file:line). [V-web] read today in a primary regulatory text online (URL given). [M] map or project notes, not re-verified. [L] read in the cited scholarly work (abstract or landing page, as stated). [H] my inference. [U] unresolved.

**Verdict up front: KILL.** In the four jurisdictions where I could read the code text, construction hours or construction-noise levels are set by general ordinance or state regulation. In Cedar Rapids the code I read has no construction-hour rule at all. No agreement in the 36 source texts negotiates, waives or modifies those rules. The hour cap is therefore not a contract decision, so gate 5 fails. The model also fails on its own terms. Under the natural separable specification, compression only replaces the per-day cost of the package's extra days: *v* becomes ψ(ŝ), the social cost per workday at the compression the developer chooses under the cap. That is the reparameterization Tracks A and B already found, plus a second-best Pigouvian cap. The only non-trivial effect needs a fixed mobilisation cost, and that is a standard fixed-charge threshold.

---

## 1. Kill check 1: is the hour cap a CBA decision?

### 1.1 General ordinances, by jurisdiction

| Jurisdiction | Rule found | Section | Status of my reading |
|---|---|---|---|
| **Loudoun County, VA** | Prohibited as plainly audible noise: "Construction, demolition and/or maintenance activities which produce sound between the hours of 9:00 p.m. and 7:00 a.m. (or until 9:00 a.m. on Saturdays, Sundays, and federal holidays)." Construction is not among the 14 exemptions in (e). Violations are Class 3 to Class 1 misdemeanors; the Board may seek an injunction. No variance or permit route appears in the section. | Codified Ordinances §654.02(d)(7) | [V-web], read in two copies of the text: a 2018 Board of Supervisors public-hearing item (https://loudoun.granicus.com/MetaViewer.php?view_id=74&clip_id=5689&meta_id=150198) and an HOA reproduction (https://www.broadlandshoa.org/wp-content/uploads/2021/12/From-Loudoun-County-Noise-Ordinance.pdf). The official AmLegal page returned 403, so I have not confirmed that the 2026 text is unchanged [U]. Search summaries also report that the Zoning Ordinance noise table §5-1507(F) exempts "construction, demolition and/or maintenance activities" from its dB limits; I did not open that page. |
| **De Soto, KS** | It is a Noise Disturbance when construction sound is "Plainly Audible across any property boundary line between the hours of 10:00 p.m. and 7:00 a.m. Between the hours of 7:00 a.m. and 10:00 p.m., this activity shall not be subject to the time, area and dB(A) limits". Relief exists: there is no Noise Disturbance where the person holds a written "license or permit … which specifically allows sound levels in excess … from the Governing Body of the City." | City Code §8-603(c); exemption §8-605(d) (permit form cites "§ 8-805" [sic]) | [V-web], https://desotokansas.citycode.net/chapter-8-health-and-welfare/article-06-noise/ ("Current through Ordinance No. 2696, adopted August 20, 2026"); permit form https://www.desotoks.us/DocumentCenter/View/498/Noise-Permit-PDF. A KSHB news item says the city is preparing a new noise ordinance aimed at data centers; I did not open it [U]. |
| **Chandler, AZ** | Within 500 ft of residential property, construction work "may not begin prior to 5:00 a.m. and may not continue beyond 10:00 p.m. on weekdays" and on weekends and holidays "shall not begin prior to 7:00 a.m. and must stop by 7:00 p.m." Extended hours are possible only by encroachment permit for work "in a public place or right-of-way". | City Code §11-10.2(B)–(C) | [V-web], a Municode printout dated 6/10/2016 (https://nonoise.org/lawlib/cities/ordinances/Chandler,%20Arizona.pdf). I did not confirm the current text [U]. |
| **Frederick County, MD** | State floor: construction or demolition noise may not exceed "90 dBA during daytime hours" (7 a.m.–10 p.m.), or at night the Table 1 levels (55 dBA residential, 62 commercial, 75 industrial). Exempt: pile driving 8 a.m.–5 p.m., daytime blasting, "Construction and repair work on public property". | COMAR 26.02.03.02(B)(2), (C)(2); definitions 26.02.03.01(B)(4), (14) | [V-web], https://www.law.cornell.edu/regulations/maryland/COMAR-26-02-03-02 and …-01. The county's own code, §1-11-6 "Nuisance – noise levels", returned 403. Search snippets show similar 90 dBA and pile-driving or blasting hour exemptions [U, not read]. |
| **Cedar Rapids, IA** | Chapter 56 limits only listed sources: vehicles, amplified sound, animals, lawn equipment, chain saws and refuse trucks. Its dB table (residential 60 dBA from 7 a.m. to 10 p.m., 50 dBA from 10 p.m. to 7 a.m.) applies only to those listed sources. **Construction is not a listed source, and the chapter has no construction-hour rule.** | Municipal Code §§56.01(q), 56.02 | [V-web], a Municode printout dated 6/10/2016 (https://www.nonoise.org/lawlib/cities/ordinances/Cedar%20Rapids,%20Iowa.pdf). I did not check the current text or any other chapter, such as the building code [U]. Aggregator sites claim 7 a.m.–8 p.m. weekday construction hours; I treat that as unverified template text. |

What the files say: in four of the five jurisdictions, construction hours (Loudoun, De Soto, Chandler) or construction-noise levels (Maryland) are fixed by general legislation or state regulation. In the fifth, Cedar Rapids, the 2016 code I could read does not regulate construction noise at all. A missing ordinance does not make hours a contract decision: the Cedar Rapids agreements are silent too (§1.2).

### 1.2 Do the agreements negotiate, waive or modify these rules?

The grep covered `sources/pdftext/*.txt` for "noise ordinance", "ordinance" or "chapter" within 60 characters of "noise", "variance", "waive/waiver" near "ordinance/code", clock times ("a.m./p.m."), "night", "weekend", "Saturday/Sunday", and "blasting". This adds to the construction-hour search already reported in `02_track_A.md` §2.

- **No agreement sets, waives or varies construction hours** [V, negative]. Every clock-time and weekend hit is in notice or business-day boilerplate, for example `elpaso_312.txt:103`. The only "variance" with operative content is DeSoto 9.1, which concerns **fees**: the City "will advance and support all credits, exemptions, offsets, and other waivers or variances as necessary" to keep City Fees under $1M (`desoto.txt:827-831`).
- **Agreements state that ordinances apply.** Under Cedar Rapids–Google 3.2(c), plan approval "shall not be deemed to constitute approval or waiver by the City with respect to any building, fire, zoning or other ordinances" (`cedar_google.txt:344-346`). DeForest says "nothing in this Agreement shall be construed as a waiver of any such Ordinance requirements" (`deforest.txt:212-213`; withdrawn).
- **Ordinance references concern operating noise only.** Frederick 4 sets 55 dBA "Once a CDI Facility has received a Certificate of Occupancy" and ties it to Zoning Ordinance §1-19-8.402(F)(1) (`frederick_cba_fas.txt:464-476`; rejected 2026-09-14). The Provo staff text compares the operating level with "the noise ordinance" (`provo.txt:222`). Loudoun III.E's pre- and post-construction noise studies cover operating noise (`loudoun_crossmill.txt:560-609`).
- **One indirect channel** [H]. Frederick 8.3 ("Impairing Actions") treats as a breach any County action that "imposes a new size, capacity, or performance limit on a CDI Use" (`frederick_cba_fas.txt:1065-1072`). A stricter construction-hour rule *might* fall under it, but 8.3 carves out legislation "to protect the general health, safety and welfare of residents" (`:1082-1083`), and the agreement was rejected. This is D1 (freezes), not a negotiated hour cap.
- **A contract term that does bear on compression** [V]. Cedar QTS 3.3(a) requires West Phase 1 to be "completed no later than thirty (30) months from the commencement of construction", subject to Unavoidable Delays (`cedar_qts_full.txt:610-622`). A completion deadline is a *floor* on construction speed, set by contract. The hour limit is a *ceiling*, set by ordinance. See §3.4.

**Kill check 1 result.** Construction hours are set by general ordinance, or by nothing, and no agreement negotiates them. So the hour cap is **not** a CBA decision. The only discretionary lever left with the county is the ordinance's permit or exemption route. In De Soto that route sits with the Governing Body (§8-605(d)); in Chandler it is an encroachment permit for public right-of-way only (§11-10.2(C)); in Loudoun §654.02 shows none. Whether De Soto trades such permits informally alongside data-center approvals is [U]. Nothing in the files shows that it does.

---

## 2. Kill check 2: closest prior art

| Citation | Venue, identifier, what I opened | Quoted or close paraphrase | Relation to the variant |
|---|---|---|---|
| Kelley, J. E. (1961) | *Operations Research* 9(3):296–320, doi:10.1287/opre.9.3.296. Opened https://ideas.repec.org/a/inm/oropre/v9y1961i3p296-320.html [L, abstract] | The model "incorporates sequence information, durations, and costs" and "is a special parametric linear program". | Time–cost (crashing) curve. Compression intensity *s* is crashing. |
| Fulkerson, D. R. (1961) | *Management Science* 7(2):167–178, doi:10.1287/mnsc.7.2.167. Opened https://ideas.repec.org/a/inm/ormnsc/v7y1961i2p167-178.html [L, abstract] | "Each job has an associated crash completion time and normal completion time"; the method "solves this problem for all feasible time intervals." | Same. My toy has one activity, so this reduces to a scalar convex crash cost. |
| Lewis, G. & Bajari, P. (2011) | *QJE* 126(3):1173–1211, DOI 10.1093/qje/qjr026 (DOI from a search summary). Opened the NBER w14855 abstract, https://nber.org/papers/w14855 [L, abstract] | "slow completion times inflict a negative externality on commuters"; scoring auctions "give contractors explicit time incentives". | **Closest economics prior art.** A public principal, a contractor who under-values speed, and a contract instrument that prices time. My *v > π* wedge is their commuter externality. |
| Herbsman, Z. J., Chen, W. T. & Epstein, W. C. (1995) | *J. Constr. Eng. Manage.* 121(3):273–281 (citation from a search summary; page not opened) | [from search summary, unverified] A+B and incentive/disincentive contracting to shorten highway construction. | Practitioner time-pricing. Time-pricing is the developer-speed side; the hour limit is the other side. |
| National Academies / NCHRP Report 726 (2012), *A Guidebook for Nighttime Construction: Impacts on Safety, Quality, and Productivity* | doi:10.17226/22723. Opened the landing page only, https://www.nationalacademies.org/read/22723/chapter/2 | Content not read. A search summary says night work affects neighbours through noise when "background noise is reduced" [unverified]. NCHRP Report 475 (2002) is said to give agencies a quantitative procedure for choosing night versus day work [from memory/search, unverified]. | **Closest applied prior art**: an agency choosing night work against daytime traffic disruption and neighbour nuisance. |
| Panwar, A. & Jha, K. N. (2019) | *Construction Management and Economics* 37(12):727–739, doi:10.1080/01446193.2019.1590615. Opened https://ideas.repec.org/a/taf/conmgt/v37y2019i12p727-739.html [L, abstract] | "the simultaneous optimization of four objectives: time, cost, resources and environmental impact." | Time–cost–environment scheduling. Weighted-sum scalarisation, the same "scalarised bi-objective" form Track B named. |
| Hanna, A. S., Taylor, C. S. & Sullivan, K. T. (2005) | *J. Constr. Eng. Manage.* 131(6):734–739 (from a search summary; ASCE page not opened) | [search summary, unverified] Productivity falls as weekly hours rise. | Microfoundation for a convex compression cost φ(s). |
| Pigou (1920), *The Economics of Welfare*; Baumol & Oates (1988), *The Theory of Environmental Policy* | [from memory, unverified] | A tax or quantity limit on an activity with external cost; the second-best quantity cap. | The hour cap is a quantity instrument on an externality-generating input. |

**Economics of construction-noise regulation and work-hour restrictions.** One standard and one extended web search found ordinance pages and permit fee schedules (NYC after-hours authorisations, San Diego permit fees), but **no** scholarly cost–benefit or valuation study of construction-hour limits [U]. That is a web search only; I ran no Scholar or forward-citation search. A Virginia DOT source in the results lists "noise … local ordinances" among the factors in allowable-work-hour decisions (not opened). Together, the CPM crashing literature, Lewis–Bajari time incentives and NCHRP night-work guidance cover the variant's mechanism.

---

## 3. Minimal model, as a check that the mechanism is empty

Kill check 1 removes the cap as a *contract* instrument. The brief made the model conditional on surviving kill check 1, so this section is not a candidate. I keep it to one question: if *s_max* is an **exogenous ordinance parameter**, does it change the county's *package* decision in a non-trivial way? The answer below is no. That is useful because it closes the variant independently of the ordinance facts.

### 3.1 Set-up

This extends `advisor_model_v0.tex` §3 (full compliance, no hidden effort) with one control and one parameter. The motivating facts are the hour rules in §1.1; no clause motivates *s*.

- The construction workload is *W = D₀ + d·m₀* normal-pace days, where *m₀ ∈ {0,1}* is the package.
- The developer chooses compression *s ∈ [0, min{s̄, s_max}]*. Calendar construction time is *W/(1+s)*, and the compression premium is *W·φ(s)*, with φ convex, φ(0)=0 and, in the toy, φ = κs²/2.
- Residents bear harm *h(s) = h₀ + h₁s* per calendar construction day, where *h₁* captures night-work harm.
- Study and correction are as in §3: *Z₁ = (X − a·m₀)⁺*, cost γ and β days per dB. Correction is not compressible; §3.4 relaxes this.
- The developer's loss per day of delay is π ≤ *v*, as in §4; π is needed only because *s* is the developer's choice. The developer ignores *h*.

Developer: min over *s* of *W·[φ(s) + π/(1+s)]*. County: min over *m₀* of *c·m₀ + W·ψ(ŝ) + (γ + vβ)·E[Z₁]*, where ψ(s) = φ(s) + (v + h₀ + h₁s)/(1+s) and ŝ = min{s\*, s_max}.

### 3.2 Results (proved under the stated assumptions)

**Lemma 1 (compression does not respond to the package).** Because *W* multiplies the developer's objective, s\* solves φ'(s)(1+s)² = π, independently of *m₀* and *d*. *Proof:* *W > 0* factors out. ∎

**Lemma 2 (ψ is single-troughed).** Let *A = v + h₀ − h₁*. Then ψ'(s) = φ'(s) − A/(1+s)². If *A > 0*, ψ'' = φ'' + 2A/(1+s)³ > 0, so ψ is convex with minimiser s° solving φ'(s)(1+s)² = A. If *A ≤ 0*, ψ' > 0 on (0, s̄], so s° = 0. In both cases ψ is decreasing on [0, s°] and increasing on [s°, s̄]. ∎

**Corollary (who over-compresses).** s\* > s° if and only if π > A, that is, *h₁ > (v − π) + h₀*. Night harm must outweigh the community's own delay loss, which the developer also ignores. Otherwise the developer *under*-compresses and the cap is slack.

**Proposition 1 (package rule).** Require the package if and only if (γ + vβ)·E[min{X, a}] ≥ c + d·ψ(ŝ). *Proof:* subtract the two branches; the *D₀·ψ(ŝ)* term is common because ŝ does not depend on *m₀* (Lemma 1). ∎

This is §3's rule (eq. `binary-rule`) with *v* replaced by ψ(ŝ). It answers the three questions:

- **(a) Complements or substitutes.** Order the cap by strictness, so a lower *s_max* is stricter. On the binding region [s°, s\*], tightening lowers ψ(ŝ), so it makes the package more attractive: the two are **complements**. Below s°, tightening raises ψ, so they are **substitutes**. Above s\* the cap is slack and there is no interaction. The sign is set entirely by Lemma 2.
- **(b) Reversal.** Yes, a stricter cap can make the county require *less* mitigation, but only when the cap is already stricter than the socially optimal compression (s_max < s°). In that region a tighter cap raises the effective cost of each package day.
- **(c) Is it Kelley plus Pigou?** Yes. The developer's problem is a one-activity crashing curve (Kelley 1961; Fulkerson 1961). The cap is a second-best quantity instrument on an input with external cost. The package decision sees the cap only through the scalar ψ(ŝ), the reparameterization already recorded by Tracks A and B, now with a cap-dependent price per day. A referee would recognise all of this as standard.

### 3.3 Toy instance (`/tmp/claude-0/-home-user-cba-modeling/a5a64679-1349-58ad-ac95-83c485f88d76/scratchpad/ch11/toy.py`)

Constructed numbers, not estimates. *D₀ = 500*, *d = 40*, *c = 50*, *X ~ U[0,10]* dB, *a = 5*, so E[min{X, a}] = 3.75. Further, γ = 20, β = 10, *v = 3*, π = 1, κ = 4, s̄ = 1. The package benefit is (γ + vβ)·3.75 = 187.5. Baseline check with no compression and no harm: *c + vd = 170 < 187.5*, so the package is required.

- **Case A (night work very harmful: h₀ = 0.3, h₁ = 6).** Here s\* = 0.180 and s° = 0. With no cap, ψ = 3.776, so *c + dψ = 201.0 > 187.5* and the county does **not** require the package (Δ = C₁ − C₀ = +13.5). At s_max = 0.10, Δ = +5.1, still not required. At s_max = 0.05, Δ = −0.16, so the package is required. At s_max = 0, Δ = −5.5, required. Here the stricter cap leads to *more* mitigation (complements).
- **Case B2 (night work mildly harmful: h₀ = 0.5, h₁ = 1).** Here s\* = 0.180 and s° = 0.345, so the developer under-compresses and every binding cap lies below s°. With no cap, Δ = −10.2 and the package is required. At s_max = 0.05, Δ = −2.1, still required. At s_max = 0, Δ = +2.5, not required. This is reversal (b): the stricter cap leads to *less* mitigation (substitutes).
- **Case C (Case A plus a fixed night-shift mobilisation cost F = 45.6).** Lemma 1 fails here. The developer compresses only if *W·[(π − φ(s\*) − π/(1+s\*))] ≥ F*, and the package pushes *W* from 500 to 540, across the threshold. With no cap, the package switches all 540 days to night work. Δ = +297.0, an implied cost of **10.9 per package day** against *v = 3*. At s_max = 0, Δ = −5.5 and the package is required. This is the only case where the interaction is not a reparameterization: the cost of the package now depends on the base workload *D₀*. It is a fixed-charge threshold, a standard non-convexity in discrete crashing, and it needs a mobilisation cost no source documents [H].

### 3.4 What does not survive scrutiny [H]

- **Compressible correction.** If correction days can also be compressed, *vβ* becomes *βψ(ŝ)* as well. Then the sign of the cap's effect turns on whether the package saves more days than it adds (βE[min{X, a}] versus *d*). That is §3.2's existing remark that "raising *v* favors weakly shorter expected completion time". Under the observed Loudoun timing, correction runs after the CO (decision log, first entry), so it does not delay opening, and this channel disappears.
- **Completion deadlines.** A binding contractual deadline (Cedar QTS 3.3) forces the package's *d* extra workdays to be absorbed by more compression; the deadline's shadow price then replaces ψ(ŝ) as the per-day cost of *d*, which is again a single price per day. A deadline (a contract floor on speed) facing an ordinance hour cap (a legislative ceiling) can make the two infeasible together. Whether that ever happens is an empirical question; the 30-month window and "Unavoidable Delays" tolling suggest the deadline is loose [H].
- **Parallel installation.** If barrier walls or quieter equipment are installed in parallel with the shell, *d ≈ 0* and the interaction vanishes (`02_track_A.md` §2).

---

## 4. Verdict: KILL

| Gate | Assessment |
|---|---|
| 1. Named decision maker, controllable decision | **Fails for the cap.** The cap is set by the Board or Council as general legislation, or by the State (COMAR), not in the agreement. Compression is a real developer choice, but no source in the repo documents it [H]. |
| 2. Consequential constraint | **Weak pass.** Hour rules bind real construction (Loudoun 7 a.m.–9 p.m.; De Soto 7 a.m.–10 p.m. plainly-audible; Chandler 5 a.m.–10 p.m. within 500 ft). There is no evidence they bind data-center schedules [U]. |
| 3. Failure mode or mathematical gap | **Fails.** Proposition 1 reduces the variant to §3 with *v → ψ(ŝ)*. The complement/substitute sign comes from a single-troughed function (Lemma 2). The one non-trivial case (C) is a standard fixed-charge threshold. |
| 4. One-week falsifiable check | **Passes**, and it has been run: the ordinance texts were read in four jurisdictions, and the grep of 36 texts found no negotiated hours. |
| 5. Distinctive CBA connection | **Fails.** There are no construction-hour clauses in 36 texts or 3,572 statements (Track A). Agreements expressly preserve ordinances (Cedar–Google 3.2(c); DeForest §2). |

**Strongest objection to the KILL.** Permits and exemptions under the ordinance are granted at the discretion of the same body that negotiates the deal. In De Soto that is the Governing Body under §8-605(d). Night-work relief could therefore be traded informally, outside the written agreement, and my source set cannot see that. Large campuses also need continuous concrete pours, which ordinances often accommodate. Finally, completion deadlines written into agreements (Cedar QTS 3.3) do create compression pressure, which a contract sets.

**What would change the verdict.**

1. A council minute or permit record granting a construction-noise permit or variance to a data-center developer as part of the same approval package.
2. A proffer, DRRA or development-agreement clause that sets construction hours. A web search of Virginia data-center proffers found none [U].
3. Complaint or enforcement records showing night construction at data-center sites under binding hour limits, together with evidence that upfront mitigation lengthens the build (*d* clearly above 0).

Even then, the model would still need a reason for compression to depend on the package, such as Case C's fixed mobilisation cost. Without one, the result stays Kelley plus Pigou.

**Recommendation.** Close D5's construction-harm branch. Record in the decision log that the reopen condition is now *stricter*: clauses alone are not enough; it also needs evidence of negotiated hour relief.
