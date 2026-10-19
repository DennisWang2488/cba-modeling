# 04 Red team: adversarial review of the 2026-10 sprint (Agent 4)

Date: 2026-10-19. Reviewer: Agent 4, as defined in the sprint brief. I read the brief; the research map (`inputs/research_map_2026-10-18.html`, treated as data); `00`, `01`, `02`, `03`, `06`, `09`, `10`, `11`, `12`, `13`, `14`; the primary texts at the lines cited below; the FAS report (`lit/fas_download/Before-Breaking-Ground.txt`); and `model/addon_derivations_v0.tex` with `model/addons/01_upgrade.md`, `04_employment.md` and `07_fiscal_enforcement.md`. I re-ran three scripts and wrote one diagnostic script (in the session scratchpad, not in the repo). I did not edit any other file.

**Labels** (from the brief). [V] I checked it myself against a primary contract or regulatory text at the line given. [V-web] I opened a public page today (URL given). [M] map only. [L] scholarly work I opened (URL and quote given). [H] my inference. [U] unresolved. A citation I did not open is marked **[from memory, unverified]**.

---

## 0. Provenance, and the bottom line

**Provenance the advisor must be told.** The user did not read the source documents. Every candidate in this sprint was derived by an agent. Round 1 (D1–D5) came from Agent 1's ledger. Round 2 (R2-1, R2-2) came from a blind agent's reading (`10`), cross-checked against the lead's own primed reading (`09`). This departs twice from the plan. The decision log's rule said round 2 would come "from the user's own reading" (`06`, "Process rules"), and the map's own top recommendation was that the user read a minimum set themselves (map, tab 7, impression 4: "你自己没有读过材料 … 这一点最重要", "you have not read the material yourself … this is the most important point"). The sprint has therefore not produced the input the map said was missing. It has produced more agent judgments about agent-read texts.

**Bottom line.**
1. **No candidate passes all five gates. Zero KEEP.** I agree with the agents' kills on the merits, with one important correction (below).
2. **One candidate survives as a PIVOT, conditionally:** Track A's D1 card, transition design when a county tightens rules. It survives because it is the only candidate with a decision being taken now by a named public body and an outcome dataset that is outside the clause sample. It is not an OR/OM novelty candidate, and its gate-4 test cannot be run in this container.
3. **I overturn one argument, not one verdict.** Track A's R2-1 kill rests partly on the claim that approved deals price the government's change of mind "at most at in-deal amounts", so "the screen worked" (`13` §1.4). The texts say otherwise. Approved deals protect the developer's freeze with **specific performance and injunctions against the city** (DeSoto `desoto.txt:792-797`; DeKalb `dekalb_vector.txt:641-642`; El Paso waives immunity "to enforce specific performance", `elpaso_380.txt:1068-1073`) [V]. That is a property rule, not a low price. Meanwhile the city may not obtain specific performance of construction (DeSoto `:776-777`; Piqua `piqua.txt:787-789`) [V]. R2-1 still dies on gate 3 (property versus liability rules is standard [H]), but the "no failure mode, the screen worked" reasoning is wrong, and the asymmetry it overlooked is the sprint's best descriptive finding (§6.3).
4. **Scripts reproduce** (§3.1). One surviving numerical claim, C5 in `14`, is weaker than stated: only 14% of the 17,160 "confirming" cases have an interior peak; the rest are constant or monotone and satisfy the test trivially.
5. **Quotations hold.** I checked 25 quoted passages and all matched (§3.2). The errors in the sprint are interpretive, not textual.

---

## 1. Verdict table (ranked, best first)

Gates: G1 decision maker and decision; G2 consequential constraint; G3 failure mode or surviving mathematical gap; G4 one-week falsifiable check; G5 distinctive CBA link.

