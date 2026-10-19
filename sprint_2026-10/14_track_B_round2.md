# 14 Track B, round 2: mathematical OR (Agent 3)

Date: 2026-10-19. Primary input: `12_round2_candidates.md` (R2-1, R2-2) and the status facts listed there. Also read: the sprint brief; `10_blind_reading.md`; my round-1 output `03_track_B.md` and `scripts_trackB/`; `06_research_decision_log.md`; `01_evidence_and_decisions.md`; `inputs/planning/GRAVEYARD.md`; `model/addon_derivations_v0.tex` (II.7). I did not read any Track A file.

I re-read these source passages myself, at the lines given:
- Frederick (`frederick_cba_fas.txt`): recital 12 (`:89-98`), the State-deadline clause (`:386-394`), the potable-water reversion (`:883-888`), 7.4 (`:1005-1027`), 8.2–8.3 (`:1045-1091`), 9.1–9.4 (`:1135-1215`) and 10.2 (`:1225-1229`).
- DeSoto (`desoto.txt`): 3.2(b) (`:189-203`), 5.9 (`:393-411`), the Notice to Proceed (`:314-326`), 8.3 (`:805-821`), the DWR contingency (`:1735-1748`) and Exh. H.E–F (`:1809-1852`).
- Cedar QTS (`cedar_qts_full.txt`): the Unavoidable Delay definition (`:438-444`), 3.6 (`:639-657`), the certification timing (`:963-987`), 6.8(d) (`:1241-1247`) and 6.10 (`:1263-1278`).

**Labels** follow the brief: [V] verified at the line; [M] map only; [L] literature I opened; [H] my inference; [U] unresolved. Mathematical statements are labelled **proved here** (proof given), **numerical** (script run, numbers reported), **conjecture**, or **refuted**.

**Scripts** are in `sprint_2026-10/scripts_trackB_r2/`:
- `r2_moratorium.py` (DP and simulator);
- `r2_moratorium_grid.py`, `r2_c4_diag.py`, `r2_c4_pure.py`, `r2_c4_iid.py`, `r2_c4_tiny.py` (tests of the monotone-threshold conjecture);
- `r2_c5_unimodal.py`, `r2_c5_refine.py` (tests of unimodality and of grid refinement);
- `r2_thirdparty.py` (R2-2).

---

## 0. Bottom line

**Judgment.**
- **R2-2 is standard.** I give it no concept card.
- **R2-1 yields one mathematical object worth stating precisely.** It is Frederick 9.4: a free budget of 90 days of County-caused moratorium "in the aggregate" (`:1213-1214`), followed by a lump refund of "all funding provided" (`:1214-1215`), with the payment clock suspended during any moratorium (`:1188-1196`). I call this card **K1, a budgeted override against a refund cliff**.
- **K1 does not pass gate 3.** It is a swing option with a penalty, which is close to a dynamic stochastic knapsack with a fixed charge. My one structural conjecture is refuted exactly. What survives is a narrow numerical regularity and a two-line proposition.
- **Net result: zero concepts pass all five gates.** I would accept a KILL of K1.

**What the toy showed.**
- **Proposition 1 (proved here, elementary).** If the refund triggers termination, the County's money cost of crossing the 90-day line equals the whole funding package, at every date and under any payment schedule. Without the refund, the cost decays as payments arrive.
- **C4 is refuted.** C4 says: the more of its free budget the County has used, the higher the pressure it needs before imposing a moratorium. An exact three-period counterexample in rational arithmetic, checkable by hand, shows the opposite. A County that has *exhausted* its free days imposes, and pays the refund, at a pressure at which a County holding a free day waits. The DP finds the same reversal in 140 of 288 cells of a grid with a pure lump refund.
- **C5 is numerical only.** With i.i.d. pressure, the threshold as a function of days used is single-peaked in 17,160 of 17,160 (cell, period) pairs. With persistent pressure, C5 fails in a way that survives refining the grid from 81 to 321 states.
- **Efficiency (numerical).** Against a make-whole benchmark, the 9.4 clause gives too many moratorium days when the package is small and too few when it is large. This is the liquidated-damages logic, and it is standard.

**Novelty, bluntly.** A referee would recognise all of K1:
- swing options with a penalty on the global volume (Barrera-Esteve et al. 2006; Bardou, Bouthemy & Pagès 2009);
- game ("Israeli") options, in which the issuer cancels against a penalty (Kifer 2000; Dolinsky, Iron & Kifer 2011);
- fixed-charge non-concavity (Scarf-type; [from memory]);
- efficient breach and liquidated damages (Goetz & Scott 1977);
- the obsolescing bargain (Thomas & Worrall 1994).

**Originality: unverified**, and probably absent.

**What would change my mind.**
- A proof of C5, together with a literature check that finds no unimodality result for swing options with a lump penalty.
- An *approved* agreement with an aggregate-duration refund trigger. Frederick was rejected (status facts in `12`), so the decision K1 models has never been in force anywhere I can see.

