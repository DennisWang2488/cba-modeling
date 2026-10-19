# Add-on 04: Long-term employment commitments as a flow

*Derivation note for the advisor. Base: `advisor_model_v0.tex` §5.2. Scripts: session scratchpad `emp.py` (outputs copied below). Date: 2026-10-18.*

**One change.** The commitment becomes a flow, local job-years, rather than a one-time standard: a stock of trained local workers builds with training, decays with attrition, and can be employed only up to the positions the project actually has.

## 0. Bottom line

The kill criterion is essentially met. Under full compliance, the three results below are known performance-measure results moved to the time dimension. First, a cumulative job-year requirement is a *congruent* measure and implements the first best with a single number. Second, a terminal-headcount check is incongruent: the best terminal check recovers exactly $\cos^2\varphi$ of the community's gap, where $\varphi$ is the angle between "weight in terminal stock" and "job-years generated" across training dates. That fraction is $3T/(2(2T-1))\ge 3/4$ without attrition and falls like $1/(\delta(2-\delta)T)$ with attrition. A referee would call this Feltham–Xie / Baker congruity, combined with Oyer and Courty–Marschke deadline gaming, applied to hiring. With linear training costs and a cap on positions there is a clean condition: a terminal check induces back-loading if and only if the developer's own value of a local job-year is below the cost of replacing attrition, $\theta<\kappa\delta$. The loss then equals $(s+\theta-\kappa\delta)$ times the positions open before checking starts. The comparative static specific to the clauses is therefore *when checking starts relative to when positions open* (phase-anchored versus project-wide commitment dates). That is a design observation, not a new mechanism. The clause data support the timing structure well, but they do not support the "local trained stock" part: no quantified local-hiring or training requirement with a remedy exists in the sample.

## 1. Setup change and clause motivation

### 1.1 Baseline

Section 3 (full compliance), not Section 4. No hidden effort is needed. The distortion comes from what the requirement *does not check*, not from what cannot be observed. The developer fully complies with whatever is checked and freely chooses everything that is left unchecked, which here is the hiring path between checks. As in Section 4, the jurisdiction anticipates the developer's private optimization. The parallel to $v\ge\pi$ is that society values a local job-year at $s+\theta$ and the developer at $\theta$, with $s>0$ the community's part.

### 1.2 Primitives (new)

| Symbol | Meaning |
|---|---|
| $t=1,\dots,T$ | operating years after an employment start date |
| $N_t$ | positions the project can staff in year $t$ (exogenous, project demand) |
| $S_t$ | stock of trained local workers at the start of $t$; $S_1$ given |
| $u_t\ge0$ | trainees started in $t$, available from $t+1$ ($t\le T-1$) |
| $\delta\in[0,1)$ | annual attrition of the stock; $q=1-\delta$ |
| $L_t=\min\{S_t,N_t\}$ | local employment; job-years $J=\sum_t L_t$ |
| $\theta$ | developer's private net value of a local job-year (can be $0$) |
| $s>0$ | community value of a local job-year (income opportunity) |
| $k u_t^2/2$ or $\kappa u_t$ | training cost, convex (§2.2) or linear (§2.3) |

Dynamics: $S_{t+1}=qS_t+u_t$. Social welfare is $(s+\theta)J-C(u)$; the developer's payoff is $\theta J-C(u)$. Trained workers beyond $N_t$ have no value in the model (spillovers to other employers are ignored).

Two derived quantities, for the case where the cap does not bind:
$$
D_n=\sum_{j=0}^{n-1}q^j=\frac{1-q^n}{\delta},\qquad w_t=q^{\,T-1-t}.
$$
A trainee started at $t$ generates $D_{T-t}$ job-years and contributes $w_t$ to the terminal stock $S_T$.

Three requirement types, each enforced by full compliance:

- **(T) terminal headcount:** $L_T\ge H$;
- **(Y) per-year:** $L_t\ge h_t$ for each checked $t$; "terminal at $\tau$, then maintain" means $h_t=N_t$ for $t\ge\tau$ and no check before $\tau$;
- **(C) cumulative:** $J\ge H_C$.