| Rank | Candidate | Verdict | Strongest objection | Gates failed | What would change the verdict |
|---|---|---|---|---|---|
| 1 | **Track A D1 card**: transition design when tightening rules (`02` §1) | **PIVOT** (conditional survivor) | The mechanism is textbook. Announcement accelerates irreversible development (Jou–Lee; the NY DOS guide says moratoria "prevent rush to development" [from `02`; not re-opened by me]). Its CBA hook is one **draft** clause (Lancaster 12.2). The "rush" is [M] (phase-0 notes, about 16 filings). The LOLA extracts are on the user's machine, and the public endpoint returned 404 (`02`). | G3 weak (empirical only); G4 not runnable here; G5 weak | **Up:** Test A in `02` shows induced entry rather than acceleration (fewer than 75% of window filings have a pre-signal record), **and** at least one *adopted* freeze DA is dated inside a pending-rule window. **Down to KILL:** Test A shows acceleration, or no adopted freeze is dated against pending legislation |
| 2 | **D4 / R2-2 fragment**: DeSoto water-shortage priority (Exh. H.E(1)) | **PIVOT to descriptive**; not a model candidate | One approved document. Quantities are redacted. The "override of the city's own ordinance" (`13` §2.2) is overstated: De Soto Code §15-505 lets the governing body restrict classes "wholly or in part" and ration "based on any reasonable formula" [V-web, below]. So the contract pre-commits discretion the ordinance leaves open; it does not breach the ordinance. Theory is Chao–Wilson | G2 unknown; G3; G4 (data) | A public quantity (Kansas DWR application, will-serve letter) showing the priority binds in a plausible drought, **plus** a second approved agreement with a priority clause |
| 3 | **R2-1**: pricing the government's change of mind (`12`) | **KILL** as a model; **salvage** the remedy asymmetry as data | Shemberg (2008) contains a nearly verbatim freeze-plus-opt-in clause (re-checked, §2.1). Property versus liability protection of entitlements is standard (Calabresi & Melamed 1972 [from memory, unverified]). The only liability-rule pricing (Frederick 8.2/9.4) is in a rejected proposal | G3 | A proposition in which the *combination* of property-rule protection of the public promise and option-like private obligations reverses a standard limited-commitment result. I see none [H] |
| 4 | **D2**: annual appropriation, revocable abatement, set-off (Cedar QTS 6.3(d)/6.8(d)) | **KILL** | Already derived as add-on II.7 and judged standard (Babich–Tang; Thomas–Worrall). I re-checked Babich–Tang (§5) and agree. FAS already makes the prescription (`Before-Breaking-Ground.txt:1528-1529`, per `02`). Non-appropriation has never been observed invoked (`01` E.10) | G3 | One observed non-appropriation or clawback, plus abatement values for at least three approved projects (`02` reopen condition) |
| 5 | **B1/C3**: county sells freezes ahead of its own rule (`03` §2) | **KILL** | Prop. 1 is convexity preservation (I re-derived it; correct, standard). C3 compares the optimum with a rule that ignores both the fixed cost and price endogeneity, so "optimal sells fewer" says little beyond Kahn-type piecemeal erosion [H]. No county in the files signs a *sequence* of freezes ahead of a rule. The only verbatim freeze-for-benefits exchange is in rejected Frederick (recital 12) | G1 (sequence not observed); G3 | A proof of C3 against a *reasonable* myopic benchmark (one that prices with the correct Q), and an adopted county with two or more freeze DAs signed during one pending rulemaking |
| 6 | **K1**: Frederick 9.4 budgeted override against a refund cliff (`14` §3) | **KILL** | It models a clause that never came into force. The C4 refutation is exactly what a fixed-charge penalty predicts, and C5 is mostly vacuous (§3.1) | G1, G3 | An approved agreement with a refund triggered by cumulative duration, and a proof of C5 with a non-trivial peak |
| 7 | **D1** (ledger version, `01` D) | **Merged** into rank 1 | As rank 1 | As rank 1 | As rank 1 |
| 8 | **R2-2 as posed**: guaranteeing what one does not control | **KILL** | The premise is contradicted at the line. DeSoto: service "beyond Phase I is therefore contingent on DWR approval" and the City "will work diligently" (`desoto.txt:1744-1748`) [V]. Frederick: "nothing in this Section 6.3 shall be construed to guarantee an uninterrupted supply" (`frederick_cba_fas.txt:924-926`) [V]. The only true "guarantee" (Frederick `:392-394`, State Rural Legacy deadline) is in the rejected document | G3 (no failure mode), G1 weak | An approved document where a public party bears third-party approval risk |
| 9 | **D3**: developer phasing and exit | **KILL** | The decision maker is the developer, whose costs we cannot see. Staged real options are standard. The $18M cap "binding after 3 phases" is arithmetic (I reproduced `cedar_cap.py`) | G1 (data), G3 | Phase-by-phase CO dates for one project, compared with payment triggers |
| 10 | **D5**: post-CO noise remediation (baseline) | **KILL** | GRAVEYARD A1–A4. The timing correction (remediation *after* the CO, `loudoun_crossmill.txt:577-580`, [V]) is a real fact, but `requirement_game_v0` Extension 1 already covers it | G3 | Repeated-test or enforcement records showing the single post-CO study fails |
| 11 | **Construction-period harm** (`11`) | **KILL** (agree) | Hours are set by general ordinance or state rule. No agreement negotiates them. The model is Kelley crashing plus a Pigouvian cap. Caveat: two of the five codes read were 2016 copies (`11` §1.1) | G1, G3, G5 | A permit or variance for construction noise granted inside a data-center approval package |

**Recommended survivors (max two): one.** Rank 1 as a PIVOT, explicitly as an empirical measurement plus a standard transition model, with the venue risk stated. I do **not** recommend rank 2 as a research problem. It is a descriptive item for an applied paper. Recommending zero would also be defensible. I keep rank 1 only because it is the one place where a falsifiable outcome test exists outside the promise-only clause data.

**Scores for the survivor (1–5).** Decision importance 4 (a live decision by the Loudoun Board, Sept–Oct 2026, [V-web per `02`; not re-opened by me]). Evidentiary support 2 (one county; the rush is [M]; the CBA hook is one draft). Originality **unverified** (lean 1–2). Feasibility 3 (the data are public, but neither the extracts nor the endpoint are reachable here). Fit with optimization skills 2.

