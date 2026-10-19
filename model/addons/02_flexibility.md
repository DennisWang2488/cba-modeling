# Add-on 02 — Interim operating restriction (load cap / curtailment) as protection pending correction

**One change.** When the post-construction study finds a shortfall $Z_1>0$, the facility may open at once under an enforceable temporary operating restriction that removes the exceedance, at a per-day cost to the developer, until the physical correction is complete; otherwise the Section 3/4 model of `advisor_model_v0.tex` is unchanged.

**Baseline used.** Section 4 (hidden effort $e$, cost $k_je^2/2$). Section 3 (full compliance) is reported as the special case $e\equiv1$ (Proposition 1), because the question asks how the option interacts with effort.

**Component status: hypothetical.** No clause in `dataset/clauses_v1.1.csv` provides interim operation under a load cap pending noise (or any other) mitigation. Neighbouring clauses exist (§1.2).

---

## 0. Bottom line

Allowing interim curtailment does two things. It cuts the social cost of a shortfall from $\gamma+v\beta$ to $\gamma+\sigma\beta$ per dB. It also cuts the developer's private cost from $\gamma+\pi\beta$ to $\gamma+\psi\beta$, so effort on a hard package falls. Under full compliance the total gain is at least the direct effect, and the jurisdiction moves weakly to smaller packages (derived, standard). Under hidden effort the incentive effect on a fixed package hurts if and only if $b_c>(\pi-\psi)/2$ (interior effort). Here $b_c$ is the community's per-day loss during curtailed operation and $\pi-\psi$ is the developer's per-day saving from opening under the cap. When it hurts, allowing curtailment can *raise* minimized social cost. With the Section 4 numbers ($\psi=0.5$, $b_c=b=2$) cost rises from 0.86 to 1.01, and the optimal package switches from strong to moderate (numerical). Blunt verdict: this is the Section 4 reversal mechanism applied to a second instrument (ex post relief dulls ex ante effort). It also has the standard time-inconsistency corollary: the jurisdiction would grant the relief ex post. A referee would call it standard. Two further facts weaken the harmful case. A per-day interim fee $\tau=\pi-\psi$ paid to the community removes the incentive loss entirely. And clause evidence suggests $b_c$ is small: several host fees start at the certificate of occupancy, not with load. The only piece I would call possibly specific is the map from *how community benefits are triggered* (CO date vs. actual load) to whether interim operation is benign. That is an [inference] from clause wording, not a result about data centers as such. Recommendation [inference]: at most a remark inside Section 4, not a standalone add-on.

---

## 1. Setup change and clause motivation

### 1.1 Model

Everything in Section 4 is kept: package $j$ with $(a_j,c_j,d_j,k_j)$; hidden effort $e\in[0,1]$, cost $k_je^2/2$; success with probability $e$; $A_j=\mathbb E[\min\{X,a_j\}]$; $\mathbb E[Z_1\mid j,e]=\mathbb E[X]-eA_j$. Correction is mandatory and full ($w_1=Z_1$), at cost $\gamma$ and duration $\beta$ per dB. Social and private per-day delay losses are $v\ge\pi$, with $b=v-\pi$ the community's per-day delay loss.

New element. The agreement either forbids (regime $N$, the baseline) or allows (regime $F$) the following. If $Z_1>0$, the developer may open at the scheduled date $T_0+d_j$ under an enforceable restriction $R$ (load cap / curtailment) that keeps the receptor at or below the standard. It stays in force for the $\beta Z_1$ days of physical correction. Assumptions:

- (F1) $R$ fully removes the exceedance and is verifiable, so operating-period noise harm is still zero, as in the baseline.
- (F2) Correction proceeds in parallel at the same cost $\gamma$ and speed $\beta$.
- (F3) Per curtailed day the developer loses $\psi\in[0,\pi)$ relative to full operation. Society loses $\sigma=\psi+b_c$, where $b_c\in[0,b]$ is the community's per-day loss relative to full operation. Curtailed operation is better than closure for both: $\psi<\pi$, $\sigma\le\psi+b<v$.
- (F4) The per-day cost does not depend on $Z_1$. (A deeper cap for a larger exceedance would make $\psi$ increase in $Z_1$; see §5.)