**Why the noise "correction" logic fails here.** In §3 of the base model a study measures $Z_1=(X-aw_0)^+$, correction closes it, and every alternative ends at the same standard; alternatives differ only in cost and delay. Here a terminal report also measures a shortfall $(H-L_T)^+$, and the clauses allow it to be "corrected" within a cure period (elpaso-118, 180 days; pima_acquisition-165, 60 days). But the job-years lost before $T$, $\sum_{t<T}(L^{FB}_t-L_t)$, cannot be recovered by any later action. The correction restores the measured standard, not the welfare. *[derived, trivial]*

### 1.3 Clause motivation

Statuses are from `projects_registry_v1.csv`. Only El Paso (executed) and Cedar Rapids QTS (approved) are confirmed in force. Cedar Google is a public agreement version whose signed copy is unverified. Pima's signature status is unverified. Warrenton is approved. St. Louis is a term sheet. Lancaster is a draft. Frederick was rejected and DeForest withdrawn. Counts below describe the sample and must not be read as prevalence.

**Terminal date, then maintain.**
- elpaso-050/051 (executed): "Within four (4) years following the Completion Deadline … at least fifty (50) Full-Time Jobs", then "maintain at least fifty (50) … during any remaining Grant Years".
- pima_acquisition-157/159 (unverified signature): "On or before the 84th month after the Closing Date … employ at least 75 FTE", then "maintain the New Positions for 2 years following the date on which Buyer first achieves" them. The maintenance window is anchored to the developer's own first-achievement date.
- warrenton-006 (approved): "within five years of each phase receiving its certification of occupancy, at least 35 new jobs".

**Per-year from a phase-anchored date.**
- cedar_qts_full-063 (approved): "Beginning no later than 12 months following completion of each Project Phase … continuing through the Termination Date … no less than 15 Full Time Employees".
- stlouis-005 (term sheet): an escalating per-year schedule, "25 in year 1, 50 in year 2, and 100 thereafter" for 20 years.

**Measurement within the year: snapshot versus average.**
- elpaso-061 and elpaso-053 (executed): headcount "as of December 31".
- cedar_qts_full-065 (approved): "the average monthly number of Full Time Employees … for the preceding twelve (12) month period".
- cedar_google-041 asks for both a count "as of the anniversary" and data "for the preceding twelve (12) month period"; which one governs is ambiguous.

**Attrition is acknowledged.** pima_acquisition-160: "A New Position will be considered maintained if the Buyer or Tenant is recruiting for such New Position after it is vacated."

**Remedies: per-year forfeiture, no clawback.**
- cedar_qts_full-158 and cedar_google-082: the next grant or rebate "is not owed" if the year's count is short.
- cedar_google-083: "Each Annual Certification … shall be considered separately".
- elpaso-121/122: 8 percentage points of the grant per missing job for 41–49 jobs; no grant below 41.
- elpaso-120: full grant again "if Company meets the Employment Commitment in the following years".
- elpaso-148/276/344: no repayment of grants or abatements already received.
- pima_acquisition-166/168/169: \$12,500 per position short, capped at \$250,000 per certificate and \$1,000,000 in aggregate.
- stlouis-006: \$2,000 per job short.

**Local hiring and training (the stock component).**
- Good-faith or plan-only: desoto-099 (approved, "commercially-reasonable efforts … provided, however, that the Developer shall have no obligation"); lancaster-079..082 (draft, a "Local Hiring Plan … with identified percentage goals", no numbers); stlouis-007 (term sheet, First-Source ordinance); stlouis_ord-023 (enacted, "good faith efforts").
- Training appears only in documents that never took effect: frederick-043 (rejected, \$14.5M "Workforce Development Training Center"); deforest-090 (withdrawn, trades-council agreement).
- The only residence restriction inside a counting rule is elpaso-240: remote employees count only if "Regional Residents" (within 50 miles, elpaso-020).

