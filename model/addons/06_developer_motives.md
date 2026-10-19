# Add-on 06 — A developer who partly internalizes the community's delay loss

**One change (relative to `advisor_model_v0.tex` §4, hidden effort, no transfers):** the developer weighs each day of delayed opening at $\pi_\alpha:=\pi+\alpha b$ instead of $\pi$, where $b=v-\pi$ is the community's delay loss and $\alpha\in[0,1]$ is the share the developer internalizes (reputation, social licence, repeat business across counties). Social welfare is unchanged: the developer's concern is a motive, not an extra resource, so it is not added to the planner's objective (no warm-glow double counting).

Baseline used: §4 (Section 3 has no developer decision, so $\alpha$ would do nothing there). Notation as in §4 and `requirement_game_v0.tex` §1: $M=\E[X]$, $A_j=\E[\min\{X,a_j\}]$, $v=\pi+b$.

## 0. Bottom line

Verdict first, per the kill criterion: every result here is standard. In this model $\alpha$ is exactly an outcome payment $p=\alpha b\beta$ per dB of shortfall (`requirement_game_v0` Prop. 2). The effort gap is linear in $(1-\alpha)$, the welfare loss is quadratic in it, and a motivated agent needs weaker formal incentives. That is Besley–Ghatak / Francois-type logic with a quadratic loss. A referee would call it "partial alignment applied to noise."

The answer to the advisor's "no gap" question is still worth recording. A threshold $\bar\alpha_j<1$ above which the contract adds nothing exists only when package $j$ can be fully implemented at feasible effort, i.e. first-best effort is at the corner. Then $\bar\alpha_j=(k_j/A_j-\gamma-\pi\beta)/(b\beta)$. When first-best effort is interior, some gap remains for every $\alpha<1$, but it shrinks like $(1-\alpha)^2$.

Caring about speed (a larger $\pi$) does not close the interior gap at all, because the gap depends on $b$, not $\pi$. Only internalizing the *community's* loss closes it.

In the §4 illustrative example, the package switch disappears at $\alpha\approx0.010$, because the example sits almost at indifference. The welfare reversal survives until $\alpha=0.4$.

The package prescription is valuable only in a middle window of $\alpha$, here $(0.010,0.141)$ at $\beta=0.5$: there the planner has already switched to the stronger package and the developer has not. The clause data are consistent with high $\alpha$ but cannot distinguish it from developer bargaining power.

## 1. Setup change and clause motivation

### 1.1 Model

The developer's problem for a prescribed package $j$ becomes
$$\min_{0\le e\le1}\ \frac{k_je^2}{2}+(\gamma+\pi_\alpha\beta)(M-eA_j),\qquad e_j(\alpha)=\min\Big\{1,\frac{(\gamma+\pi_\alpha\beta)A_j}{k_j}\Big\}.$$
The jurisdiction's cost of package $j$ is unchanged:
$$S_j(\alpha)=c_j+vd_j+\frac{k_je_j(\alpha)^2}{2}+(\gamma+v\beta)\big(M-e_j(\alpha)A_j\big),\qquad S_0=(\gamma+v\beta)M.$$
First best is $e^{FB}_j=e_j(1)$. To ask whether "the contract adds anything", I also use the no-prescription counterfactual. There the developer picks the package itself, minimizing $U_j(\alpha)=c_j+\pi_\alpha d_j+\min_e[\cdot]$. Study and full correction before opening stay mandatory in both cases, as in §4.

**Alternative considered and rejected as the main component:** "the developer cares about speed more than modeled", i.e. a larger $\pi$ with $b$ fixed. Result 3 shows that this leaves the interior gap unchanged. It is therefore not an answer to the advisor's remark, and I use $\alpha$.

### 1.2 What the clause files say

There are no clauses on developer motives as such. The closest material falls into three groups. Statuses are from `dataset/projects_registry_v1.csv`.

*(a) Commitments explicitly kept non-binding.* The same sentence appears in four documents:
- `beaverdam-070`: "the Company is exploring (but shall not be obligated to pursue) options to use alternative energy sources …". Meta Beaver Dam TIF development agreement, **signed**.
- `dekalb_vector-031`: same sentence, with gas turbines added. DeKalb Project Vector, **adopted**.
- `elpaso-182`: same sentence. Meta El Paso Ch. 380 agreement, **executed**.
- `piqua-065`: "may explore (but shall not be obligated to pursue) … roof solar panels". Piqua: **scanned copy, only the first page verified; the registry excludes it from the substantive sample**.