Under (F3) the developer always uses the option when it is allowed and $Z_1>0$. Write the per-dB marginal costs of residual need:

$$g_p^N=\gamma+\pi\beta,\quad g_s^N=\gamma+v\beta,\qquad g_p^F=\gamma+\psi\beta,\quad g_s^F=\gamma+\sigma\beta .$$

Both fall under $F$: $g_p^N-g_p^F=(\pi-\psi)\beta$ and $g_s^N-g_s^F=(v-\sigma)\beta=[(\pi-\psi)+(b-b_c)]\beta$.

Developer: $e_j^R=\min\{1,\,g_p^RA_j/k_j\}$ (Section 4, eq. (effort), with $g_p^R$ in place of $\gamma+\pi\beta$).
Jurisdiction, regime $R\in\{N,F\}$:
$$C_j^R=c_j+vd_j+\tfrac{k_j}{2}(e_j^R)^2+g_s^R\,(\mathbb E[X]-e_j^RA_j),\qquad C_0^R=g_s^R\,\mathbb E[X].$$

**Direct effect** of allowing $F$ for package $j$ is the saving at unchanged package and effort, $D_j=(v-\sigma)\beta\,(\mathbb E[X]-e_j^NA_j)$. **Indirect (incentive) effect** is $I_j=C_j^F(e_j^F)-C_j^F(e_j^N)$. By construction $C_j^F-C_j^N=-D_j+I_j$.

### 1.2 What the clause file contains (search done before deriving)

Search terms: curtail*, load cap, MW/megawatt, demand response, interruptib*, flexib*, temporary/partial/conditional certificate of occupancy, "until/pending mitigation/correction", operating restriction, cease/suspend operation, hours of operation, generator testing, interim, temporar*. Results, grouped:

**(a) The one actual load cap — grid-motivated, fixed-term, not interim.**
`loudoun_crossmill-072` (Rezoning proffers, Loudoun County, status "Approved 5-4"): power usage "restricted to no more than 300 megawatts … during times of peak grid usage … for a period of five years". This is an enforceable operating restriction, and the only quantitative load cap found. It protects the grid at peak times, not a residential receptor, and it is not tied to completing any mitigation.

**(b) Physical mitigation must be finished before the CO; no interim operation.** This is the baseline regime $N$.
- `loudoun_crossmill-051` (same proffers, approved): noise mitigation measures "installed prior to the first certificate of occupancy". `-049`/`-052`: if the pre-/post-construction noise study exceeds 55 dB(A), "noise mitigation measures shall be required to achieve conformance". `-048`: post-construction study within 6 months after each CO. [inference: the post-construction study comes *after* the CO, so the Loudoun proffers in fact let the building operate while the post-CO study and any correction run, with no stated interim restriction. This is closer to "operate without protection" than to either $N$ or $F$.]
- `frye-004`/`-005` (Development agreement, Chandler, approved): water-based cooling must be removed "before the City will issue a certificate of occupancy", and "The City will not issue a temporary certificate of occupancy … if the Water-Based Cooling Systems have not been fully removed, regardless of circumstances that may arise that are outside the control of Developer." This is an explicit pre-commitment *not* to grant interim occupancy. It is the clause analogue of Proposition 4.
- `cedar_qts_full-216` (approved): "The City may withhold the Certificate of Occupancy". `loudoun_crossmill-007`: CO "shall not be issued until" listed prerequisites are documented.