**False friend.** elpaso-052 says counted jobs "are cumulative", but it means summed *across phases*, not across years. No cumulative job-year requirement appears in the sample. Requirement (C) is **hypothetical**.

**What the files say versus what I infer.** Every quantified jobs requirement counts *total* qualifying-wage FTE, not local workers. *[inference]* Under a total-FTE requirement, training of locals is not incentivized at all when non-local hires are substitutes. So the "local trained stock" reading of $S_t$ is **hypothetical** for this sample. The mathematics below is unchanged if $S_t$ is read as "qualifying FTE on payroll", with hiring cost in place of training cost and turnover in place of attrition. That reading is supported by the clauses: pima_acquisition-160 and cedar_qts_full-065.

## 2. Results

### 2.1 Cumulative requirement is congruent

**Proposition 1.** Take any cost $C(\cdot)$, any $\delta$, and any caps $N_t$ ($L_t=\min\{S_t,N_t\}$), and let $u^{FB}$ maximize $(s+\theta)J(u)-C(u)$. Then the cumulative requirement $H_C=J(u^{FB})$ implements $u^{FB}$: $u^{FB}$ is optimal for the developer, and every developer optimum is first-best optimal. The same holds for any requirement whose feasible set contains $u^{FB}$ and lies inside $\{J\ge J^{FB}\}$; the per-year schedule $h_t=L^{FB}_t$ is one example.

*Proof.* $u^{FB}$ is feasible. For any feasible $u$,
$$
\theta J(u)-C(u)=[(s+\theta)J(u)-C(u)]-sJ(u)\le[(s+\theta)J^{FB}-C(u^{FB})]-sJ^{FB}=\theta J^{FB}-C(u^{FB}).
$$
The inequality uses first-best optimality and $J(u)\ge J^{FB}$ with $s>0$. Equality forces $J(u)=J^{FB}$ and first-best optimality of $u$. $\square$

*Status: derived; standard.* A measure that is a monotone transform of the principal's objective is perfectly congruent. Note that no concavity is needed.

### 2.2 Terminal check: back-loading and the congruity fraction (convex cost, cap slack)

Assume $C=\sum k u_t^2/2$ and that $N_t$ never binds.

**Proposition 2.**
(a) The first-best path is $u^{FB}_t=(s+\theta)D_{T-t}/k$, strictly decreasing in $t$: training is front-loaded.
(b) Under (T), the developer's path is $u^{T}_t=(\theta D_{T-t}+\lambda w_t)/k$ with $\lambda\ge0$. When $\theta=0$ the path is proportional to $w_t=q^{T-1-t}$: flat if $\delta=0$ and strictly increasing (absolute back-loading) if $\delta>0$.
(c) At the best $H$, $\lambda^*=s\sum_t D_{T-t}w_t/\sum_t w_t^2$. For $T\ge3$, $u^T_t-u^{FB}_t$ is strictly increasing in $t$ and changes sign once (negative early, positive late). This *relative* back-loading holds for every $\delta\ge0$ and $\theta\ge0$.
(d) The welfare loss of the best terminal check is
$$
W^{FB}-W^{T}=\frac{s^2}{2k}\Big(\sum_t D_{T-t}^2\Big)\big(1-\cos^2\varphi\big),\qquad
\cos^2\varphi=\frac{(\sum_t D_{T-t}w_t)^2}{\sum_t D_{T-t}^2\sum_t w_t^2},
$$
and it does not depend on $\theta$. With no requirement the loss is $\frac{s^2}{2k}\sum D^2$, so the best terminal check closes exactly the fraction $\cos^2\varphi$ of the gap.
(e) $\cos^2\varphi=1$ iff $T=2$. If $\delta=0$, $\cos^2\varphi=3T/(2(2T-1))$, which decreases to $3/4$. If $\delta>0$, $\cos^2\varphi\sim 1/(\delta(2-\delta)T)\to0$.