---

## 2. Re-checking the kills against the cited prior art

### 2.1 R2-1 versus Shemberg (2008): the reduction is real; part of the supporting argument is not

I opened https://documents1.worldbank.org/curated/en/502401468157193496/pdf/452340WP0Box331ation1Paper01PUBLIC1.pdf and extracted its text [L].
- The definition: "Freezing clauses 'freeze' the law of the host state with respect to the investment project over the life of the project." Economic-equilibrium clauses "require that the investor comply with new laws but also require that the investor be compensated for the cost of complying with them (compensation taking such forms as adjusted tariffs, extension of the concession, tax reductions…)".
- The quoted extractive contract: future modifications "shall not apply to the CONCESSIONAIRE and its Associates without their prior written consent, but the CONCESSIONAIRE and its Associates may at any time elect to be governed by the legal and regulatory provisions resulting from changes". Then: "this Agreement shall govern."
- Compare DeSoto 5.9: "the Developer may, in its sole discretion, give the City written notice of its election to have any subsequent change in the Applicable Rules applied … In the event of any conflict … the provisions of this Agreement shall" control (`desoto.txt:400-405`) [V].

**Judgment.** The match is real, and Track A did not overstate it. DeSoto 3.2(b) ("reduce or rebate other fees, taxes … so that Developer's cost of operation would be the same", `desoto.txt:200-203` [V]) is an economic-equilibrium clause in Shemberg's sense.

**What was waved away too quickly.** Shemberg is a *legal typology*. It kills novelty of the clause *type*, not of any *result* about it. Its footnote 13 is directly relevant: "In many countries domestic law will not allow the sovereign to promise not to legislate in the future", and lawyers "no longer use freezing clauses" partly for that reason [L]. U.S. municipal freezes face the same reserved-powers problem (DeForest: "the Village cannot surrender its governmental authority by contract", `deforest.txt:671-674` [V via `01`]; withdrawn document). So the clause-specific question Track A did not ask is **enforceability**: the approved deals pair a freeze with specific performance (DeSoto `:796`; El Paso `:1068-1073` [V]). Frederick, constrained by Md. Land Use §7-304(b) [V-web weak, per `13`], instead "fixes the consequences" (`frederick_cba_fas.txt:1065-1091` [V]).

Track A read the consequential-damages waivers as evidence that approved deals price change of mind cheaply. That inference fails twice:
- **A waiver of consequential damages says nothing about injunctive relief.** DeSoto waives consequential damages against the City *and* grants the Developer specific performance in the same paragraph (`desoto.txt:792-805`) [V].
- **The waivers are not independent observations.** DeKalb 10.2, Beaver Dam, Piqua X.2 and El Paso 6.11 share the text "Except in the case of gross negligence, bad faith or willful misconduct" (`dekalb_vector.txt:643-646`; `beaverdam.txt:556-558`; `piqua.txt:790-792`; `elpaso_380.txt:916-919`) [V]. That is the same template family as the moratorium block (`01` A5). Seven documents are about four drafting lineages.

**Verdict on the kill.** It stands on G3, because I can state no result that the property-rule/option asymmetry delivers beyond standard hold-up and limited commitment [H]. But "no failure mode, the screen worked" should be struck from anything sent to the advisor. The Frederick rejection is also not clean evidence of screening. The developer's lawsuit alleges the Executive "unlawfully suspended a data center zoning ordinance for political gain", and she said "I will never sign an agreement that undermines our ability to protect our community and hold data centers accountable" (https://technical.ly/civics/quantum-maryland-sues-frederick-county-data-center-freeze/) [V-web]. That page does not give the 2026-09-14 date [U for the exact date].

### 2.2 R2-2 / D4 versus Chao–Wilson (1987): the reduction holds for the mathematics; the description was inflated

I opened https://ideas.repec.org/a/aea/aecrev/v77y1987i5p899-916.html [L]: "Priority service offers a menu of contingent contracts for distribution of scarce supplies." And: "Prices inducing customers' efficient self-selection are expectations of spot prices for comparable service."

The DeSoto clause differs from Chao–Wilson in three ways: no menu, no price, and incidence on non-parties. Track A said this itself (`13` §2.3, §4). Those differences make the clause *worse* than Chao–Wilson's benchmark. They do not make the mathematics harder: two classes, one bilateral grant and a flow floor is a trivial rationing problem [H]. So the reduction is real for Track B.

What I add is a correction to the descriptive claim that the clause "overrides the City's own general water-shortage ordinance" (`13` §0, §2.2). I opened https://desotokansas.citycode.net/chapter-15-utilities/article-05-water-conservation/ ("Current through Ordinance No. 2696, adopted August 20, 2026") [V-web]:
- §15-502(d) defines Class 1 as "Water used for outdoor watering … lawns" and Class 2 as "any commercial or industrial, including agricultural, purposes".
- §15-505(b) allows "Restrictions on the uses of water in one or more classes of water use, wholly or in part"; §15-505(d) allows rationing on "any reasonable formula".

