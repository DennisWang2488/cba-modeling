# A stylized model of a city's data-center agreement

Version 1, 23 September 2026. No fairness, no uncertainty, no enforcement. The purpose is to write down the smallest model the clause data supports and state what it does and does not say.

## 1. Setup

A data center will be built at a given site with a given size. The city negotiates one agreement with the developer.

**Residents.** There are groups $g = 1, \dots, G$ (for example, by distance from the site). Group $g$ has $n_g > 0$ residents. Write $N = \sum_g n_g$.

**Mitigation.** The city chooses a mitigation level $m \ge 0$: one number that stands for how much the developer must do to reduce harm (quieter equipment, less water, cleaner power, larger buffers). Mitigation is non-rival: every group enjoys the same $m$. It costs the developer $C(m)$.

**Transfers.** The city also chooses a cash transfer $t_g \ge 0$ per resident of group $g$, paid by the developer.

**Payoffs.** A resident of group $g$ gets

$$U_g = -d_g + a_g\, m + t_g ,$$

where $d_g$ is the harm per resident with no mitigation and $a_g \ge 0$ is how much one unit of mitigation reduces that harm.

**Developer.** The developer signs any agreement whose total cost is at most $K$:

$$C(m) + \sum_g n_g t_g \le K .$$

**City's problem.**

$$\max_{m \ge 0,\ t \ge 0}\ W(m,t) = \sum_g n_g U_g \quad \text{subject to} \quad C(m) + \sum_g n_g t_g \le K. \tag{P}$$

Write $A = \sum_g n_g a_g$ for the total marginal benefit of mitigation across all residents.

## 2. Assumptions

- **A1 (fixed project).** Location, size and timing of the data center are given.
- **A2 (one mitigation index).** All standards are collapsed into one non-rival level $m$.
- **A3 (quasi-linear payoffs).** $U_g$ is linear in $m$ and in cash; $d_g$ and $a_g \ge 0$ are known constants.
- **A4 (reduced-form participation).** The developer accepts any package costing at most $K$, with $K \ge 0$ given. The developer's surplus does not enter the city's objective.
- **A5 (equal weights).** The city maximizes the unweighted sum of resident payoffs.
- **A6 (city allocates).** The city chooses both $m$ and every $t_g$.
- **A7 (full compliance).** Whatever is agreed is delivered; there is no verification or enforcement problem.
- **A8 (static, certain).** One period; no uncertainty about harm, cost or construction.
- **A9 (cost).** $C$ is continuously differentiable and strictly convex, with $C(0) = 0$, $C'(m) > 0$ for $m > 0$, and $C'(0) < A < \lim_{m\to\infty} C'(m)$.
- **A10 (no charges on residents).** $t_g \ge 0$ for every $g$.

A9 guarantees a unique $m^\circ > 0$ with $C'(m^\circ) = A$.

## 3. Results

**Lemma (the budget binds).** At any solution of (P), $C(m) + \sum_g n_g t_g = K$.

*Proof.* If the budget had slack $s > 0$, raising any one $t_g$ by $s / n_g$ keeps the package feasible and raises $W$ by $s > 0$. $\square$

Using the lemma, $\sum_g n_g t_g = K - C(m)$, so on the feasible set

$$W(m) = \sum_g n_g (a_g m - d_g) + K - C(m) = A\,m - \sum_g n_g d_g + K - C(m), \qquad 0 \le m \le \bar m, \tag{1}$$

where $\bar m = C^{-1}(K)$ is the largest mitigation level the budget can pay for (transfers then zero).

**Proposition 1 (Samuelson rule).** Under A1 to A10 the optimal mitigation level is

$$m^* = \min\{m^\circ,\ \bar m\}, \qquad \text{where } C'(m^\circ) = \sum_g n_g a_g .$$

When the budget does not bind on mitigation ($C(m^\circ) \le K$), mitigation is set where its marginal cost equals the sum of marginal benefits across all residents.

*Proof.* By (1), $W'(m) = A - C'(m)$ and $W''(m) = -C''(m) < 0$, so $W$ is strictly concave on $[0, \bar m]$. By A9, $W'(0) > 0$ and $W'(m^\circ) = 0$. If $m^\circ \le \bar m$, the interior point $m^\circ$ is the unique maximizer. If $m^\circ > \bar m$, then $W'(m) > 0$ on $[0, \bar m]$, so the maximum is at the corner $\bar m$, where all of $K$ goes to mitigation and every $t_g = 0$. $\square$

The rule is Samuelson's (1954) condition for a public good: $m$ is non-rival, so its marginal benefit is summed over everyone who enjoys it, and payoffs are quasi-linear, so each benefit is measured in dollars.

**Proposition 2 (transfer neutrality).** Under A1 to A10:

1. $m^*$ does not depend on how the remaining budget $R^* = K - C(m^*)$ is split among groups. Every $t \ge 0$ with $\sum_g n_g t_g = R^*$ is optimal, and all give the same welfare $W^*$.
2. $m^*$ does not depend on the harms $d_g$, and it depends on the benefits $a_g$ only through their population-weighted sum $A$.
3. When the budget does not bind on mitigation ($m^* = m^\circ$), $m^*$ does not depend on $K$; a larger $K$ only enlarges the transfers.

*Proof.* (1) $W$ depends on $t$ only through $\sum_g n_g t_g$, which the lemma fixes at $K - C(m)$ for each $m$. So the choice of $m$ in (1) never involves the split, and any split of $R^*$ that satisfies $t \ge 0$ gives the same $W^*$. (2) In (1), $d_g$ enters only through the constant $\sum_g n_g d_g$, and $a_g$ only through $A$. Neither the constant nor any change in $a_g$ that leaves $A$ unchanged moves the maximizer. (3) $K$ enters (1) as a constant and through the bound $\bar m$; when $m^\circ \le \bar m$, the bound is slack and $m^* = m^\circ$ satisfies $C'(m^\circ) = A$, which does not contain $K$. $\square$