**Strongest reason I might be wrong.** I kept the developer passive apart from tolling. The two-sided version, in which the developer can exit, revive its vested-rights claim or slow its own funding, is a Dynkin game. I did not solve it. It could have structure that the one-sided DP hides, but I have no evidence that it does.

---

## 1. What the clauses actually do (re-checked)

Several readings in `12` are sharpened or corrected below.

1. **Frederick 9.4 has two counters, and only one is priced.**
   - The suspension and day-for-day extension apply to any "moratorium". That definition includes the United States, the State, and "a de facto moratorium imposed by any applicable governmental authority" (`:1198-1207`) [V].
   - The refund applies only to moratoria "caused by the County (including any agency, department, division or branch thereof)" lasting "more than ninety (90) days in the aggregate" (`:1212-1215`) [V].
   - The refund covers funding "pursuant to Sections 4.5 and 4.6". Section 4.6 is non-monetary (`:646`), so in practice the refund covers the 4.5 cash: $5M within 60 days of signing, $25M after the school plans are approved, the $30M park and the $10M recreation-council money (`:553-600`) [V].
   - [H] The refund therefore grows in steps as tranches are paid, and it stops growing during a moratorium, because funding obligations are "immediately suspended" (`:1188-1196`).
2. **The State-deadline clause conflicts with 9.2.**
   - `:392-394` makes the State's failure to remove the Rural Legacy designation by 2027-01-31 "a de facto moratorium, as defined in Section 9.4" [V]. 8.2 lists "the imposition of any de facto moratorium" as a County breach (`:1046-1047`) [V].
   - But 9.2 says the Agreement "does not control or affect laws, regulations or approvals which are not within the control of the County" (`:1175-1176`) [V].
   - [U] Whether the State's failure counts toward the *County-caused* 90-day aggregate is not resolved by the text. The County's own undertaking is only "best efforts" (`:389`) [V].
3. **DeSoto does *not* guarantee water it lacks rights to.**
   - The City's commitment "beyond Phase I is therefore contingent on DWR approval of water rights" (`:1745`) [V]. The City only "will work diligently" (`:1747`) [V].
   - The first-priority classification (`:1815-1818`), the flow floor (`:1819-1820`) and the four-hour response (`:1836-1837`) concern the City's *own* system and the capacities in Appendix 1. That appendix is blank in the redacted copy.
   - So the risk of DWR denial sits with the developer. The developer controls its exposure through per-Scope Notices to Proceed (`:321-326`).
   - This correction matters for R2-2. In the approved document the city does *not* promise what it does not control. Only rejected Frederick does (item 2).
4. **Cedar QTS excuses one third party only.**
   - "Unavoidable Delays" include acts of other governments and utility failures (`:438-444`) [V-ocr]. Yet the phase deadlines "shall not be extended for any reason, including Unavoidable", with one exception: failure of the electrical provider (`:648-650, 655-657`) [V-ocr].
   - So the city bears power-delivery delay, in the sense that the incentive deadlines move. It bears no other third-party risk.
5. **Cedar's price for the city's change of mind is capped.**
   - Non-appropriation is "under no circumstances" a default. The developer's remedy is to "withhold the Community Betterment Fund payment up to the amount of the Economic Development Rebate not paid" (`:1241-1247`) [V-ocr].
   - The fund is $300k per phase-year, capped at $6M per phase and $18M in aggregate (`:1263-1275`) [V-ocr]. Its start date follows the first increment year, whose certification date the developer chooses (`:963-987`) [V-ocr].
   - [H] The city's per-year penalty for not paying is therefore $\min(\text{rebate due},\ \text{CBF due})$, a concave, capped schedule.
6. **DeSoto prices the city's refusal at full compensation.** 3.2(b)/8.3 rebate other charges "so that Developer's cost of operation would be the same" (`:200-203, 816-819`) [V]. In the stabilization literature this is an "economic equilibrium" clause (Shemberg 2008 [L], §2).
   - DeSoto 5.9 is a freezing clause with a developer opt-in "to all or any portion of the Property" (`:400-404`) [V].

Read together, the three documents price the public side's change of mind with three different *shapes of penalty in cumulative intervention*:
- DeSoto: linear, full make-whole per refused phase;
- Cedar: concave and capped (the set-off);
- Frederick: a step, zero up to 90 aggregate days and then a lump sum.

This is the one feature that genuinely changes the mathematics. A linear penalty decouples the public side's decisions across periods. A step penalty couples them through a budget.

---

## 2. Which candidate features genuinely arise