So:
- (a) Ranking residents' lawn irrigation below the project, the blind reader's "most surprising" finding (`10` §2.1), is consistent with the ordinance's own class structure, in which outdoor watering is a separate, restrictable class.
- (b) The genuine contract content is narrower: priority over *other* commercial, industrial and agricultural users, a flow floor at Appendix 1 capacities, and a covenant binding *future* reclassification. "If the City enacts or amends any water shortage ordinances and such ordinances create classifications of water users, then … only residential users, public buildings and services, and health care facilities shall take precedence" (`desoto.txt:1821-1824`) [V].

Point (b) is a freeze on the City's future rationing ordinance. That is D1/R2-1 again, on a physical resource. The kill holds. The descriptive item survives in narrower form.

### 2.3 B1 versus convexity preservation and the knapsack: the reductions are real; C3's benchmark is soft

- **Proposition 1.** I re-derived it. $V_t(n)=f(n)+\varphi(Df(n))$ with $\varphi(x)=\mathbb E\max\{r,x\}$, and $DV_t(n)=\psi(Df(n))+\varphi(Df(n+1))$, where $\psi(x)=-\mathbb E(r-x)^+$. Both terms are non-decreasing when $f$ is convex, so the induction is correct.
- **Is it standard?** It is the familiar propagation of curvature in sequential selection. I opened https://ideas.repec.org/a/inm/ormnsc/v42y1996i12p1706-1718.html [L]: "The optimal decision rules are derived and are shown to exhibit surprising behavior in some cases", and "if the distribution of the weights is concave, then the decision rules behave according to intuition." The curvature-drives-monotonicity point is exactly the knapsack literature's. **Standard, as Track B said.**
- **The deterministic-K reduction.** `03` §2.5 says that with deterministic $K$, regime X is "exactly" online cardinality-constrained selection. It is close but not exact: each sale while the rule is alive also costs $a$, so the reward per item is $r-a$ under a cap, plus an abandon option. This is a small inaccuracy and does not change the verdict.
- **C3.** The comparator $\pi^P$ ("sign iff $c_t\ge a$") ignores both the fixed cost $\tilde K$ and the fact that the price is $c\,Q$. That $\pi^*$ beats it, and sells fewer freezes, is close to guaranteed by construction. That it can fall below never-signing is Kahn's tyranny of small decisions. A fairer test would use a myopic county that compares $c\,Q_{t+1}(n+1)$ with its one-step loss in $W$. That test was not run [U].
- **Nearby prior art Track B did not name.** Laffont & Tirole (1996, *J. Public Econ.* 62) study a regulator whose later permit issuance expropriates value it sold earlier [search summary only; **from memory, unverified**]. A forward-citation check from there is the obvious next step if anyone revives B1.

**Verdict: KILL stands.** No kill in this group was wrong.

### 2.4 K1: C4's refutation is correct, and C5 is thinner than it looks

I verified the C4 counterexample by hand (§3.1). For C5 see §3.1: the "17,160 of 17,160" is dominated by trivially unimodal sequences. **KILL stands.**

---

## 3. Numbers and quotations

### 3.1 Scripts re-run (`python3 -I`, from each script's own directory)

- **`scripts_trackB/freeze_policy.py`** (3 s). Output matches `03`.
  - Headline instance (U[0,10], Beta(5,2), a=0.5): $V^{\pi^*}=6.046$, $V^{\pi^P}=2.135$, $V^{never}=5.000$; adoption 0.63/0.11; freezes 7.39/17.83. `03` says 6.05 / 2.14 / 5.00, 0.63/0.11, 7.4/17.8.
  - C3 inequalities hold in 54 of 54 cells. $V^{\pi^P}<V^{never}$ in 17 of 54. Freezes are strictly fewer in 35 of the 36 cells with $a<1$ (the tie is U[0,4]/Beta(2,5)/0.5).
  - **Minor discrepancy:** the adoption probability prints *equal* at two decimals in four further cells (Exp3, LogN, N(5,1), N(3,2), each with Beta(2,5) and a=0.5). So "strict in 35 of 36" holds for freezes but cannot be confirmed for adoption probability at the printed precision.
- **`scripts_trackB_r2/r2_c4_tiny.py`.** It returns $(T,L,R,g_m,p_h)=(3,1,\tfrac12,\tfrac14,\tfrac12)$, $EV_2(\cdot,0)=17/16$, $EV_2(\cdot,1)=3/4$ and $W_2=17/16$. At $t=1$, $g=\tfrac14$: crossing $13/16$ beats staying $12/16$, while imposing with a free day ($16/16$) loses to waiting ($17/16$). This matches `14` exactly. I checked the arithmetic by hand.
- **`scripts_trackB_r2/r2_c5_unimodal.py`** (18 s). Matches `14`: 17,160 pairs with 0 non-unimodal (i.i.d./low persistence); 779 of 67,680 non-unimodal (persistent).
  - **New diagnostic** (`scratchpad/rt/c5_strength.py`, same solver and grid). Of the 17,160 pairs, **5,975 are constant** in $A$, **8,746 are monotone**, and only **2,439 (14%)** have an interior peak. The unimodality test accepts constant and monotone sequences, so most of the "confirmation" is vacuous. C5's real evidence base is those 2,439 cases on a 61-point grid.