*Proof.*
(a), (b): the problems are strictly concave quadratic programs. The KKT conditions give the stated linear forms, which are positive, so the non-negativity constraints are slack.
(c): The planner chooses $H$, which is equivalent to choosing $\lambda$. Substituting $u=(\theta D+\lambda w)/k$ gives
$$
kW(\lambda)=(s\theta+\theta^2/2)\sum D^2+\lambda s\sum Dw-\tfrac12\lambda^2\sum w^2,
$$
maximized at $\lambda^*$. The difference $k(u^T_t-u^{FB}_t)=\lambda^*w_t-sD_{T-t}$ is strictly increasing because $w_t$ is weakly increasing and $D_{T-t}$ strictly decreasing. Its $w$-weighted sum is $\lambda^*\sum w^2-s\sum Dw=0$, so it changes sign.
(d): Substitute $\lambda^*$ and compare with $kW^{FB}=\frac12(s+\theta)^2\sum D^2$. The $\theta$ terms cancel.
(e): Cauchy–Schwarz gives equality iff $w\propto D$, which is impossible when one vector has length $\ge2$ and is weakly increasing while the other is strictly decreasing. For $\delta=0$, $w_t=1$ and $D_n=n$, so $\sum Dw=T(T-1)/2$, $\sum w^2=T-1$, $\sum D^2=(T-1)T(2T-1)/6$. For $\delta>0$, $\sum Dw\to1/(\delta^2(2-\delta))$ and $\sum w^2\to1/(\delta(2-\delta))$, while $\sum D^2=T/\delta^2+O(1)$. $\square$

Job-years also fall: $J^T-J^{FB}=\frac{s}{k}\big[(\sum Dw)^2/\sum w^2-\sum D^2\big]<0$.

*Status: (a)–(d) derived, close to standard (Feltham–Xie congruity with a geometric weight vector); (e) derived, a routine computation. The $\delta=0$ floor of $3/4$ and the $1/(\delta T)$ decay are the only quantitatively specific content.*

**Answer to "when does a terminal check induce back-loading?" (convex case).** Relative to the first best, always, whenever $T\ge3$. In absolute terms (an increasing path), when $\delta>0$ and $\theta$ is small relative to $\lambda^*$. The *cost* of back-loading is small without attrition (the check closes at least 3/4 of the gap) and becomes large with attrition over long horizons. The 20-year rebate terms in cedar_google-084 and stlouis-005 are long horizons in this sense.

### 2.3 Linear training cost with a cap: an exact threshold and the check-start date

Assume $C=\kappa\sum u_t$, $S_1=0$, $N_1=0$, $N_t$ nondecreasing, and $s+\theta\ge\kappa$.

**Lemma (training accounting).** $\sum_{t=1}^{T-1}u_t=S_T+\delta\sum_{t=2}^{T-1}S_t$. This follows by telescoping $S_{t+1}-S_t=u_t-\delta S_t$. Since $S_t\ge L_t$,
$$
(\text{value } V)\cdot J-C\ \le\ (V-\kappa)L_T+(V-\kappa\delta)\sum_{t=2}^{T-1}L_t,
$$
with equality on paths where $S_t=L_t$.

**Proposition 3.**
(a) The first best fills every position: $L_t=N_t$ for $t\ge2$.
(b) Under the check "per-year $h_t=N_t$ from $\tau$ on" (with $\tau=T$ the pure terminal check), if $\theta<\kappa\delta$ the developer employs no locals before $\tau$ and trains $N_\tau$ in year $\tau-1$. The welfare loss is
$$
W^{FB}-W^{(\tau)}=(s+\theta-\kappa\delta)\sum_{t=2}^{\tau-1}N_t .
$$
(c) If $\kappa\delta<\theta$ ($\le\kappa$), the developer fills the pre-check positions voluntarily and the loss is zero.

So a terminal check induces back-loading **if and only if** $\theta<\kappa\delta$: the developer's private value of a local job-year is below the cost of replacing attrition.