**What neutrality rests on.** Part 1 uses A3 (cash is valued one for one by every resident) and A5 (every resident's dollar counts the same). If either fails, the split of cash is no longer free and in general $m^*$ moves with it. That is where later versions of the model begin; this note does not take them up.

**Example.** Two groups of one resident each. Group 1 lives next to the site: $d_1 = 8$, $a_1 = 1$. Group 2 lives farther away: $d_2 = 0$, $a_2 = 3$. Let $C(m) = m^2$ and $K = 8$. Then $A = 4$, so $2m^\circ = 4$ and $m^\circ = 2$, costing 4 of the budget of 8. Since $\bar m = \sqrt 8 > 2$, $m^* = 2$. The remaining 4 can be split in any way. Welfare is $(-8 + 2) + (0 + 6) + 4 = 4$.

## 4. From the clause data to the model

The candidate decision variables are listed in `dataset/decision_variables_v1.csv` (24 rows, built by `dataset/build_decision_variables.py` from `clauses_v1.1.csv`). Mapping each to this model: the six standards (water use or source, DV01; noise, DV02; cooling technology, DV03; clean-energy share, DV04; backup generators, DV05; buffers, setbacks and screening, DV06) all become the single mitigation index $m$ (A2 is exactly this simplification). Lump-sum and annual community payments (DV09, DV10) become the transfer total $\sum_g n_g t_g$, and who allocates the money (DV13) becomes the question of who picks the split $t_g$. The model assumes the city does (A6), while in the data the local government allocates in Festus, Middlesex, Frederick and Cedar Rapids Google, and the developer allocates in Pima County. Everything else is **not in the small model yet**: jobs and hiring commitments (DV07, a second benefit term); minimum investment and build-out (DV08) and payment bases per MW, square foot or building (DV11), both of which need project size, which A1 fixes; the in-lieu price for falling short of a standard (DV12, a price $p$ on shortfall below $m$, of which the data has four cases); tax abatements and rebates given by the city (DV14, a subsidy that would make $K$ partly a city choice); PILOTs, fees and fiscal cost sharing (DV15, money to the city budget rather than to a resident group); payment triggers tied to construction, occupancy or phases (DV16, the planned phase extension); reporting and inspection (DV17, DV18, a detection probability, excluded by A7); security instruments (DV19, a deposit, planned for step 2); cure periods, penalties and termination rights (DV20 to DV22, excluded by A7); the agreement term (DV23, excluded by A8); and assignment rules (DV24).

| Variable | Clause class | Model symbol |
|---|---|---|
| DV01 to DV06: water, noise, cooling, clean energy, generators, buffers | standard | $m$ (one index) |
| DV09, DV10: community fund, annual community payment | payment | $\sum_g n_g t_g$ |
| DV13: who allocates the community money | governance / payment | who chooses $t_g$ (the city, by A6) |
| DV07: jobs and hiring | standard / payment | not in the small model yet |
| DV08: minimum investment, build-out | standard | not in the small model yet (size fixed by A1) |
| DV11: payment per MW, square foot or building | payment | not in the small model yet (size fixed by A1) |
| DV12: in-lieu price for falling short of a standard | payment (in lieu) | not in the small model yet ($p$) |
| DV14: tax abatement, TIF, rebate | payment / governance | not in the small model yet (would move $K$) |
| DV15: PILOT, fees, fiscal cost sharing | payment | not in the small model yet |
| DV16: payment trigger (construction, occupancy, phase) | payment | not in the small model yet (phase extension) |
| DV17, DV18: reporting, inspection, audit | verification | not in the small model yet (A7) |
| DV19: letter of credit, bond, escrow | consequence | not in the small model yet (deposit, phase extension) |
| DV20 to DV22: cure period, penalty, termination | consequence | not in the small model yet (A7) |
| DV23: agreement term | governance | not in the small model yet (A8) |
| DV24: assignment and successors | governance | not in the small model yet |

**One caution from the data.** Under the revised control rule ("who can change this number in the next contract?"), most numbers in these agreements are *negotiated*: the city proposes them, but the developer must agree. In the model this is what A4 stands in for: the city's choice of $(m, t)$ is bounded by what the developer accepts, summarized by $K$.

## 5. What version 2 will add (structure only, no results yet)

The clause data point to one extension before anything else. Payments are released as construction phases complete (DV16), most agreements hold a letter of credit, bond or escrow as security (DV19), and Pima's donation is paid "commensurate with each phase". Version 2 therefore replaces A8 with a two-stage structure:

- **Stage 0 (signing).** The city chooses the mitigation level $m$, a payment schedule $y_1, \dots, y_P$ to be released when phases $1, \dots, P$ are completed, and a security deposit $e$ the developer posts up front.
- **Uncertainty.** The number of phases actually completed, $N \in \{0, \dots, P\}$, is random; the developer may stop early or default.
- **Stage 1 (after observing $N$).** Payments $y_1, \dots, y_N$ are released; if the developer stops, the deposit covers unpaid obligations up to $e$.

The city maximizes expected resident welfare subject to the same participation bound $K$. Two results are expected: the deposit $e^*$ is a newsvendor fractile of the distribution of $N$, and the payment schedule that is optimal among simple per-phase rules is affine in completed phases. A robust version, in which the city knows only a range for $N$, is planned after that; it is where the case for simple contingent clauses is likely to be strongest. Verification, penalties and fairness stay out of version 2.

## Reference

Samuelson, P. A. (1954). The pure theory of public expenditure. *Review of Economics and Statistics* 36(4), 387–389.