- **`scripts_trackB/cedar_cap.py`.** Matches the `03` table (2-year gaps: 3.18, 2.73, 2.34, 0.75, 0.33, 0.13, 0.03). It also contradicts `10` row 12 and `12` ("phases 4–7 pay no community money"). Later phases *do* pay: they accelerate payments toward the $18M aggregate, so their marginal PV is positive. Only the nominal total is capped.

### 3.2 Quotation spot-check (25 passages; all match the text at the cited lines)

| # | Source:lines | Claim checked (document) | Result |
|---|---|---|---|
| 1 | `desoto.txt:1812-1826` | first priority; residential, public, health care ahead; lawn irrigation excluded (`01`, `10`, `13`) | match; lines 1821-1824 (future-ordinance covenant) not cited by anyone |
| 2 | `desoto.txt:398-405` | developer opt-in (`01`, `13`) | match |
| 3 | `desoto.txt:198-204` | IRB make-whole (`01`, `10`) | match |
| 4 | `desoto.txt:1741-1748` | DWR contingency, "work diligently" (`13`, `14`) | match |
| 5 | `desoto.txt:792-806` | no consequential damages; developer gets specific performance; exit at will (`13`) | match; the specific-performance grant is not mentioned by `13` |
| 6 | `desoto.txt:762-780` | city cannot get specific performance of construction or lost tax revenues (`09` S7) | match |
| 7 | `frederick_cba_fas.txt:86-99` | recital 12, ~$100M "in exchange for … refrain from changing the County Zoning Laws" (`09`, `13`) | match |
| 8 | `frederick_cba_fas.txt:1210-1216` | 9.4 refund, "caused by the County", 90 days aggregate (`01`, `14`) | match |
| 9 | `frederick_cba_fas.txt:1056-1064` | 8.2 actual and consequential damages, market value (`10`, `13`) | match |
| 10 | `frederick_cba_fas.txt:922-927` | no guarantee of uninterrupted supply (`13`) | match |
| 11 | `frederick_cba_fas.txt:390-395` | State failure "shall constitute a de facto moratorium" (`10`, `12`) | match |
| 12 | `frederick_cba_fas.txt:1036-1045` | County's remedy is specific performance or injunction | match (not cited by agents; used in §2.1) |
| 13 | `cedar_qts_full.txt:1241-1247` | 6.8(d) withholding up to unpaid rebate (`01`, `14`) | match [OCR] |
| 14 | `cedar_qts_full.txt:1263-1278` | CBF $300k, $6M per phase, $18M aggregate, 8% prepay, Company input (`01`, `10`) | match [OCR; the "$6M" line has lost its subject] |
| 15 | `cedar_qts_full.txt:1456-1458` | "no damages shall be deemed to accrue" (`13`) | match |
| 16 | `cedar_qts_full.txt:1529-1533` | 11.16 mutual consequential waiver (`13`) | match |
| 17 | `cedar_qts_resolution.txt:57-67` | $18M aggregate; 70% increment; $1B aggregate cap (`10`) | match |
| 18 | `dekalb_vector.txt:448-457` | 5.6 moratoria clause with narrow exception (`01`) | match [OCR] |
| 19 | `dekalb_vector.txt:641-647` | damages or specific performance; 10.2 waiver (`13`) | match [OCR] |
| 20 | `elpaso_380.txt:1154-1164` vs `piqua.txt:350-357` | El Paso 14.9 = Piqua V.4 (`01` A5) | match, word for word apart from OCR numbering |
| 21 | `elpaso_380.txt:912-920` | 6.11 waiver (`13` cites only the heading) | match; same template text as DeKalb |
| 22 | `festus_combined.txt:826-832` | consequential damages include "lost tax revenue" (`13`) | match [OCR] |
| 23 | `beaverdam.txt:552-558`; `piqua.txt:786-792` | mutual waivers; Piqua company exempt from specific performance to construct (`13`) | match |
| 24 | `loudoun_crossmill.txt:575-581` | post-construction study "within 6 months after the issuance of each certificate of occupancy" (`01`, `06`) | match |
| 25 | `lancaster.txt:850-861` | signed "prior to" scheduling hearings; 2-year window for Hub West (`01`, `02`, `03`) | match (draft) |

**No fabricated quotation found.** The errors are interpretive:
- the "override" claim (§2.2);
- "the screen worked" (§2.1);
- "phases 4–7 pay nothing" (§3.1);
- the blind reader's $18M against $1B comparison, which compares a cap with a cap (`10` row 1). `01` A4.2 had already flagged this, but `12` repeated the framing.

---

## 4. Status and sampling flags