*Proof.* Apply the Lemma with $V=s+\theta$. Both coefficients are $\ge0$, and the fill-to-cap path is feasible ($u_t=N_{t+1}-qN_t\ge0$) with $S=L$, so (a) holds. For the developer, $V=\theta$. Before $\tau$ the coefficient $\theta-\kappa\delta$ is negative, so $L_t=0$ there. From $\tau$ on, $L_t=N_t$ is required, and the bound is attained by training $N_\tau$ at $\tau-1$ and replacing attrition afterwards. Subtracting the two attained values gives (b). (c) follows from the sign of the same coefficient. $\square$

*Status: derived and checked by LP; close to standard (a deadline effect with a linear-cost threshold).*

**Corollary (check-start date, clause-specific).** The loss is proportional to the positions that exist *before checking starts*. Two consequences:
- A check that starts 12 months after each phase is completed (cedar_qts_full-063) loses at most the positions opened in that 12-month window, phase by phase.
- A single project-wide date (elpaso-050: four years after the Completion Deadline; pima_acquisition-157: month 84) loses every position opened before that date.

If positions appear only at the check date ($N_t=0$ for $t<\tau$), a terminal check costs nothing. *[inference]* Late commitment dates are harmless exactly when operating staff are hired late anyway; the clauses do not say whether that is the case.

*Status: derived (within the model); possibly new only as a clause-design observation, not as a mechanism.*

### 2.4 Remarks beyond the one change

**R1 (snapshot vs average).** Apply Proposition 2 or 3 to sub-annual periods. A Dec-31 snapshot (elpaso-061) is a terminal check inside each year, while a monthly average (cedar_qts_full-065) is cumulative inside each year. *Status: conjecture by analogy; the size of the gap depends on within-year hiring and separation costs, which the model omits.*

**R2 (cure periods).** A cure period after a failed check (elpaso-118: 180 days; pima_acquisition-165: 60 days) moves the effective check date later. By Proposition 3 it raises the loss by $(s+\theta-\kappa\delta)$ times the positions open during the cure window. *Status: derived within the model.*

**R3 (per-job penalties instead of full compliance; this is a second change).** Suppose enforcement is a penalty $p$ per job-year short (stlouis-006; pima_acquisition-166 is per position per 6-month certificate). The developer then acts like a planner with value $\theta+p$. By the Lemma, filling every position requires $\theta+p\ge\kappa$, because the last-year trainee yields only one job-year. Covering attrition, $\kappa\delta$, is not enough. The LP confirms this: $p=0.59$ leaves year 6 underfilled, while $p=0.61$ fills it ($\kappa=0.6$). Pima's \$250,000 cap per certificate equals $20\times\$12{,}500$, so the marginal penalty is zero beyond 20 positions short. *[inference]* El Paso's cliff below 41 jobs and Pima's cap both create non-convex penalties that can induce all-or-nothing compliance. *Status: derived for linear $p$; conjecture for the caps and cliffs.*

**R4 (clawback vs forfeiture).** With no discounting and no limited liability, only *what is measured* matters (per-year versus terminal), not *when it is settled*. A clawback keyed to past per-year shortfalls is a per-year check settled late. A clawback keyed to the terminal headcount is still a terminal check. The no-repayment clauses (elpaso-148/276/344) are therefore harmless in this model, because El Paso already checks each year after the commitment date. *Status: derived, trivial. Settlement timing matters once the project company has limited liability, which is outside this note.*

## 3. Numerical example

These are constructed numbers, not calibrated.

**Convex case** ($T=6$, $s=k=1$). Paths are $u_1,\dots,u_5$; loss and fraction are computed against the first best. "Brute force" is a grid search over $H$ combined with a numerical solve of the developer's problem.