The registry also notes that Beaver Dam's "$15M energy fund is separate pledge", i.e. it sits outside the agreement. Further intention language, all with remedy "none stated":
- `deforest-011` "Developer intends to designate … no fewer than 40 acres of wetland" (**withdrawn**)
- `elpaso-294` "Company intends to use commercially reasonable efforts to expend … with El Paso Companies" (**executed**)
- `warrenton-006` "The Company intends to create and maintain … at least 35 new jobs" (**approved**)
- `lancaster-016` "overall goal of responsible environmental stewardship" (**draft**)

*(b) "Voluntary" language that is a legal form, not evidence of motive.*
- `loudoun_crossmill-001` "hereby voluntarily proffer, pursuant to Section 15.2-2303 of the Code of Virginia". This is statutory conditional-zoning language (**approved**).
- `stlouis_ord-010` and `-023`: "the Developer voluntarily agrees to make good faith efforts to observe … First Source Jobs Policy" (**enacted 2017; not a data-center agreement**).
- `desoto-056`: "in such manner as to help establish and maintain a positive reputation for the Project" (**approved, redacted**). This is the only clause in the sample that names reputation, and it is a developer obligation with no remedy.

*(c) Same template across counties.* I computed token-Jaccard similarity (≥ 0.7) between statements. Near-identical statements are shared by Beaver Dam–DeKalb (23 of 179), El Paso–Piqua (22), DeKalb–Piqua (16), Beaver Dam–Piqua (15) and DeKalb–El Paso (14). I inspected the Beaver Dam–DeKalb, El Paso–Piqua and DeKalb–Piqua pairs. Their shared statements are almost all governance/remedy boilerplate protecting the developer: mortgagee rights, cure periods, regulatory freeze (`dekalb_vector-024`/`piqua-044` "The City shall not add or modify any Applicable Law …"), no new project-specific taxes (`beaverdam-106`), and confidentiality of building plans (`beaverdam-117`). Apart from the "exploring but not obligated" sentence, the shared text contains no community commitment.

**[inference]** The repeat-player channel is visible in the sample, but it shows up as a portable *developer-protective* template, not as portable community commitments. That is weak evidence against a large reputational $\alpha$ for this developer family. It is also consistent with a high $\alpha$ that the developer prefers to express outside the contract (the separate $15M pledge). The sample is small and mostly drafts: none of this measures prevalence or $\alpha$.

**Status of the component:** motivated by clause families (a) and (c), but $\alpha$ itself is **hypothetical**. No clause measures or states it.

## 2. Results

Write $\Delta e_j(\alpha):=e^{FB}_j-e_j(\alpha)$ and $L_j(\alpha):=S_j(\alpha)-S_j(1)$.

**Result 1 (effort gap and loss).** *Derived; standard.*
(i) $e_j(\alpha)$ is non-decreasing in $\alpha$, and $e_j(1)=e^{FB}_j$.
(ii) If $e^{FB}_j<1$ (interior):
$$\Delta e_j=\frac{(1-\alpha)b\beta A_j}{k_j},\qquad L_j(\alpha)=\frac{(1-\alpha)^2(b\beta A_j)^2}{2k_j}>0\quad\text{for all }\alpha<1.$$
(iii) If $e^{FB}_j=1$ (corner, $k_j\le(\gamma+v\beta)A_j$), the gap is zero exactly when $\alpha\ge\bar\alpha_j$, where
$$\bar\alpha_j=\max\Big\{0,\ \frac{k_j/A_j-\gamma-\pi\beta}{b\beta}\Big\}\le1.$$

*Proof.* $S_j$ is quadratic in $e$ with curvature $k_j$ and minimizer $e^{FB}_j$. So $S_j(e)-S_j(e^{FB})=\tfrac{k_j}{2}(e-e^{FB})^2$ when $e^{FB}$ is interior. Substituting the two interior effort formulas gives (ii). For (iii), $e_j(\alpha)=1$ iff $(\gamma+(\pi+\alpha b)\beta)A_j\ge k_j$, which rearranges to $\alpha\ge\bar\alpha_j$. ∎

Verified symbolically (sympy): gap `A*b*beta*(1-alpha)/k`, loss `A**2*b**2*beta**2*(alpha-1)**2/(2*k)`, threshold `(k - A*beta*pi - A*gamma)/(A*b*beta)`.