**(c) Temporary CO as an interim stage — for exogenous delays, with security.**
- `dekalb_vector-048` (Annexation & development agreement, adopted): "Temporary occupancy certificates shall be granted when each building is substantially completed if weather and seasonable changes prevent the installation of landscaping, … provided that the Company complies with the bonding … requirements". [inference: interim occupancy is granted when the cause of delay is not under the developer's control (weather) and is backed by a bond. That is the case where Proposition 2's incentive cost is absent.]
- `lancaster-036` (CBA, public PDF is a draft; signing unverified): obligations apply "following receipt of a temporary certificate of occupancy … but prior to … a permanent certificate of occupancy", which shows the TCO→CO interval is a recognised contract stage.
- `elpaso-006`: "Completion Date" counts a "temporary or permanent certificate of occupancy" (definition only).

**(d) Interim operation with developer compensation, pending permanent infrastructure.**
`desoto-263` (Development agreement, De Soto, approved; redacted): interim wastewater treatment before the Phase III plant "will disproportionately add to the cost of treatment, which will be compensated to the City by the Developer". This is the closest structural analogue to $F$ *plus a per-day fee* (§5). It concerns a utility service, not a community harm.

**(e) Permanent operating-time restrictions (not interim).** Generator testing windows: `lancaster-005`, `-058` (draft), `stlouis-122` (term sheet), `wallingford-072` ("emergency and peak shaving" only; unsigned copy). These show operating restrictions *are* used as noise/air protection, but as permanent rules, not as a bridge to physical correction.

**(f) Curtailment in the opposite direction.** `hermantown-083` (public draft): city will "minimize curtailments affecting the Project" (of water supply). `frederick-211` (rejected proposal): county to minimise disruption from water rules. These are supply curtailments imposed on the facility, not commitments by it.

**(g) Community benefits triggered by the CO date, not by load.** These are relevant to $b_c$. `wallingford-041` (first host fee due one year from CO; unsigned). `wallingford-037` (fee based on "designed data storage capacity or actual use if in excess", i.e. a floor at design capacity; unsigned). `desoto-020` (franchise-fee schedule keyed to first CO; approved). `pima_blue-016` (payments after CO for a phase).

No demand-response clause was found. Nothing here says how common any of this is; the sample is small and mostly drafts.

---

## 2. Results

### Proposition 1 (full compliance, $e\equiv1$). *derived; standard.*
Let $C_j^R=c_j+vd_j+g_s^R\,\mathbb E[(X-a_j)_+]$ and $j^R\in\arg\min_jC_j^R$.
(a) Package $j$ beats no package iff $g_s^RA_j\ge c_j+vd_j$. Since $g_s^F<g_s^N$, the set of packages that beat no package weakly shrinks under $F$.
(b) The gain $G=C^N_{j^N}-C^F_{j^F}\ge D_{j^N}=(v-\sigma)\beta\,\mathbb E[(X-a_{j^N})_+]$, with equality iff $j^N$ stays optimal under $F$.
(c) Among packages ordered by $a_j$, the smallest and largest optimal attenuations are weakly increasing in $g_s$, so attenuation weakly falls under $F$.

*Proof.* (a) Same comparison as Result 1 of the advisor note, with $g_s^R$ in place of $\gamma+v\beta$. (b) $C^F_{j^F}\le C^F_{j^N}=C^N_{j^N}-D_{j^N}$. (c) $C_j^R=K_j+g\,h(a_j)$ with $h(a)=\mathbb E[(X-a)_+]$ decreasing. $-C$ has increasing differences in $(a_j,g)$ because $-g\,h(a)$ does. Topkis's monotone-selection theorem applies to the discrete choice set. $\square$

Interpretation: flexibility and upfront attenuation are substitutes, which is the usual operational-hedge-versus-capacity result. Under full compliance there is no case where allowing curtailment helps by less than its direct effect.