| $\delta$ | $\theta$ | $u^{FB}$ | $u^{T}$ at best $H$ | $W^{FB}$ | $W^T$ | loss (closed form) | fraction closed $=\cos^2\varphi$ |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 5, 4, 3, 2, 1 | 3, 3, 3, 3, 3 | 27.50 | 22.50 | 5.000 (5.000) | 0.818 |
| 0 | 0.5 | 7.5, 6, 4.5, 3, 1.5 | 5.5, 5, 4.5, 4, 3.5 | 61.88 | 56.88 | 5.000 (5.000) | 0.818 |
| 0.15 | 0 | 3.71, 3.19, 2.57, 1.85, 1.00 | 1.50, 1.77, 2.08, 2.45, 2.88 | 17.47 | 11.97 | 5.504 (5.504) | 0.685 |
| 0.15 | 0.5 | 5.56, 4.78, 3.86, 2.78, 1.50 | 3.36, 3.36, 3.36, 3.37, 3.38 | 39.32 | 33.81 | 5.504 (5.504) | 0.685 |
| 0.3 | 0 | 2.77, 2.53, 2.19, 1.70, 1.00 | 0.61, 0.86, 1.23, 1.76, 2.52 | 11.40 | 6.04 | 5.356 (5.356) | 0.530 |

Grid search reproduces $W^T$ and $H^*$ in every row. The loss is identical across $\theta$, as Proposition 2(d) states. Under the cumulative requirement ($\delta=0.15$, $\theta=0.3$), the developer's path equals the first best to four decimals (Proposition 1).

**$\cos^2\varphi$ by horizon:**

| $T$ | $\delta=0$ | $0.05$ | $0.15$ | $0.30$ |
|---|---|---|---|---|
| 3 | 0.900 | 0.891 | 0.869 | 0.828 |
| 6 | 0.818 | 0.778 | 0.685 | 0.530 |
| 10 | 0.789 | 0.708 | 0.526 | 0.312 |
| 20 | 0.769 | 0.582 | 0.282 | 0.128 |
| 100 | 0.754 | 0.142 | 0.040 | 0.021 |

The $\delta=0$ column matches $3T/(2(2T-1))$ exactly. The ratio of $\cos^2\varphi$ to $1/(\delta(2-\delta)T)$ is 1.006, 1.002 and 1.001 at $T=5000$.

**Linear case with a cap** (LP; $s=1$, $\theta=0$, $\kappa=0.6$, $\delta=0.2$, $T=6$; so $s+\theta-\kappa\delta=0.88$).

| Positions $N_t$ | First-best $L$ | Terminal-check $L$ | Loss (closed form) | From $\tau=4$: loss (closed form) |
|---|---|---|---|---|
| 0, 20, 20, 50, 50, 50 | = $N$ ($W$=143.2) | 0, 0, 0, 0, 0, 50 ($W$=20.0) | 123.2 (123.2) | 35.2 (35.2) |
| 0, 0, 0, 0, 0, 50 | = $N$ ($W$=20.0) | same | 0 (0) | 0 (0) |
| 0, 50, 50, 50, 50, 50 | = $N$ ($W$=196.0) | 0, …, 0, 50 | 176.0 (176.0) | 88.0 (88.0) |

The cumulative requirement reproduces the first best in all three rows. The threshold for the first row, with $\kappa\delta=0.12$:
- $\theta=0.10$ or $0.11$: the terminal-check path is $0,0,0,0,0,50$.
- $\theta=0.13$ or $0.20$: the terminal-check path is $0,20,20,50,50,50$.

## 4. Novelty verdict