**Prevalence-like claims from the 24-document sample**
1. Map, "最奇怪的几件事" ("the strangest things") box: "21 个项目中至少 10 个冻结未来规则" ("at least 10 of 21 projects freeze future rules"). The count includes Frederick (rejected), DeForest (withdrawn, and it *reserves* authority), Lancaster (draft) and Port Washington (acknowledgement only). `01` B1 gives a strict count of 6 and says "Not a prevalence". The map version must not reach the advisor.
2. Map: "38 个议题×项目组合中只有 12 个有重复核验" ("only 12 of 38 issue × project pairs have repeated verification") and "3,208 条没有写任何核验方式" ("3,208 statements specify no verification at all"). The denominators include drafts and 731 constitutive rows (`01` B2).
3. Map: "10 个按年付款的项目里，7 个…以减税为前提" ("of 10 annual-payment projects, 7 … are conditional on tax abatements"). Three of the 7 are tax substitutes by definition, and the 10 include withdrawn DeForest and unsigned Liberty and Wallingford (`01` B3). Strict count: 2.
4. Map: "三个县的暂停令条款几乎一样，像是开发商一方的模板" ("the moratorium clauses of three counties are nearly identical, like a developer-side template"). Wrong on three counts: there are four documents, they are cities, and Beaver Dam's exhibit was drafted by the *City's* counsel (`01` A5).
5. Map: "社区付款约占所述投资的 0.01% 到 6%" ("community payments are about 0.01% to 6% of stated investment") [M]. Not re-verified by anyone. It mixes caps and nominal amounts.
6. `01` A6: a no-third-party-beneficiary clause was "found in 16 coded projects". The list includes DeForest, Frederick, Hermantown, Lancaster, Liberty and Wallingford. Status is stated per item, but the number will be read as prevalence.
7. `13` §1.4: "every approved or signed agreement I checked waives consequential damages". It counts Piqua (signature unverified) and Beaver Dam (Company acknowledgement blank, `01` A1.2) as approved or signed. The seven documents are about four lineages (§2.1). It disclaims prevalence, then draws a population-style conclusion ("the screen worked").
8. `13` §2.2: "the strength of the priority may track the size of the cooling load". Two documents, one an unsigned draft (Hermantown).
9. `14` §1: "three documents price the public side's change of mind with three different shapes" (linear, capped, step). The step shape exists only in a rejected proposal.
10. `11` "4 of 5 jurisdictions" regulate construction by ordinance. This is about codes, not the sample, so it is acceptable, but two of the copies date from 2016.

**Rejected, withdrawn or unsigned documents used as evidence of practice**
1. `06`, first entry: "Wallingford (40 days after the CO) and Frye (annual studies …) have the same timing", offered as support for making no-gate timing "the observed" baseline. Wallingford is unsigned; Frye's status conflicts between the registry and the notes (`01` B2) [U].
2. `02` §1 lists Frederick 8.3 among the county's "legal exposure", in a card about practice. It is labelled as a rejected proposal, but it serves as one of the constraints the card optimizes against.
3. `10` §2.2–2.3 treats Frederick as one of "three deals" that "sell, respectively, tax revenue, utility capacity, and zoning discretion". The blind reader did not know the status. `12` inherited the framing for R2-1 and R2-2 ("In all three documents the local government guarantees…").
4. `09` bottom line 3 and `10` §2.3: "money flows the opposite way in the approved and the rejected documents". This compares two approved documents with one rejected one. With n=1 on one side, it is a scenario, not a contrast.
5. `14`, K1 entirely: Track B states this itself (G1 weak).
6. `01` C, "residents act only through litigation (Festus, Middlesex)". Middlesex is an unsigned copy in litigation [M].

**Label inflation**
1. `12` labels the Frederick rejection "[V-web, news; see 06]", and `13` repeats "[V-web per 06]". But `06` says the news items were "not yet opened at full text; based on search summaries". I opened one article (technical.ly, §2.1). It confirms the rejection, the reason and the July 2027 extension, but **not the date 2026-09-14** [U].
2. `00` §1 says the model files (`addon_derivations_v0.tex`, `addons/`, `ext_drafts/` and others) are "not in this container". They are present now (timestamped 19:30 today). `00` is stale, and its claim that Agent 4 "can check the 17 add-ons only against the one-line summaries" no longer holds.

---

## 5. The 17 add-ons: spot-check of four

I did not review all 17. I checked four: one from Part I and three from Part II.