### Proposition 2 (hidden effort, fixed package). *derived; close to standard.*
(a) $e_j^F\le e_j^N$, strictly when $e_j^F<1$ and $\beta A_j>0$.
(b) For any efforts,
$$I_j=(e_j^N-e_j^F)\Big[g_s^FA_j-\tfrac{k_j}{2}(e_j^N+e_j^F)\Big].$$
(c) If both efforts are interior,
$$\boxed{I_j=\frac{(\pi-\psi)\,\beta^2A_j^2}{k_j}\Big[b_c-\frac{\pi-\psi}{2}\Big]},$$
so the incentive effect is harmful iff $b_c>(\pi-\psi)/2$, and beneficial iff $b_c<(\pi-\psi)/2$.
(d) With interior efforts, allowing curtailment raises the cost of package $j$ ($C_j^F>C_j^N$) iff
$$\frac{(\pi-\psi)\beta A_j^2}{k_j}\Big[b_c-\frac{\pi-\psi}{2}\Big]>(v-\sigma)\,(\mathbb E[X]-e_j^NA_j).$$

*Proof.* (a) $g_p^F<g_p^N$ and $e=\min\{1,g_pA/k\}$. (b) $C_j^F(e)=\text{const}+\tfrac{k}{2}e^2-g_s^FA\,e$, so $C^F(e^F)-C^F(e^N)=\tfrac{k}{2}(e_F^2-e_N^2)-g_s^FA(e_F-e_N)$; factor out $(e_N-e_F)$. (c) Substitute $ke^R=g_p^RA$: the bracket becomes $A[g_s^F-(g_p^N+g_p^F)/2]=A\beta[\sigma-(\pi+\psi)/2]=A\beta[b_c-(\pi-\psi)/2]$, and $e^N-e^F=(\pi-\psi)\beta A/k$. (d) $C^F-C^N=-D+I$. $\square$

Interpretation. Under $F$ the social marginal value of attenuation is $g_s^F=\gamma+(\psi+b_c)\beta$. The developer's new private value $g_p^F$ always lies weakly below it. The old private value $g_p^N$ lies above it iff $b_c<\pi-\psi$. The incentive effect is harmful exactly when $g_s^F$ is closer to the old value than the midpoint, i.e. above $(g_p^N+g_p^F)/2$. If the community loses little during curtailed operation ($b_c$ small), the old effort $e^N$ was *above* the new first best $g_s^FA/k$. The effort drop then moves toward efficiency, and the total gain exceeds the direct effect. If the community bears most of the per-day loss ($b_c$ near $b$), the drop moves effort further below the first best. This is the same wedge as Section 4: with $b_c=b$, flexibility lowers private and social per-day losses by the same amount $\pi-\psi$, just as a lower $\beta$ does there.

### Corollary 2' ($X=a_j=1$). *derived; close to standard.*
Write $g_p^F=\gamma+\psi\beta$, $g_p^N=\gamma+\pi\beta$, $g_s^F=\gamma+(\psi+b_c)\beta$. Allowing curtailment strictly raises the cost of the fixed package iff $k_j$ lies in
$$\big(g_p^F,\ \min\{g_p^N,\,2g_s^F-g_p^F\}\big]\ \cup\ \Big(g_p^N,\ g_p^N+\frac{(\pi-\psi)\beta\,[b_c-(\pi-\psi)/2]}{(\pi-\psi)+(b-b_c)}\Big).$$
The first set is the case $e^N=1>e^F$. There the direct effect is zero (no residual need), and cost rises iff $|k-g_s^F|<g_s^F-g_p^F$, i.e. $g_p^F<k<2g_s^F-g_p^F$. It is nonempty iff $b_c>0$. The second set is the interior case from Prop. 2(d). It is nonempty iff $b_c>(\pi-\psi)/2$. The analogue in the advisor note is the reversal region $\gamma+\pi\beta<k_j<\gamma+2\pi\beta$.

*Proof of the corner piece.* With $e^N=1$, $C^N=c+k/2$ and $C^F=c+(g_p^F)^2/(2k)+g_s^F(1-g_p^F/k)$. Then $C^F>C^N\iff (g_s^F-g_p^F)^2>(k-g_s^F)^2$. $\square$ The script confirms both pieces on a grid of $k$ (§3).