| Feature suggested in the task | Clause | Changes the mathematics? |
|---|---|---|
| Aggregate-duration trigger | Frederick 9.4 `:1212-1215` [V; rejected] | **Yes.** The County's state must carry days used, so decisions are coupled through a budget with a cliff. This is card K1 |
| Tolling of the developer's clock during a moratorium | Frederick 9.4 `:1188-1196`; 8.3 `:1074-1079` [V] | Weakly. The refund grows with contract time $t-A$, not calendar time. Proposition 1 shows this does not move the crossing price when termination follows |
| Government option priced by market-value damages | Frederick 8.2 `:1059-1063` [V] | No. These are expectation damages in an efficient-breach comparison. The reimbursement of "out-of-pocket third party expenses" (`:1054-1056`) is reliance damages, which cause over-reliance (Rogerson 1984 [L]) |
| Developer's one-sided opt-in to later rules | DeSoto 5.9 `:400-404` [V] | No. The payoff is the better of the old and new rule, per change and per portion: a lookback/MFN payoff (round 1, §3) |
| Developer exit at will, staged phases, start of the clock | DeSoto `:805-806`, `:321-326`; Cedar 3.6 `:639-657`, `:963-987` [V/V-ocr] | Not by itself. These are staged American options (Majd & Pindyck 1987, round 1). Combined with a government option to cancel against a penalty, the contract becomes a Dynkin "game option" (Kifer 2000 [L]) |
| Guarantee contingent on a third party's approval | Frederick `:392-394` [V; rejected]; DeSoto `:1745` (the risk is *not* guaranteed) [V] | No. This is risk allocation with promisor effort and promisee reliance (§4) |

---

## 3. Concept card K1 (from R2-1): a budgeted override against a refund cliff

**How K1 differs from round-1 B1.**
- B1 had a county *selling freezes* to a *sequence* of parks. Its state was the number of unfrozen parks, and freeze prices came from the county's own later probability of adopting the rule.
- K1 has one signed deal and no sale decision. The County repeatedly decides whether to use the police power it has kept, under a free budget and a refund cliff. Its state is (pressure, days used).
- K1 shares no component with B1 and does not rely on C3.

### 3.1 Minimal decision structure