| Result | Nearest known result | Source and reading status | Label |
|---|---|---|---|
| P1: cumulative = congruent, implements FB | Perfectly aligned measure gives no distortion | Baker (1992) *JPE* 100(3); Feltham & Xie (1994) *Accounting Review* 69(3); Holmström & Milgrom (1991) *JLEO* 7. All from memory, unverified. | standard |
| P2: terminal check, $\cos^2\varphi$ fraction | Congruity as the angle between the measure's and the objective's sensitivity vectors | Feltham & Xie (1994); Datar, Kulp & Lambert (2001) *J. Accounting Research* 39(1). From memory, unverified. | close to standard; the asymptotics are routine |
| P2(b)/(c), P3: back-loading under a deadline | Fiscal-year-end and deadline effects in nonlinear contracts; gaming of termination-date performance standards in **job-training** programs (JTPA) | Oyer (1998) *QJE* 113(1); Courty & Marschke (2004) *J. Labor Econ.* 22(1); Heckman, Heinrich & Smith (2002) *J. Human Resources* 37(4). From memory, unverified. | standard (Courty–Marschke is almost the same setting) |
| Stock with attrition and training | Workforce planning with learning and turnover | Gans & Zhou (2002) *Operations Research* 50(6); Bordoloi & Matsuo (2001) *EJOR* 130(1). From memory, unverified. | standard building block |
| Dynamic incentives, back-loading in OR/OM | Back-loading of payments in dynamic contracts; performance-based dynamic contracts | Chen, Sun & Xiao (2020) *OR* 68(5): read through `lit/reports/12_advisor_lit_notes.md` notes (notes-level, full text not reread). Plambeck & Zenios (2000) *MSOM* 2(3): from memory, unverified. | different mechanism (payment back-loading, not action back-loading) |
| R3: per-unit vs all-or-nothing payments | Simple contracts for a public principal paying for a private commitment | Li, Ashlagi & Lo (2023) *MS* 69(12): abstract-level, via `lit/lit-search/lit-search-categorized.md` | adjacent; not derived here |

**Would a referee say "this is X applied to noise"?** Not noise, but yes: "this is Courty–Marschke / Oyer deadline gaming plus Feltham–Xie congruity, applied to jobs clauses." Courty and Marschke is about job-training performance standards measured at a termination date, which is the same object. The noise-to-employment translation adds nothing beyond the observation in §1.2 that correction cannot restore lost flows.

**What is specific to data-center agreements?** Little in the mechanism. Three things are specific in the clause design:
1. The commitment date is anchored either to phase completion (cedar_qts_full-063, warrenton-006) or to a single project-wide date (elpaso-050, pima_acquisition-157). Proposition 3 prices that choice: the loss is the positions open before checking starts, times $(s+\theta-\kappa\delta)$.
2. The same agreements mix snapshot and average counting (elpaso-061 versus cedar_qts_full-065).
3. Operating positions are few and arrive late relative to construction employment (the advisor doc cites Meta's company projections). That makes the terminal-check loss small whenever positions open late, which is plausibly the common case. *[inference, not in clause data]*

In short, the employment add-on is more useful as a *motivating remark* ("clauses check the wrong functional of the path, and phase anchoring partly fixes it") than as a contribution.

## 5. What would change the verdict

- **Endogenous check date.** cedar_qts_full-063 anchors the check to "completion of each Project Phase", and pima_acquisition-159 anchors maintenance to "first achieves". If the developer controls completion timing, a check anchored to completion lets it delay the check by delaying certification. That would tie into the base model's opening-delay trade-off ($v$, $\pi$, $\beta$). It is the one direction where an interaction with the noise model's timing could be new. *Conjecture, not derived.*
- **Non-convex remedies.** El Paso's cliff below 41 jobs, Pima's per-certificate cap, and Cedar's all-or-nothing payment are non-convex penalties. Combined with stock dynamics, they could produce bunching or exit results closer to Li–Ashlagi–Lo than to Courty–Marschke. This needs a second change (dropping full compliance).
- **Skill transfer from construction to operations.** Construction peaks are large and operating jobs are few. If construction-phase training builds a stock usable in operations only partially, the timing trade-off becomes an allocation between two pools, as §5.2 of the advisor doc suggests. No clause in the sample links the two. **Hypothetical.**
- **Private information about $\theta$.** If the developer knows its own staffing need, the choice between a terminal and a per-year check becomes a screening problem. That could produce a menu result, but it is not derived here.
- **Data I cannot rule out.** Every executed or approved agreement here counts total FTE. If later agreements add quantified local-hiring or training requirements with remedies, the stock component stops being hypothetical, though the results would not change. The sample is small and mostly drafts, so it supports none of the prevalence claims.