### Proposition 3 (package choice under hidden effort). *derived (direction) + numerical (sign of total); close to standard.*
(a) For a package with $e_j^N=e_j^F=1$ ("easy"), $C_j^F-C_j^N=-D_j\le0$: it gets the full direct gain. For a hard package with interior effort, Prop. 2 applies and the gain can be negative. So $F$ tilts the choice toward easy packages and toward smaller attenuation. This is the same tilt as Section 4's move from strong to moderate.
(b) The re-optimized gain satisfies $G\ge D_{j^N}-I_{j^N}$. $G<D_{j^N}$ iff $I_{j^N}$ exceeds the re-optimization saving $C^F_{j^N}-C^F_{j^F}$. $G<0$ is possible (numerical example, §3).

*Proof.* (a) Both efforts equal 1, so $I_j=0$. (b) $C^F_{j^F}\le C^F_{j^N}=C^N_{j^N}-D_{j^N}+I_{j^N}$. $\square$

**Answer to the question asked.** There *is* a case where allowing interim curtailment lowers social cost by less than its direct effect, and a case where it raises it. Both require hidden effort and a community that bears a large share of the per-day loss while the facility is curtailed ($b_c>(\pi-\psi)/2$ in the interior case). Under full compliance neither can happen.

### Proposition 4 (no ex post commitment). *derived; standard.*
At the study stage, with $Z_1=z>0$ and effort sunk, allowing curtailment changes social cost by $-(v-\sigma)\beta z<0$. A jurisdiction that can decide then always allows it. Regime $N$ is therefore implementable only with ex ante commitment, and the value of commitment is $\max\{0,\,C^F_{j^F}-C^N_{j^N}\}$. *Proof.* Immediate from (F3). $\square$
`frye-005` ("will not issue a temporary certificate of occupancy … regardless of circumstances … outside the control of Developer") is a clause that performs exactly this commitment. Read the other way, `dekalb_vector-048` grants interim occupancy only for weather, a cause the developer does not control. [inference: the clause pair matches Prop. 2/4. Commit against interim relief where effort matters, grant it where the delay is exogenous. Two clauses from approved/adopted documents establish no pattern.]

---

## 3. Numerical example