**Corollary 1 (motive as a substitute for remedies).** *Derived; standard.*
$\alpha$ enters the developer's problem exactly as an outcome payment $p=\alpha b\beta$ per dB of $Z_1$. With a contractual payment $p\le\bar p$, the first best is reached iff $p+\alpha b\beta\ge b\beta$ in the interior case, i.e. iff $\alpha\ge1-\bar p/(b\beta)$. With corner first best, the weaker condition $(\gamma+\pi_\alpha\beta+\bar p)A_j\ge k_j$ suffices.

The sample's dominant remedy value is "none stated" (3,325 of 3,572 statements, per `requirement_game_v0` §3). Under $\bar p=0$, that pattern leaves no gap only if $\alpha\ge\bar\alpha_j$ for the prescribed package.

**Result 2 (when the contract adds nothing).** *Derived; standard.*
In §4, the contract consists of the package prescription, plus the outcome payment if one is available. Without a payment, the contract adds nothing at a given $\alpha$ iff both conditions hold:
(a) the developer's own package choice $\arg\min_jU_j(\alpha)$ coincides with $\arg\min_jS_j(\alpha)$;
(b) the effort gap is zero for that package.
Both hold at $\alpha=1$, because $U_j(1)=S_j(1)$. A threshold below one exists only if (b) holds through the corner (Result 1(iii)) and (a) holds as well.

Whether (a) holds depends on expected opening time. For each $j$,
$$S_j-U_j=(1-\alpha)b\,\big[d_j+\beta(M-e_jA_j)\big]=(1-\alpha)b\,\E[T_j-T_0].$$
So the planner and developer rank two packages differently only if the packages differ in expected time to opening. This is the $\Delta_s-\Delta_p=b(d-\beta A)$ wedge of `requirement_game_v0` (eq. 1), scaled by $(1-\alpha)$. ∎

The value of the prescription, $V(\alpha)=S_{j^{dev}(\alpha)}-\min_jS_j$, **need not be monotone in $\alpha$**. Rising $\alpha$ moves the planner toward packages that were held back by an effort gap. The developer moves the same way but later, because it still discounts the community's share $(1-\alpha)b$ of any time saved. $V$ can therefore be zero at $\alpha=0$, positive in a window, and zero again (Section 3). *Numerical; close to standard (single-crossing comparison).*