- **Decision maker.** The County, during the term of a signed DRRA: 8 years, "void eight (8) years after the Effective Date" (`:1225-1229`) [V]. It is a County only hypothetically, since Frederick's DRRA was rejected.
- **Period.** 10 days, so $T=292$. The free budget is $L=9$ periods, i.e. 90 days.
- **Exogenous pressure.** $X_t$ is a Markov chain (discretised AR(1), persistence $\rho$). It stands for water, power or political pressure; 9.1B requires that the action be "essential to ensure the health, safety, or welfare" (`:1153-1155`).
- **Control.** $m_t\in\{0,1\}$: whether a County-caused moratorium is in force. The flow gain is $g(X_t)=X_t-c$.
- **State.** $A_t=\sum_{s<t}m_s$, the days used, and contract time $\tau_t=t-A_t$. Tolling means tranches $f_k$ fall due at contract times $\tau_k$.
- **Cliff.** The first time a moratorium would push $A$ past $L$, the County refunds everything paid so far, $F(\tau)=\sum_{\tau_k<\tau}f_k$. The contract then ends: the owner may terminate under 8.2 (`:1052-1054`), and no further tranches arrive. Afterwards the County acts myopically, with value $W_t(x)=\mathbb E\sum_{s\ge t}\beta^{s-t}g(X_s)^+$.
- **Bellman equation.** For $A<L$:
$$V_t(x,A)=\max\Big\{f(\tau)+\beta\,\mathbb E V_{t+1}(X',A),\;\; g(x)+\beta\,\mathbb E V_{t+1}(X',A+1)\Big\}.$$
  At $A=L$, the second branch becomes the crossing value $g(x)-F(\tau)+\beta\,\mathbb E W_{t+1}(X')$.
- **Developer.** Passive: it pays when not suspended and loses $d$ per moratorium period, the stand-in for the delay that 8.3 tolls.
- **Benchmarks.**
  - *none*: no clause, the County is myopic;
  - *linear*: the County pays $d$ per moratorium period (DeSoto-type make-whole);
  - *noref*: crossing ends the contract with no refund;
  - *spell*: the cliff counts only a single spell longer than $L$ (a drafting counterfactual to "in the aggregate").

Nothing in this structure is ornamental:
- without the budget there is no coupling;
- without the lump refund the problem is a firm-constraint swing option;
- without tolling Proposition 1 still holds, which is why I call the tolling feature weak.

### 3.2 Closest known frameworks

- **Swing (take-or-pay) options.** A holder makes multiple exercises subject to a global volume constraint, either firm or with a penalty when the constraint is violated.
  - Barrera-Esteve et al. (2006) [L] show that "the optimal purchase is of bang-bang type".
  - Bardou, Bouthemy & Pagès [L] model a penalty "the buyer has to pay if global purchased volume constraints" are violated. With firm integer constraints, "there always exists a bang-bang optimal strategy".
  - K1 is a 0/1 swing with a *lump* penalty at the first violation and an absorbing exit afterwards.
- **Multiple stopping.** Carmona & Touzi (2008) [L].
- **Game options.** The seller may cancel at any time against a penalty (Kifer 2000 [L]); the multiple-exercise version is Dolinsky, Iron & Kifer (2011) [L]. With the developer's exit at will (DeSoto `:805-806`) or vested-rights claim (Frederick 7.4 `:1012-1013`, revived "in the event of a moratorium"), K1 becomes a Dynkin game of this type.
- **Occupation-time (cumulative Parisian) derivatives.** Hugonnier (1999) [L]: the "pay-off is contingent on both the terminal asset's price and one of its occupation times". The 90-day *aggregate* trigger is exactly an occupation-time trigger. The difference is that here the holder controls the occupation, which makes this a control problem with a budget rather than a pricing problem.
- **Dynamic stochastic knapsack.** Papastavrou, Rajagopalan & Kleywegt (1996) [L]: decision rules "exhibit surprising behavior in some cases"; Kleywegt & Papastavrou (2001), threshold rules plus a stopping rule [abstract via search summary, page not opened]. The free days are a capacity, and the refund is the price of buying unlimited capacity.
- **Liquidated damages and efficient breach.** Goetz & Scott (1977) [L]: an agreed-damages clause must be "a reasonable forecast of the provable injury resulting from breach".

### 3.3 Results

**Proposition 1 (time-invariant override price). Proved here; elementary.** Let $\beta=1$. Suppose crossing triggers a refund of all funding paid and ends the contract. Then for any schedule $\{(\tau_k,f_k)\}$ and any crossing time $\tau$, the County's money cost of crossing is
$$F(\tau)+\sum_{\tau_k\ge\tau}f_k=\sum_k f_k=F_{\rm tot}.$$
Without the refund ("noref"), the cost is $\sum_{\tau_k\ge\tau}f_k$, which is non-increasing in $\tau$.

*Proof.* The refund is the sum of tranches already paid, and termination forfeits the sum of tranches not yet paid. Together they cover every tranche once. $\square$

*Reading [H].* "Return of all funding" turns an override price that decays as the owner pays (the obsolescing bargain; Thomas & Worrall 1994 [L]: "a short-term incentive to expropriate") into a constant one. Tolling then cannot move the price. With $\beta<1$ the statement holds only approximately, because the refund is nominal. *Verdict:* standard; worth one sentence in an applied paper.

**Conjecture C4 (monotone threshold in days used). Refuted.** C4 says: for $A<L$, the moratorium threshold $x^*_t(A)$ is non-decreasing in $A$, with the crossing threshold $x^*_t(L)$ at least $x^*_t(L-1)$. This is the swing-option analogue of round 1's Proposition 1, the intuition being that scarcer rights mean a higher bar.

*Exact counterexample* (`r2_c4_tiny.py`, rational arithmetic):
- Setup: $T=3$, $L=1$, $R=\tfrac12$ paid at signing, $\beta=1$, and i.i.d. $g\in\{0,\tfrac14,2\}$ with probabilities $(\tfrac14,\tfrac14,\tfrac12)$.
- Last period:
  - $W_2=\tfrac14\cdot\tfrac14+\tfrac12\cdot2=\tfrac{17}{16}$.
  - $\mathbb EV_2(\cdot,0)=\tfrac{17}{16}$, since with a free day left the County imposes whenever $g>0$.
  - $\mathbb EV_2(\cdot,1)=\tfrac12(2-\tfrac12)=\tfrac34$, since at the cliff it crosses only when $g=2$.
- At $t=1$ with $g=\tfrac14$:
  - *Free day used* ($A=1$): crossing gives $\tfrac14-\tfrac12+\tfrac{17}{16}=\tfrac{13}{16}$; waiting gives $\tfrac{12}{16}$. So it **crosses**.
  - *Free day held* ($A=0$): imposing gives $\tfrac14+\tfrac34=\tfrac{16}{16}$; waiting gives $\tfrac{17}{16}$. So it **waits**.

The County that has spent its free day imposes a moratorium, and pays the refund, at a pressure at which the County that still has the day does not.

*Mechanism.*
- At the cliff, the net price of freedom is $R-\beta\,\mathbb E[W-V(L)]=\tfrac12-\tfrac5{16}=\tfrac3{16}$.
- Holding a free day, the cost of using it is its marginal value $\beta\,\mathbb E[V(L-1)-V(L)]=\tfrac5{16}$.
- The free day is worth more than the net price of buying all remaining freedom. The lump refund makes the value function non-concave in the budget, which is a fixed-charge non-convexity.

*Scale.*
- Pure lump refund, $\rho\in\{0.8,0.9,0.95,0.97\}$, $c\in\{2,\dots,5\}$, $R\in\{2.5,\dots,80\}$, $L\in\{3,9,18\}$: reversals in 140 of 288 cells (`r2_c4_pure.py`).
- Including i.i.d. and low-persistence pressure: 104 of 180 cells (`r2_c4_iid.py`).
- With the three Frederick-like tranche schedules: 246 of 384 cells (`r2_c4_diag.py`). That run predates a fix to the no-tolling branch in `r2_moratorium.py`, so its no-tolling cells are not reliable; the pure-lump and i.i.d. results do not depend on that branch.

*Verdict:* the failure is real and robust. It is what a referee would expect from a lump penalty.

**Conjecture C5 (single-peaked threshold under i.i.d. pressure). Numerical; not proved.** If $X_t$ is i.i.d., then for each $t$ the sequence $A\mapsto x^*_t(A)$, $A=0,\dots,L$ (with $A=L$ the crossing threshold), is single-peaked: non-decreasing up to some $A^\dagger_t$, then non-increasing.
- *Evidence.* Holds in 17,160 of 17,160 (cell, period) pairs with $\rho\in\{0,0.3,0.6\}$, five values of $c$, five values of $R$ and $L\in\{3,9\}$ (`r2_c5_unimodal.py`). Note that $\rho=0.3$ and $0.6$ are not i.i.d., so the regularity covers low persistence too.
- *Fails under persistence.* 779 of 67,680 pairs fail with $\rho\ge0.8$. The failures do not vanish under grid refinement: 36, then 128, then 194 of 3,384 pairs at $K=81,161,321$ (`r2_c5_refine.py`). A typical pattern is $\dots,1.469,\,1.438\ (A=L-1),\,1.469\ (A=L)$: holding exactly one free day sets a *lower* bar than holding two or holding none.
- *Likely route [H].* $K$-convexity of $V_t(x,\cdot)$ in the remaining budget, with $K=R$ (Scarf-type, [from memory, unverified]). If $V$ is $R$-concave in the budget, a two-region structure would follow.
- *Status.* Narrow, unproved, and close to a known technique.

**Efficiency against benchmarks. Numerical** (`r2_moratorium_grid.py`, 1,500 paths, start at mean pressure, $d=1$). Surplus is County plus developer, with transfers netted out.

| Cell ($\rho$, $c$, package scale, schedule) | Surplus: none / linear / 9.4 / noref | Moratorium periods: linear / 9.4 | P(cross) under 9.4 |
|---|---|---|---|
| 0.9, 3, ×0.5, front | 10.0 / **23.4** / 11.9 / 12.1 | 23.3 / 46.6 | 0.91 |
| 0.9, 3, ×2, front | 10.0 / **23.3** / 10.7 / 11.8 | 23.3 / 7.9 | 0.00 |
| 0.9, 5, ×0.5, front | −1.6 / **4.7** / 2.9 / −0.8 | 6.4 / 7.4 | 0.06 |
| 0.97, 3, ×2, front | 51.0 / **58.7** / 51.1 / 50.7 | 33.0 / 32.4 | 0.46 |

- A small package means 9.4 is crossed early and nearly always, with about twice the efficient moratorium days.
- A large package means 9.4 suppresses moratoria that are worth more than the developer's loss.
- In one base run ($\rho=0.95$, coarse grid), the *spell* counterfactual let the County never cross: County value 175.6 against 147.8 under 9.4.
  - [H] That is the salami strategy, consecutive 89-day moratoria. It is what the words "in the aggregate" close off.
  - The run also had surplus 76.4 against 82.7 under 9.4 and 85.4 under the linear benchmark.

All of this is the liquidated-damages logic: a lump sum unrelated to $d$ misprices breach in both directions. **Standard.**

### 3.4 Likely existing reduction

- **Developer passive.** A finite-horizon 0/1 swing option with a lump penalty at the first violation and an absorbing exit. Equivalently, a dynamic stochastic knapsack with unit items, capacity $L$, and an option to buy infinite capacity at price $F(\tau)$. The DP is polynomial in $(T,L,|X|)$, so there is no complexity gap.
- **Developer active** (exit, vested-rights declaration, timing of its own fundable approvals: the $25M tranche waits on plan approvals, `:557-559`). A discrete-time Dynkin game in the class of game options with multiple exercise (Dolinsky, Iron & Kifer 2011). Kifer's existence results presumably apply once the penalty dominates the holder's exercise payoff [H; not checked against the proofs].

### 3.5 Falsification criteria (one week)

1. **Proof attempt.** Prove C5 under i.i.d. pressure, or find an i.i.d. counterexample. Search near $R\approx\beta\,\mathbb E[W-V(L)]$, where the two branches tie. A counterexample kills K1 outright.
2. **Literature.** Search the penalised-swing literature (forward citations of Barrera-Esteve et al. 2006 and Bardou et al.) for any monotonicity or unimodality result in the *number of rights used* under a lump penalty. If one exists, C5 is known.
3. **Evidence.** Find any *approved* agreement whose refund or penalty is triggered by the cumulative duration of public action. The ledger has none: Festus IV.T says payments survive moratoria (A2.4); Cedar uses a set-off; DeSoto uses make-whole. Without one, K1 models a clause that a County Executive refused to sign. Gate 1 then fails on the facts.

### 3.6 Gates

| Gate | Verdict |
|---|---|
| 1. Decision maker and control | **Weak.** The County and its moratorium power are real (the County extended its moratorium to 2027-07-01, per `06`; that is a news source I did not open). But the 9.4 budget that defines K1 never came into force, because Frederick was rejected |
| 2. Consequential constraint | Met in the model: a budget plus a lump cliff couples all moratorium decisions. Size [U] |
| 3. Gap that survives the literature | **Fails.** Proposition 1 is elementary; C4 is refuted in exactly the way a fixed-charge problem predicts; C5 is narrow, unproved and of unverified originality |
| 4. One-week falsifiable check | Met (§3.5) |
| 5. CBA connection | Met: the refund is a refund of the community benefits themselves (`:1214-1215`) |

Scores (1–5): decision importance 2 (rejected document); evidentiary support 2; originality **unverified** (likely low); feasibility 4; fit with optimization skills 4.

**Recommendation: KILL as a Track B concept.** Keep Proposition 1 and the C4 counterexample as remarks if an applied paper ever discusses pricing a government's change of mind.

---

## 4. R2-2: no concept card

R2-2 is a promise contingent on a third party: Frederick `:392-394` (rejected), the DeSoto DWR contingency (`:1745`) and the Cedar power carve-out (`:648-650`).

Once the clauses are re-read (§1, items 2–4), the minimal structure is this:
- An *approver* (the State, DWR or the utility) grants with probability $p=p_0+e$.
- The *promisor* (County or City) chooses effort $e$, at cost $e^2/2a$. The texts call it "best efforts" (`:389`) and "work diligently" (`:1747`).
- The *promisee* (the developer) chooses whether to sink the next phase's cost $k$ before the decision. DeSoto's per-Scope Notice to Proceed (`:321-326`) is exactly this choice.
- The allocation instrument is a damages level $D$ that the promisor pays on denial:
  - $D=0$ is DeSoto (the commitment is contingent);
  - $D>0$ is Frederick (breach under 8.2);
  - a deadline extension is Cedar.

*Toy* (`r2_thirdparty.py`; $v=10$, $k=6$, wait discount $\delta=0.85$, $p_0=0.4$, $a=0.04$):

| $D$ | Effort $e$ | Developer funds early? | Welfare |
|---|---|---|---|
| 0 | 0 | no (waits for approval) | 1.36 |
| 2 | 0.08 | no | 1.55 |
| 3 | 0.12 | no | 1.59 |
| 4 | 0.16 | no | 1.58 |
| 6 | 0.24 | **yes** | **−0.32** (1.46 was available by waiting) |
| 10 | 0.40 | yes | 0.00 |

The first best is $1.59$ at $p=0.536$, which the liability $D=\delta(v-k)=3.4$ implements.

What the toy shows:
- Liability raises effort.
- Liability above the developer's waiting value makes the developer sink costs before an approval that may be denied. That is over-reliance (Rogerson 1984 [L]: damage measures "produce inefficiently high levels of investment").
- The effort-versus-reliance trade-off is the paradox of compensation in contract and tort [from memory: Cooter 1985, unverified].
- Who should bear the risk of an outside body's act is the superior-risk-bearer analysis of excuse doctrine (Posner & Rosenfield 1977 [L, bibliographic page only]).
- Merger agreements solve the same problem for antitrust approval with reverse termination fees and efforts covenants (Choi & Wickelgren 2026 [L]).
- Priority service, the DeSoto classification, is Chao & Wilson (1987) [L]. As round 1 found, the DeSoto flow floor yields to the priority sentence (`:1818-1819`), so the two promises are not jointly infeasible.

**Verdict: standard.** In the approved document the risk is simply not guaranteed (`:1745`). The one "guarantee what you don't control" clause is in a rejected draft, and it contradicts that draft's own 9.2.

---

## 5. Standard problem in disguise?

**R2-1. Yes, in all its parts I could build.**
- *Government change of mind priced by market-value damages* (Frederick 8.2): expectation damages and efficient breach. The add-on reimbursement of expenses is reliance damages (Rogerson 1984). Regulatory takings compensation and transition relief belong to the same family (Blume, Rubinfeld & Shapiro 1984 [bibliographic only]; Kaplow 1986 [L]: "uncertainty concerning government action is in many respects like other types of uncertainty").
- *Make-whole for a refused vote* (DeSoto 3.2(b)): an economic-equilibrium stabilization clause (Shemberg 2008 [L]). It makes refusal payoff-neutral for the developer, as round 1 found.
- *Freeze plus opt-in* (DeSoto 5.9): a freezing clause with a lookback payoff.
- *Set-off against non-appropriation* (Cedar 6.8(d)): two-sided limited commitment (Thomas & Worrall 1988 [L]; GRAVEYARD B6; add-on II.7). Repeated over years, it is Thomas & Worrall (1994)'s obsolescing bargain.
- *Staged phases and the start of the clock* (Cedar 3.6; certification timing): compound real options (Majd & Pindyck 1987), with regulatory risk as a Poisson regime change (e.g. Barbosa et al. 2020 [L]: "increasing the likelihood of a jump event lowers the investment threshold").
- *Aggregate-duration refund* (Frederick 9.4): K1, a penalised swing option or game option. Its only unsettled piece is C5.
- *Two-sided options in one contract*: a Dynkin game option (Kifer 2000). I found no structure there that the one-sided analysis lacks, but I did not solve the game.

**R2-2. Yes.** Promisor effort, promisee reliance and a damages level are the trade-off of Rogerson (1984) and the superior-risk-bearer analysis of Posner & Rosenfield (1977). Priority service is Chao & Wilson (1987); supply-disruption mitigation versus contingency is Tomlin (2006) [L]. In addition, the approved document does not guarantee third-party approval at all.

**Overall.** Both candidates are standard. Zero concepts pass gate 3. The sprint's round-2 result from Track B is a documented negative: the clauses are distinctive as *data*, because three documents price the public side's change of mind with three penalty shapes (linear, capped, step). The mathematics each shape calls for is classical.

---

## 6. Prior art checked

"Opened" means I opened the URL and read the quoted text there. Several INFORMS and Springer pages returned 403, so I used IDEAS, arXiv or institutional pages.

| Citation | Venue; DOI / URL opened | Quoted or closely paraphrased | Used for |
|---|---|---|---|
| Barrera-Esteve, Bergeret, Dossal, Gobet, Meziou, Munos & Reboul-Salze (2006) | Methodol. Comput. Appl. Probab. 8(4):517–540, doi:10.1007/s11009-006-0427-8; opened https://researchportal.ip-paris.fr/en/publications/numerical-methods-for-the-pricing-of-swing-options-a-stochastic-c/ | "we show that the optimal purchase is of bang-bang type" | K1 closest framework |
| Bardou, Bouthemy & Pagès (preprint 2007; published 2009 [venue from memory, unverified]) | arXiv:0705.2110; opened https://ar5iv.arxiv.org/html/0705.2110 | Penalty is the sum "the buyer has to pay if global purchased volume constraints" are violated; with integer firm constraints "there always exists a bang-bang optimal strategy" | K1, penalty formulation |
| Carmona & Touzi (2008) | Math. Finance 18(2):239–268, doi:10.1111/j.1467-9965.2007.00331.x; opened https://collaborate.princeton.edu/en/publications/optimal-multiple-stopping-and-valuation-of-swing-options/ | "The connection between optimal stopping of random systems and the theory of the Snell envelop is well understood" (opening of abstract) | K1, multiple stopping |
| Kifer (2000) | Finance Stoch. 4(4):443–463, doi:10.1007/PL00013527 (DOI from the search result link); opened https://ideas.repec.org/a/spr/finsto/v4y2000i4p443-463.html | "I introduce and study new derivative securities which I call game options"; the seller who cancels early pays the buyer a penalty | K1 two-sided version |
| Dolinsky, Iron & Kifer (2011) | Math. Finance 21(3):447–474; opened https://arxiv.org/abs/0907.2541 | "The paper introduces and studies hedging for game (Israeli) style extension of swing options" | K1 two-sided, multiple exercise |
| Hugonnier (1999) | IJTAF 2(2):153–178, doi:10.1142/S021902499900011X; opened https://ideas.repec.org/a/wsi/ijtafx/v02y1999i02ns021902499900011x.html | Payoff "contingent on both the terminal asset's price and one of its occupation times"; examples include "cumulative barrier options" | Aggregate (occupation-time) trigger |
| Papastavrou, Rajagopalan & Kleywegt (1996) | Mgmt. Sci. 42(12):1706–1718, doi:10.1287/mnsc.42.12.1706; opened https://ideas.repec.org/a/inm/ormnsc/v42y1996i12p1706-1718.html | Decision rules "are shown to exhibit surprising behavior in some cases" | K1 reduction; C4 failure |
| Kleywegt & Papastavrou (2001) | Oper. Res. 49(1):26–41, doi:10.1287/opre.49.1.26.11185; **not opened** (403/502), abstract via search summary | Optimal policy is a threshold acceptance rule plus an optimal stopping rule [search summary] | K1 reduction |
| Goetz & Scott (1977) | Columbia L. Rev. 77:554; opened https://scholarship.law.columbia.edu/faculty_scholarship/401 | An agreed damages clause "must constitute a reasonable forecast of the provable injury resulting from breach" | K1 efficiency verdict |
| Rogerson (1984) | RAND J. Econ. 15(1):39–53; opened https://ideas.repec.org/a/rje/randje/v15y1984ispringp39-53.html | Damage measures "are shown to produce inefficiently high levels of investment" | Frederick 8.2; R2-2 |
| Thomas & Worrall (1994) | REStud 61(1):81–108; opened https://wrap.warwick.ac.uk/20832 (DOI not shown) | "international contracts are practically impossible to enforce"; the host has "a short-term incentive to expropriate" | Proposition 1 reading; limited commitment |
| Thomas & Worrall (1988) | REStud 55(4):541–554, 10.2307/2297404; opened https://ideas.repec.org/a/oup/restud/v55y1988i4p541-554..html | "We examine long-term wage contracts between a risk-neutral firm and a risk-averse worker" | Cedar set-off |
| Shemberg (2008) | IFC / UN SRSG research paper, "Stabilization Clauses and Human Rights", 11 March 2008; opened https://documents1.worldbank.org/curated/en/502401468157193496/pdf/452340WP0Box331ation1Paper01PUBLIC1.pdf | Economic-equilibrium clauses "require that the investor comply with new laws but also require that the investor be compensated"; limited clauses include "threshold loss limits before compensation can be awarded" | DeSoto 3.2(b), 5.9; Frederick 9.4 as a threshold |
| Kaplow (1986) | Harv. L. Rev. 99:509, doi:10.2307/1341148; opened https://hls.harvard.edu/bibliography/an-economic-analysis-of-legal-transitions | "uncertainty concerning government action is in many respects like other types of uncertainty" | R2-1 |
| Blume, Rubinfeld & Shapiro (1984) | QJE 99(1):71–92; only bibliographic pages via search, **not opened** | Compensation for takings and its effect on investment [from memory, unverified] | R2-1 |
| Barbosa, Nunes, Rodrigues & Sardinha (2020) | arXiv:2002.02107 (preprint, "in revision"); opened https://arxiv.org/abs/2002.02107v1 | "Regulatory uncertainty is modeled with a Poisson process"; "increasing the likelihood of a jump event lowers the investment threshold" | Real options under regulatory risk |
| Chao & Wilson (1987) | AER 77(5):899–916; opened https://ideas.repec.org/a/aea/aecrev/v77y1987i5p899-916.html | "Priority service offers a menu of contingent contracts for distribution of scarce supplies." | DeSoto priority |
| Tomlin (2006) | Mgmt. Sci. 52(5):639–657, doi:10.1287/mnsc.1060.0515; opened https://ideas.repec.org/a/inm/ormnsc/v52y2006i5p639-657.html | The firm "can source from two suppliers, one that is unreliable and another that is reliable but more expensive" | R2-2, supply uncertainty |
| Posner & Rosenfield (1977) | J. Legal Stud. 6(1):83ff.; opened https://chicagounbound.uchicago.edu/jls/vol6/iss1/6/ (bibliographic only, no abstract) | Economic analysis of impossibility, impracticability and frustration as risk allocation [from memory/secondary] | R2-2 |
| Choi & Wickelgren (2026) | U. Michigan Law & Econ WP 313; opened https://repository.law.umich.edu/law_econ_current/313 | "The paper examines the antitrust implications of use of reverse breakup (termination) fees in mergers." | R2-2 analogue |
| Majd & Pindyck (1987); Scarf (1960) $K$-convexity; Cooter (1985) paradox of compensation | [from memory, unverified]. Majd & Pindyck was opened in round 1 (`03` §4) | — | Staged options; C5 route; R2-2 |

**Direct search for K1.** I searched for penalised swing options and the occupation-time literature. I found no paper about a *controller-chosen* occupation time with a lump penalty and a monotonicity result in rights used, in either direction. This is a weak negative: the full texts of Barrera-Esteve et al., Bardou et al. and Kleywegt & Papastavrou were not read.

---

## 7. Strongest reasons I might be wrong, and what the data cannot rule out

1. **The developer is passive in K1.** In Frederick, the developer's options *respond* to a moratorium: the vested-rights claim revives (`:1012-1013`), deadlines toll (`:1074-1079`), and termination with reimbursement is available (`:1052-1054`). A Dynkin-game version could have equilibrium structure, such as preemptive vesting races, that I did not compute. My claim that it reduces to Kifer-type games is [H].
2. **The decision never existed.** Frederick was rejected, reportedly in part over the freeze (`12`, status facts). No approved document in the ledger has a duration-triggered refund. K1 may model the owner's opening position (`10` §4), not anything a County ever faced.
3. **Toy calibration is arbitrary.** Pressure is a scalar AR(1) and the County's gain is linear in it. The C4 counterexample does not depend on calibration. The C5 evidence and the efficiency table do.
4. **The R2-2 verdict depends on redactions.** DeSoto's Appendix 1 capacities are blank and the water need is a trade secret (`:986-987`). If Phase I capacity already exceeds what DWR rights support, the City's floor would in effect guarantee third-party-dependent water, and R2-2 would need re-reading. The data cannot rule this out.
5. **The sample is small and mostly drafts.** Every pattern here is motivation, not prevalence.