Script: session scratchpad `flex.py`; outputs copied here. Parameters are those of the advisor note Section 4: $X=1$, $\gamma=0.1$, $\pi=1$, $v=3$ ($b=2$), $\beta=0.7$, $d_j=0$; Strong $(a,k,c)=(1,1,0.10)$, Moderate $(0.6,0.1,0.22)$. New: $\psi=0.5$ (curtailed operation halves the developer's daily surplus). $b_c$ varies. The script first reproduces the advisor table: $N$ costs 0.86 / 1.15 / 2.20 at $\beta=0.7$ and 0.92 / 0.91 / 1.60 at $\beta=0.5$; Strong effort 0.80 / 0.60.

| $b_c$ | Strong $C^N\to C^F$ ($e$: 0.80→0.45) | Moderate $C^N\to C^F$ ($e$=1) | None $C^N\to C^F$ | Opt. $N$ → opt. $F$ | Gain $G$ | Direct $D$ at Strong | Indirect $I$ at Strong |
|---|---|---|---|---|---|---|---|
| 0 | 0.86 → 0.4488 | 1.15 → 0.45 | 2.20 → 0.45 | Strong 0.86 → Strong 0.4488 | **0.4112** | 0.35 | −0.0613 |
| 0.25 | 0.86 → 0.545 | 1.15 → 0.52 | 2.20 → 0.625 | Strong → Moderate 0.52 | 0.34 | 0.315 | 0.0000 |
| 1 | 0.86 → 0.8338 | 1.15 → 0.73 | 2.20 → 1.15 | Strong → Moderate 0.73 | **0.13** | 0.21 | 0.1837 |
| 2 | 0.86 → 1.2188 | 1.15 → 1.01 | 2.20 → 1.85 | Strong → Moderate 1.01 | **−0.15** | 0.07 | 0.4287 |

Here $(\pi-\psi)/2=0.25$, so $b_c=0.25$ is exactly the threshold where $I=0$ (matches Prop. 2(c)). At $b_c=0$ the total gain beats the direct effect. At $b_c=1$ it falls short of it. At $b_c=2$ allowing curtailment raises minimized social cost by 0.15. In every case with $b_c\ge0.25$, allowing curtailment switches the optimal package from Strong to Moderate. Expected days of curtailed operation at the $F$ optimum are 0.28, against 0.14 expected closed days at the $N$ optimum.

Check of the $b_c=2$, Strong entry: $e^F=(0.1+0.5\cdot0.7)/1=0.45$; $C^F=0.10+0.45^2/2+(0.1+2.5\cdot0.7)(1-0.45)=0.10+0.10125+1.85\cdot0.55=1.21875$.

Other checks (script output):
- Corollary 2' region on a $k$ grid, Strong-type package: $b_c=2$: closed form $(0.45,0.80]\cup(0.80,2.025)$, numeric $(0.4501,2.0249)$. $b_c=1$: $(0.45,0.975)$ vs. $(0.4501,0.9749)$. $b_c=0.25$: $(0.45,0.80)$ vs. $(0.4501,0.7999)$. $b_c=0$: empty vs. none.
- Prop. 2(c) closed form against direct computation on 2,000 random interior cases (3-point $X$): max error $2.2\times10^{-15}$.
- Prop. 1(b),(c) on 2,000 random 4-package menus under full compliance: 0 violations.
- Full compliance, $b_c=2$: Strong $0.60\to0.60$ (no residual need), Moderate $1.15\to1.01$, None $2.20\to1.85$. The optimum stays Strong and the gain is 0, equal to the direct effect at Strong.
- Small uncertainty ($X\in\{0.99,1.01\}$ equally likely, $b_c=2$): Strong $0.874364\to1.226044$, Moderate $1.15\to1.01$, None $2.20\to1.85$. Same switch, and the gain is $-0.135636$.
- Interim fee $\tau=\pi-\psi=0.5$ per curtailed day, paid to the community ($b_c=2$): Strong effort back to 0.80, cost 0.79 $=0.86-0.07$ (exactly $C^N-D$). Optimum Strong 0.79, so the harm disappears.

These are constructed numbers, not estimates.

---

## 4. Novelty verdict

**Prop. 1 (full compliance: flexibility substitutes for capacity; gain ≥ direct effect).** Standard. It is the envelope/option-value argument plus Topkis monotone comparative statics. Nearest: real-options and operational-hedging logic, e.g. Dixit & Pindyck, *Investment under Uncertainty* (1994) — from memory, unverified. Interruptible/priority service as a substitute for capacity: Chao & Wilson, "Priority Service: Pricing, Investment, and Market Organization," *AER* 77(5), 1987 — from memory, unverified. The data-center motivation (ML workloads that can be shifted or curtailed) comes from the Google blog cited in the advisor note [google-flex] — not read in this session.

**Prop. 2 / Cor. 2' / Prop. 3 (ex post relief dulls ex ante effort; harm iff $b_c>(\pi-\psi)/2$).** Close to standard. The mechanism is the one in the advisor note's own Section 4 reversal (lowering the developer's stake in initial success lowers effort). A referee would say "this is Section 4 again, with $\pi\to\psi$ instead of $\beta\to\beta'$". More broadly it is insurance versus incentives (Holmström, "Moral Hazard and Observability," *Bell J. Econ.* 1979 — from memory, unverified). The nearest OR/OM paper I found in `lit/`: Xu, Zhao & Petruzzi, "Inducing Compliance with Postmarket Studies for Drugs Under FDA's Accelerated Approval Pathway," *MSOM* (online 2020), doi:10.1287/msom.2019.0822 — abstract-level (abstract and introduction excerpts of `lit/xu2021.pdf` read). It studies early market access granted ahead of completed evidence. The access weakens the firm's incentive to complete postmarket obligations, and the regulator responds with deadlines and a user-fee menu, with enforceability of withdrawal as the key parameter. Structurally this is "open early, complete later" with moral hazard. Our version differs in that the hidden effort is *upfront* (before the study) rather than effort to complete the later obligation. That difference is small. Also relevant, econ: Henry, Loseto & Ottaviani, "Regulation with Experimentation: Ex Ante Approval, Ex Post Withdrawal, and Liability" (2021 WP, `lit/hlo_final.pdf`) — abstract-level. It compares ex ante approval stringency with ex post withdrawal, which is the approval-before-versus-after-full-evidence trade-off. The specific threshold $b_c>(\pi-\psi)/2$ is a clean expression, but it is the generic second-best condition "the instrument moves private effort away from the new first best". I would not claim it as new.

**Prop. 4 (interim relief is ex post optimal, so "no TCO" needs commitment).** Standard. Time inconsistency / soft budget constraint (Kydland & Prescott 1977 *JPE*; Dewatripont & Maskin 1995 *REStud* — both from memory, unverified). The advisor note also points to Kim, Cohen, Netessine & Veeraraghavan (2010, *MS*) for restoration/performance contracts — not read here; I cannot say how close it is.

**What is left that is specific to data-center agreements?** Little. Two candidates, both [inference]:
1. The harm condition depends on $b_c$, the community's loss *during curtailed operation*. In clause terms, $b_c$ is small when community payments are triggered by the CO date or floored at design capacity (`wallingford-037`, `-041`, `desoto-020`) and large when they scale with actual load or staffing. This links a payment-trigger clause to the safety of an operational-flexibility clause. That link is the only thing I would call possibly new, and it is a remark, not a theorem.
2. Load caps are technically feasible for data centers in a way that "operate at partial capacity" is not for many other noisy facilities (`loudoun_crossmill-072` shows a cap is contractible). That is a feasibility fact, not a modeling contribution.

**Overall.** Kill criterion is nearly met. The results are derived and correct, but each is a standard result in new clothing, and the main one duplicates the existing Section 4 mechanism. Recommendation [inference]: fold it into Section 4 as a remark, not as a separate add-on. The remark would say that operational relief, like faster correction, can lower welfare under hidden effort, that this holds iff the community bears more than half of the developer's per-day saving, and that a per-day interim fee fixes it.

---

## 5. What would change the verdict

- **Fee instrument is unavailable or capped.** If a per-day interim fee $\tau\le\pi-\psi$ is legally impossible or capped (e.g. TCO conditions limited to bonding, as in `dekalb_vector-048`), the harmful case survives. The design question "allow curtailment, at what fee" then becomes a two-instrument problem. That needs one more change and was not derived here. Evidence that fees attached to interim operation are rare would make it more interesting; `desoto-263` points the other way.
- **Curtailment depth depends on $Z_1$** ($\psi=\psi(Z_1)$ increasing). The per-dB private cost is then nonlinear in residual need. That could make the developer prefer to avoid large shortfalls even under $F$, and could change the comparison between packages with different tail risk. Not derived; I expect only quantitative change [conjecture].
- **Effort on correction speed instead of upfront effort.** If $\beta$ is chosen by the developer (hidden), then $F$ removes most of the incentive to finish quickly. This is the Xu–Zhao–Petruzzi setting almost exactly, and so even less novel.
- **Curtailment is imperfectly verifiable** (relaxes F1). Then $F$ trades delay for residual operating-period harm, and monitoring enters. This connects to the verification clause family. It might be more specific to noise (continuous monitoring at the lot line, `loudoun_crossmill-048`), but it is a different add-on.
- **Evidence on $b_c$.** If coded payment triggers showed community benefits are mostly load-based, the harmful region would be the relevant one; if mostly CO-based, the add-on is benign and Prop. 1 is the whole story. The clause file can describe triggers but cannot estimate $b_c$.