1. **Part I, row 2: an outcome payment $p=b\beta$ restores first-best effort.** The derivation is the standard device of making the agent pay the externality it ignores. The community's delay loss per dB is $b\beta$, so charging exactly that aligns incentives. Classic source: Pigouvian or residual-claimant logic [from memory, unverified]. **"Standard" is fair.** The one non-standard-looking result of the October 14 note (the reversal) survives only with capped payments. The map says so itself.
2. **II.4: long-term employment commitments.** I re-computed the congruity fraction. With $n=T-1$ training dates and job-year weights $1,\dots,n$, $\cos^2\varphi=3T/(2(2T-1))$ (T=2: 1.0; T=10: 0.789; T=100: 0.754), which matches the file. The closest classic result is Baker's distortion/congruity measure. I opened https://ideas.repec.org/a/uwp/jhriss/v37y2002i4p728-751.html [L]: "Performance measurement is an essential part of the design of any incentive system." The deadline-gaming half is Courty & Marschke (2004), whose IDEAS abstract Track B quoted (`03` §4). **"Standard" is fair, even generous to the add-on.** Courty–Marschke studies job-training standards measured at a termination date, the same object.
3. **II.7: enforcement set by the fiscal stake.** The result that "bite equals the net remaining subsidy $D=R_1-P_1$" is the hostage logic of deferred payment. I opened https://ideas.repec.org/a/inm/ormsom/v14y2012i2p301-314.html [L]: "We show that the inspection mechanism cannot completely deter the suppliers from product adulteration," whereas "the deferred payment mechanism can." **"Standard mechanism" is fair.** One feature is specific: termination leaves the asset operating and taxable (`addon_derivations_v0.tex:211`), unlike PPP models where termination ends the service. That is the data-center-specific observation worth keeping, and it is exactly the property-rule/option asymmetry of §2.1.
4. **II.1: multistage upgrading.** Result 2's margin $s_j^*=\mu\ln(\delta h_j/\kappa_1)_+$ for exponential load growth is the newsvendor critical fractile: the marginal cost of extra margin now, $\kappa_1$, equals $\delta h_j\Pr(L>s)$. I verified the algebra. The classic cites in the file are all "from memory, unverified". I tried to open Van Mieghem (2003, MSOM) and got 403/404, so the citation remains **[from memory, unverified]**. **"Standard" is fair** for results 1–2. "Close to standard" for the fixed-charge top-up is reasonable.

**Overall.** In the four I checked, "standard" is a fair label, and in two it is generous to the add-on. But the map's premise also holds: most of these verdicts rest on memory citations (the map says only Babich–Tang and Xu–Zhao–Petruzzi were read in full). The novelty verdicts are sound in my spot-check. The citation trail is not yet advisor-grade.

---

## 6. The meta-question

### 6.1 Why every candidate mapped to known theory

I think it is mostly a fact about **the question being asked and the search method**. The data contribute in a specific way: they contain promises, not outcomes. In the order the evidence struck me:

- **The question.** Every candidate was converted into a normative single-decision-maker optimization: what should the county sign, or what policy is optimal. Round 2's R2-1 was posed as a *positive* question ("how do these agreements price a local government's own future change of mind", `10` §3). Track B turned it back into a county DP (K1, `14` §3.1). Track A asked whether each feature "changes any result" (`13` §1.3). Once the question has the form "optimal X under Y", the answer is a known result indexed by Y. The map diagnosed exactly this ("问题的形式决定了答案的形式", "the form of the question determines the form of the answer", tab 6), and the sprint repeated it.
- **The method.** The gates and the default rule ("the default verdict is 'standard' or 'unverified'", `06`) ask whether a *known framework exists* near the clause, not whether a *known result answers the question the clause raises*. At the level of frameworks (limited commitment, real options, priority service, swing options), almost any contract clause has a neighbour. Shemberg is a typology; Chao–Wilson covers menus, not bilateral unpriced grants. The searches were web abstracts only, as every agent concedes. An abstract-level search is biased toward finding a neighbour and against finding a gap.
- **The data.** The clauses are lawyer-drafted instruments, often from templates: the four-city moratorium block, the identical waiver text, and the Shemberg-identical opt-in. It is unsurprising that each clause *type* has a literature. More important, gate 3 asks for "a demonstrable failure mode for an existing practice". That is **structurally unsatisfiable** with this dataset, because nothing in it records a clause being invoked (`01` E.10). Without outcomes there is no observable failure, so only a mathematical gap can pass gate 3, and clause shapes rarely generate one.

**What would change my mind.** A blind theorist, given only the clause list and no instruction to map to prior art, proposes a structure the agents did not name. Or an outcome dataset (permits, invocations) shows a failure.

### 6.2 The map's alternative: an applied paper without a non-standard mechanism

The map's "我可能错在哪里" ("where I may be wrong") box argues that an applied paper (exclusive dataset, clean standard model, design conclusions) "未必走不通" ("is not necessarily a dead end"). I think that is right as a possibility. It is also the only route this sprint leaves open. But the FAS report is closer competition than the map allows:
- FAS already reports consequential-damages waivers and recommends that "Municipalities drafting CBAs could consider including language allowing special or consequential damages" (`Before-Breaking-Ground.txt:1473-1474`) [V].
- FAS documents remedies in "9 of the 10 jurisdictions" (`:1268`).

An applied paper must therefore rest on what FAS does *not* cover. A grep of the FAS text finds no discussion of freeze clauses beyond Frederick (`:939`), nothing on opt-in, specific performance or water priority, and DeSoto is not among its ten [V].