**Result 3 (speed motive versus community motive).** *Derived; standard.*
Suppose instead the developer's own delay loss rises from $\pi$ to $\pi'$ with $b$ fixed. Then $v$ rises by the same amount, and in the interior both $\Delta e_j=b\beta A_j/k_j$ and $L_j$ are independent of $\pi$ (sympy: $\partial L/\partial\pi=0$). A speed motive closes the gap only by pushing private effort to the corner, which requires $(\gamma+\pi'\beta)A_j\ge k_j$. The externality, not the developer's eagerness, drives the friction. *[inference]* This answers the "developers want speed anyway" objection: speed-to-power urgency raises effort but leaves the incentive gap unchanged.

**Result 4 (the §4 reversal region as a function of $\alpha$).** *Derived; the delay part is standard; the non-monotone width is possibly new but minor.*
Take $X=a_j=1$ and interior private effort $e=(\gamma+\pi_\alpha\beta)/k$.
(i) *Delay reversal* (expected corrective delay rises when $\beta$ falls):
$$\gamma+\pi_\alpha\beta<k<\gamma+2\pi_\alpha\beta.$$
This region shifts right and widens with $\alpha$, and it persists at $\alpha=1$. It is not a welfare loss there (`requirement_game_v0` Prop. 3(ii)).
(ii) *Welfare reversal for a fixed package* (minimized social cost rises when $\beta$ falls). In general,
$$\frac{dS_j}{d\beta}=v(M-eA_j)-\frac{(1-\alpha)b\beta\,\pi_\alpha A_j^2}{k_j},$$
so with $X=a_j=1$ the welfare reversal holds iff
$$\gamma+\pi_\alpha\beta<k<\gamma+\pi_\alpha\beta+\frac{(1-\alpha)\pi_\alpha b\beta}{v}.$$
The width $W(\alpha)=(1-\alpha)(\pi+\alpha b)b\beta/v$ vanishes at $\alpha=1$. It is concave and maximized at $\alpha^\ast=\max\{0,(b-\pi)/(2b)\}$.

So when the community's delay loss exceeds the developer's ($b>\pi$), a *mildly* prosocial developer enlarges the region where faster correction lowers welfare. This happens because welfare reversal needs both a gap ($1-\alpha$) and effort that responds to $\beta$ (through $\pi_\alpha$).

*Proof.* Differentiate $S_j$ at the private effort $e(\beta)$. The envelope term vanishes only at $e^{FB}$. Use $k_je-(\gamma+v\beta)A_j=-(1-\alpha)b\beta A_j$ and $\partial e/\partial\beta=\pi_\alpha A_j/k_j$. Set $M=A_j=1$ and solve the sign condition for $k$. ∎ Sympy confirms that the boundary minus $(\gamma+\pi_\alpha\beta)$ equals $W$, and that the argmax is `(b - pi)/(2*b)`.

**Remark (outside the one change; not derived).** In §4, correction before opening is mandated, so $\alpha$ cannot make the correction clause redundant. Making it redundant requires adding post-opening harm $H$ per dB (Extension 1 of `requirement_game_v0`). There, a developer with motive $\alpha$ would correct voluntarily roughly when $\alpha H\gtrsim\gamma+\pi_\alpha\beta$. *Conjecture; flagged for the coordinating session because it overlaps add-ons on enforcement and gates.*

## 3. Numerical example (the §4 illustration with $\alpha$ added)

Parameters as in `advisor_model_v0.tex` §4: $X=1$, $\gamma=0.1$, $\pi=1$, $v=3$ (so $b=2$), $d_j=0$; Strong $(a,k,c)=(1,1,0.10)$, Moderate $(0.6,0.1,0.22)$. Script: `a06_num.py` in the session scratchpad. At $\alpha=0$ it reproduces the paper: $0.86/0.91$, effort $0.80/0.60$, delay $0.14/0.20$.

| $\alpha$ | $\beta$ | planner's package | min. social cost | Strong effort | developer's own choice | value of prescription $V$ |
|---|---|---|---|---|---|---|
| 0 | 0.7 | Strong | 0.8600 | 0.80 | Strong | 0 |
| 0 | 0.5 | Moderate | 0.9100 | 0.60 | Moderate | 0 |
| 0.10 | 0.7 | Strong | 0.6738 | 0.94 | Strong | 0 |
| 0.10 | 0.5 | Strong | 0.8250 | 0.70 | Moderate | 0.085 |
| 0.25 | 0.7 | Strong | 0.6000 | 1.00 | Strong | 0 |
| 0.25 | 0.5 | Strong | 0.7013 | 0.85 | Strong | 0 |
| 0.50 | both | Strong | 0.6000 | 1.00 | Strong | 0 |

Thresholds in the example (numerical root-finding; closed forms checked by hand):
- **Package switch** (Moderate preferred at $\beta=0.5$) disappears at $\tilde\alpha=1-\sqrt{0.98}=0.01005$. The §4 example sits nearly at indifference ($0.92$ vs $0.91$), so internalizing about 1% of the community's delay loss removes the switch.
- **Welfare reversal** (min. cost higher at $\beta=0.5$ than at $0.7$) persists for $\alpha<0.4$. At $\alpha=0.4=\bar\alpha_{\text{Strong}}(\beta{=}0.5)$, Strong's effort reaches 1 at both speeds and both costs equal $0.60$. At $\beta=0.7$, $\bar\alpha_{\text{Strong}}=1/7$.
- **Developer's own switch** to Strong at $\beta=0.5$ occurs at $\alpha=\sqrt{0.02}=0.1414$. Hence $V>0$ exactly on $(0.0101,0.1414)$, with maximum $0.121$. At $\beta=0.7$, $V=0$ for every $\alpha$.
- **Result 4 width** at $\beta=0.7$: $W(0)=0.467$, $W(0.25)=0.525$ (the maximum, since $\alpha^\ast=(2-1)/4$), $W(0.5)=0.467$, $W(0.75)=0.292$, $W(1)=0$. Check: at $k=1.4125$, inside the $\alpha=0.25$ region, numerical $dS/d\beta=-0.558<0$. At the same $k$ with $\alpha=0$, the derivative is $+0.310$.
- **Speed alternative** ($\pi=1.5$, $b=2$, so $v=3.5$): Strong at $\beta=0.5$ still has interior effort $0.85$ and cost $0.739$ versus its first-best cost $0.60$, i.e. a remaining gap, as Result 3 predicts.
- **Payment needed for Strong to reach $e=1$** (Corollary 1, corner): $0.20/0.40$ at $\alpha=0$ ($\beta=0.7/0.5$), $0/0.15$ at $\alpha=0.25$, and $0$ at $\alpha=0.5$.

**What this implies for which clauses to write** *[inference from Results 1–2 and the table]*:
1. Remedy clauses tied to measured shortfall are needed only in proportion to $(1-\alpha)b\beta$, and not at all for packages that are easy enough to reach the corner.
2. The package prescription earns its keep only when packages differ in time to opening and $\alpha$ lies in a middle window.
3. As $\alpha$ rises, the jurisdiction should prescribe the more effective but harder package.
4. Where first-best effort is interior, no motive short of $\alpha=1$ makes outcome clauses redundant, but the stakes fall quadratically.

The model says nothing for or against writing non-binding "exploring but shall not be obligated" language. In the model, such a statement changes no payoff at any $\alpha$.

## 4. Novelty verdict

| Result | Nearest known result | Source and how I know it | Verdict |
|---|---|---|---|
| R1 gap $\propto(1-\alpha)$, loss $\propto(1-\alpha)^2$ | Motivated agents need lower-powered incentives; mission alignment substitutes for pay | Besley & Ghatak (2005) AER "Competition and incentives with motivated agents"; Francois (2000) JPubE "Public service motivation …" — from memory, unverified | standard |
| Cor. 1 $\alpha\equiv$ payment $\alpha b\beta$ | Holmström "sell the firm"; internalized externality acts like a Pigouvian transfer | Holmström (1979) Bell J. — cited in `requirement_game_v0`; from memory | standard |
| R2 contract redundant iff rankings coincide; wedge $(1-\alpha)b\,\E[T]$ | Becker / Pigou wedge; `requirement_game_v0` Prop. 1 | in repo (derived there) | standard |
| R2 non-monotone value of prescription | Single-crossing comparison of two objectives | none specific found | close to standard; example-dependent |
| R3 speed motive leaves gap unchanged | Externality, not the agent's level of motivation, drives under-provision | textbook | standard |
| R4 non-monotone width of the welfare-reversal region | No direct antecedent found; a product of gap × responsiveness | — | possibly new, but a mechanical corollary of §4 |
| Endogenous $\alpha$ / crowding out (not derived) | Bénabou & Tirole (2003 REStud; 2006 AER); CSR: Bénabou & Tirole (2010) Economica; Kitzmueller & Shimshack (2012) JEL | from memory, unverified | — |
| OR/OM framing | Socially responsible operations: Lee & Tang (2018) MS "Socially and environmentally responsible value chain innovations" | from memory, unverified | — |

`lit/` and `lit/reports/` contain nothing on prosocial or motivated agents (grep for Bénabou, Besley, Ghatak, prosocial, CSR, intrinsic returned no hits).

**Would a referee say "this is X applied to noise"?** Yes: "a partially aligned agent in a moral-hazard model; the motive is a perfect substitute for an outcome payment." Nothing in Results 1–3 depends on data centers.

What is left that is specific to data-center agreements:
- (i) The textual fact that the same developer family carries a portable template across counties, and that the template is developer-protective (Section 1.2(c)).
- (ii) The non-binding "exploring but shall not be obligated" form, which the model cannot explain.

Neither is a model result.

## 5. What would change the verdict

1. **$\alpha$ is private information, and the jurisdiction chooses between a binding clause and non-binding language.** This is a screening model in which binding commitments are a costly signal, or crowd out a prosocial type (Bénabou–Tirole). It could explain why the template keeps sustainability commitments non-binding while binding the city (regulatory freeze). It would be a separate add-on, and the closest to something not already in the repo. Whether it is novel is unverified.
2. **$\alpha$ is endogenous to cross-county reputation.** For example, $\alpha$ rises with the number of future sites and with the observability of $Z_1$ or delays to other counties. Then disclosure clauses (public study results) raise $\alpha$, and verification would complement motive instead of substituting for it. This is relational-contracting territory (Baker, Gibbons & Murphy 1994 QJE — from memory, unverified), but it would tie the add-on to the template evidence.
3. **Evidence that commitments beyond code are delivered without remedies.** For example, in-force agreements with verified performance and "none stated" remedies. That would give $\alpha$ empirical content. The current sample cannot provide it: it has mostly drafts and no implementation data.
4. **Strongest reason I might be wrong about relevance.** If the advisor's "developers consider the community voluntarily" means the developer *proposes the package* (not that it exerts effort), then the relevant question is delegation: when should the jurisdiction let a partly aligned developer choose? That would be an Aghion–Tirole / Holmström (1984) delegation problem with the time wedge of Result 2. It, too, is likely standard.