**The single best support** is the **asymmetry of commitment** (§6.3), paired with the standard limited-commitment model already derived in II.7. The model says the public side's only post-opening lever is the revocable fiscal stake. The data say the public side has *also* sold its regulatory lever, enforceably, while the private side keeps options. The design conclusions follow from the standard model, and they are specific to this setting:
- symmetric or limited freezes (OECD-style, per Shemberg);
- a health-and-safety carve-out with a fixed price instead of an injunction (the Maryland §7-304(b) form);
- no community money that nets against public money.

This is an application, and should be called one.

### 6.3 The strongest descriptive finding

Ranked against the four suggested:
- **Consequential-damages waivers** are verified in seven documents. They are four drafting lineages, and FAS has already reported them. Not ours.
- **Water-priority override** is one approved document, and "override" is overstated (§2.2).
- **Direction of money flows** rests on two approved documents against one rejected, and the magnitudes are caps (`01` A4.2).
- **Freezes with developer opt-in** is the sharpest single clause (DeSoto 5.9), but it is one document.

**My pick** combines the last with what the agents missed:

> In approved or adopted agreements, the public side commits *successor* governing bodies to rule freezes that the developer can enforce by specific performance (DeSoto 5.9 with `:796`; DeKalb 5.6 with 10.1 `:641-642`; El Paso 14.2/14.9 with its immunity waiver "to enforce specific performance", `:1068-1073`). In the same documents, the developer's obligations are options: no specific performance of construction (DeSoto `:776-777`; Piqua `:787-789`), exit at will (DeSoto `:805-806`; Cedar QTS 10.6–10.7), and, where there is community money, it is netted against public money (Cedar QTS 6.8(d)) [V for each line].

It holds without any model. It is verifiable line by line. It is not in FAS as far as I could find. It is stated as **existence in specific documents, not prevalence**.

**Strongest reason it could be wrong.** Courts may not enforce specific performance against a legislative act (reserved powers). If so, the asymmetry is on paper only. The data cannot rule this out [U]. A one-day legal-research check, case law per state on enforcing development-agreement freezes, would settle it.

---

## 7. What the advisor should be asked to decide (three questions)

1. **Standard of contribution.** Will you accept an applied paper whose mechanism is standard (limited commitment and hold-up), provided the contribution is a verified, clause-level finding that FAS does not have: one-sided, successor-binding public commitments enforceable by injunction against option-like private obligations? Or must the mechanism itself be non-standard? If the latter, this sprint's honest answer is that nothing found qualifies.
2. **Outcome data versus clause data.** The clause data contain only promises; no clause has been observed invoked. Gate 3's "failure of practice" therefore cannot be met from them. Should the next week go to one outcome dataset, the Loudoun permit records for the 2024–25 transition window (the surviving D1 pivot), even though that pulls the work toward urban and public economics?
3. **Who judges novelty.** Every candidate so far was generated and judged by agents, and the user has not read the documents. Should the next step be the user's own reading of the minimum set (Cedar QTS, DeSoto, Frederick) and a half-page statement, before any further candidate generation, as the map and the original decision-log rule required?

---

## 8. Where this review may be wrong

- **The property-rule reading** (§2.1) assumes the specific-performance clauses reach the City's legislative acts. They may be read as limited to administrative performance. I did not check state case law [U].
- **My keep of the D1 pivot** gives weight to a live decision and an outside dataset I could not access. If the advisor rules out urban-economics venues, it should be killed too, and the correct sprint result is zero.
- **My prior-art checks were abstract-level**, like the agents'. I opened Shemberg in full, but Chao–Wilson, Papastavrou, Baker and Babich–Tang only at abstract level. The bias I attribute to the agents (§6.1) applies to me as well.
- **The C5 diagnostic** uses Track B's own solver and grid. A finer grid could change the share of interior peaks.

Sources opened today (all accessed 2026-10-19):
- Shemberg (2008), IFC/UN SRSG: https://documents1.worldbank.org/curated/en/502401468157193496/pdf/452340WP0Box331ation1Paper01PUBLIC1.pdf
- Chao & Wilson (1987), *AER* 77(5): https://ideas.repec.org/a/aea/aecrev/v77y1987i5p899-916.html
- Papastavrou, Rajagopalan & Kleywegt (1996), *MS* 42(12), doi:10.1287/mnsc.42.12.1706: https://ideas.repec.org/a/inm/ormnsc/v42y1996i12p1706-1718.html
- Baker (2002), *J. Human Resources* 37(4): https://ideas.repec.org/a/uwp/jhriss/v37y2002i4p728-751.html
- Babich & Tang (2012), *MSOM* 14(2), doi:10.1287/msom.1110.0366: https://ideas.repec.org/a/inm/ormsom/v14y2012i2p301-314.html
- De Soto, KS Code Ch. 15 Art. 5: https://desotokansas.citycode.net/chapter-15-utilities/article-05-water-conservation/
- Technical.ly on the Quantum lawsuit: https://technical.ly/civics/quantum-maryland-sues-frederick-county-data-center-freeze/

From memory, unverified: Calabresi & Melamed (1972); Laffont & Tirole (1996, *J. Public Econ.*, search summary only); Van Mieghem (2003, *MSOM*; 403/404 on access).
