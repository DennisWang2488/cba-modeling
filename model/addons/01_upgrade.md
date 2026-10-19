# Add-on 01: Multistage requirements with persistent protection under evolving load

*Base: `advisor_model_v0.tex` Section 3 (full compliance). Derivations and numbers verified by scripts in the session scratchpad (`upg.py`, `verify.py`, `example.py`); outputs copied below.*

**One change.** A second operating period is added in which the facility's load (hence the required attenuation) may rise; installed protection persists, and the initial package determines the fixed and per-dB cost of the later upgrade.

## 0. Bottom line

**Kill-criterion verdict: the results are standard capacity-expansion results applied to noise.** A referee would recognise each one. What comes out is (i) the right state is spare capacity, not shortfall; (ii) the optimal contingent requirement is a base-stock ("correct to the standard minus a margin $s_j^*$") rule with a newsvendor margin; (iii) with a fixed cost for the later upgrade, the rule becomes a non-monotone top-up: do extra work now exactly when the study shows compliance with *small* headroom, not when it shows a large shortfall; (iv) being able to require a margin and an upgrade-ready package are substitutes, so the value of accommodation is weakly lower when the contract can require a margin. On the advisor's two questions: a package with no immediate advantage is chosen iff its premium is at most the discounted expected saving on later upgrades. That threshold falls as the package's own attenuation rises. A react-to-current-shortfall rule (the Loudoun Cross Mill III.E.b–c pattern) never selects such a package, and in the main example it costs 39% more than the optimum. The optimal contingent rule differs from "anticipatory package + react" only when the later per-dB cost, adjusted for discounting and probability, exceeds today's, or when the later upgrade carries a lumpy fixed cost. Results (ii)–(iv) hold only when the first study carries no information about future load. The one piece specific to data-center agreements is descriptive, not a theorem: the clause sample contains react rules and one unconditional replace-before-expansion mandate (Frye Road). It contains no margin or top-up requirement and no upgrade-ready package specification [inference from a small, mostly draft sample].

## 1. Setup change and clause motivation

### 1.1 Model

Keep Section 3: package $j\in\{0,\dots,J\}$ with $(a_j,c_j,d_j)$, period-1 exceedance $X_1\ge 0$, mandatory study, full correction at cost $\gamma$ and $\beta$ days per dB, delay loss $v$. Write $\kappa_1:=\gamma+v\beta$.

*New.* After opening, load rises (new building, new halls, higher utilisation): exceedance becomes $X_1+L$, with $L\ge 0$ random, distribution $G$, independent of $X_1$. Protection installed in period 1 persists. A second mandatory study (after the expansion CO) reveals
$$Z_2=\big(X_1+L-a_j-w_1\big)_+ ,$$
which must be closed before the expansion operates. The period-2 upgrade costs
$$F_j\,\mathbf 1\{Z_2>0\}+h_j Z_2,\qquad h_j:=\gamma_{2j}+v_2\beta_{2j},$$
where $v_2$ is the loss per day of delayed expansion (or interrupted operation). "Upgrade-ready" means low $(F_j,h_j)$: for example, structural provision or spare footprint for an add-on enclosure. "Must be replaced" means high $F_j$. The discount factor is $\delta\in(0,1]$.

In period 1 the jurisdiction may now require $w_1\ge Z_1=(X_1-a_j)_+$, i.e. correction beyond the current shortfall. The social problem is
$$\min_{j,\;w_1(\cdot)\ge Z_1}\; c_j+vd_j+\E\Big[\kappa_1 w_1+\delta\big(F_j\mathbf 1\{Z_2>0\}+h_jZ_2\big)\Big].$$
With $\delta=0$ or $L\equiv 0$ this is exactly eq. (3) of the advisor note.

Three policies are compared:
- **REACT**: $j$ chosen by the Section 3 rule (period 1 only); correct to the standard after each study.
- **FIXED**: $j$ chosen anticipating period 2; correct to the standard after each study ($w_1=Z_1$).
- **CONT**: $j$ and $w_1(X_1)$ jointly optimal (a contingent requirement committed at signing).

### 1.2 Clause motivation (`dataset/clauses_v1.1.csv`; status from `projects_registry_v1.csv`)

- **Study after each CO, correct the current shortfall** (motivates the second study and the REACT benchmark). `loudoun_crossmill-048` (III.E.b): a noise study "within 6 months after the issuance of each certificate of occupancy", "for each data center building and associated mechanical equipment". `-052/-054/-055` (III.E.c.ii): if the post-construction study exceeds 55 dB(A), mitigation is "installed within 60 days", then a follow-up study. Pre-construction mitigation is "bonded prior to approval of said site plan" (`-051`). Status: rezoning proffers, approved 5-4.
- **Expansion and re-study under evolving conditions.** `frye-015`: "sound studies required in subsequent years after the commencement of operation of the Data Center Expansion". `frye-011..014`: a developer right to an Updated Baseline Study before the expansion CO. Status: development agreement, approved. These clauses concern ambient (external) change; they show recurrence of the standard across phases, not load-driven need.
- **Expansion gated on replacing existing equipment** (motivates high $F_j$ for a non-accommodating installation). `frye-004/005`: all water-based cooling at the existing data center "must be removed or replaced … before the City will issue a certificate of occupancy for the Data Center Expansion", with no temporary CO "regardless of circumstances". This concerns water, not noise. It is an unconditional mandate, not a shortfall-contingent one.
- **Initial technology choice.** `lancaster-004`: owners "shall initially utilize low noise, magnetic levitation-based chiller systems" plus generator enclosures. Testing "at the completion of the DC Buildings on each Campus" (`lancaster-072`); complaint-triggered re-verification at most once every two years (`-071`). Status: public PDF is a draft. `wallingford-158/170` give the per-building design protocol and a post-CO measurement within 40 days. Status: unsigned copy.
- **Phasing exists.** `cedar_qts_full-250` (seven phases; approved). `dekalb_vector-309` (right, not obligation, to build Additional Buildings without further zoning review; adopted). `cedar_google-117/119`: an additional data center that needs more water capacity pays its pro-rata share of expansion (public version; signature unverified). The last is the closest clause analogue of a capacity-expansion obligation, but for water.

**Hypothetical components.** No clause in the sample specifies (a) an upgrade-ready / accommodation property of a noise package, (b) a design margin below the standard, or (c) a top-up obligation when a study shows compliance. Hence $F_j,h_j$ differences across packages and the CONT policy are **hypothetical**. The observed noise clauses implement REACT (Loudoun) or a fixed upfront technology (Lancaster). Do not infer prevalence: the sample is small and mostly drafts.

## 2. Results

Notation: free spare after period 1 is $\sigma_0:=(a_j-X_1)_+$; total spare is $\sigma=\sigma_0+m$, with margin $m:=w_1-Z_1\ge 0$.

**Result 1 (state is spare capacity).** $Z_2=(L-\sigma_0-m)_+$. Two facilities with $Z_1=0$ differ in period-2 cost through $\sigma_0$. *Derived; standard* (inventory or capacity carried forward).

*Proof.* $a_j+w_1=a_j+Z_1+m=\max(X_1,a_j)+m$, so $X_1+L-a_j-w_1=L-(a_j-X_1)_+-m$. $\square$

**Result 2 (no fixed upgrade cost: base-stock margin).** Let $F_j=0$. Given $j$ and $X_1$, the optimal period-1 requirement is
$$w_1^*=\big(X_1+s_j^*-a_j\big)_+,\qquad s_j^*=\inf\{s\ge0:\ \delta h_j\,\bar G(s)\le\kappa_1\}.$$
That is: correct until exceedance is at most $-s_j^*$ (a margin of $s_j^*$ dB below the standard). In particular $s_j^*>0$ iff $\delta h_j\Pr(L>0)>\kappa_1$. Then CONT coincides with FIXED iff this fails. For $L\sim\text{Exp}(\mu)$, $s_j^*=\mu\ln(\delta h_j/\kappa_1)_+$. *Derived; standard* (newsvendor critical fractile / base-stock capacity expansion).

*Proof.* The cost in $m$ is $\kappa_1 m+\delta h_j\E(L-\sigma_0-m)_+$, which is convex with right-derivative $\kappa_1-\delta h_j\bar G(\sigma_0+m)$. The optimal total spare is $\max(\sigma_0,s_j^*)$, so $m^*=(s_j^*-\sigma_0)_+$, and $w_1^*=Z_1+m^*=(X_1+s_j^*-a_j)_+$. $\square$
*Check (verify.py, 2000 random draws, exponential $L$):* max $|J_{\text{num}}-J_{\text{formula}}|=1.9\times10^{-10}$.

The margin $s_j^*$ does not depend on $X_1$. So with $F=0$ the "contingent" requirement is a fixed tightened target, implementable as "post-construction study must show $\le$ standard $-\,s_j^*$". It differs from REACT/FIXED by one number, not by a contingent schedule.

**Result 3 (lumpy upgrade cost: non-monotone top-up).** Let $L\in\{0,\ell\}$ with $\Pr(L=\ell)=p$, $F_j\ge0$, and let the remaining gap be $g:=\ell-\sigma_0>0$. The optimal margin is either $0$ or $g$, and pre-building is optimal iff
$$g\,(\kappa_1-\delta p h_j)\le \delta p F_j .$$
If $\kappa_1>\delta p h_j$, this is $g\le \bar g_j:=\delta pF_j/(\kappa_1-\delta p h_j)$. Since $g=\ell-(a_j-X_1)_+$ rises in $X_1$, the contract requires a top-up exactly when the study shows **low** need ($X_1\in(a_j-\ell,\,a_j-\ell+\bar g_j]$) and none when it shows high need (if $\ell>\bar g_j$). A react rule does the opposite: it requires work only when there is a current shortfall. *Derived; close to standard* (fixed-charge capacity expansion and lot-sizing: fill a small gap early to avoid a setup).

*Proof.* The cost is $\kappa_1m+\delta p\,[F_j+h_j(g-m)]\mathbf 1\{m<g\}$. It is linear on $[0,g)$ and jumps down at $m=g$, so the minimum is at $m=0$ or $m=g$. Compare $\delta p(F_j+h_jg)$ with $\kappa_1g$. $\square$
*Check:* 20,000 random parameter draws, brute-force grid vs. rule, 0 mismatches.

**Result 4 (when a package with no immediate advantage is chosen; substitution).** Let packages $N,R$ have equal $(a,d)$, $c_R=c_N+\Delta c$, $F_R\le F_N$, $h_R\le h_N$.
(a) Under FIXED, $R$ is chosen iff
$$\Delta c\le V^F:=\delta\,\E\big[(F_N-F_R)\bar G(\sigma_0)+(h_N-h_R)\E(L-\sigma_0)_+\big],$$
where the outer expectation is over $X_1$. $V^F$ is decreasing in $a$, so own attenuation and accommodation are substitutes. REACT never chooses $R$.
(b) Under CONT, the value of accommodation satisfies $V^C\le V^F$, strictly if the optimal margin is positive somewhere along the segment from $(F_R,h_R)$ to $(F_N,h_N)$. Being able to require a margin lowers the premium worth paying for upgrade readiness.
*Derived; close to standard* (flexibility vs. capacity/inventory as substitutes; envelope argument).

*Proof of (b).* For fixed $X_1$, $\phi(F,h):=\min_{m\ge0}\{\kappa_1m+\delta[F\bar G(\sigma_0+m)+h\E(L-\sigma_0-m)_+]\}$ is a minimum of functions affine in $(F,h)$, hence concave. Its supergradient at the optimum is $\delta(\bar G(\sigma_0+m^*),\E(L-\sigma_0-m^*)_+)$. This is componentwise $\le$ the gradient $\delta(\bar G(\sigma_0),\E(L-\sigma_0)_+)$ of the $m=0$ function $\phi_0$. Integrating along the nonnegative direction $(F_N-F_R,h_N-h_R)$ gives $\phi(N)-\phi(R)\le\phi_0(N)-\phi_0(R)$. Take expectations over $X_1$. (a) is direct comparison; monotonicity in $a$ follows because $\bar G(\sigma_0)$ and $\E(L-\sigma_0)_+$ fall in $\sigma_0$, which rises in $a$. $\square$
*Check:* 3,000 random instances (4-point $L$, general $F,h$), 0 violations of $V^C\le V^F$.

## 3. Numerical example (constructed numbers, not estimates)

Section 4 normalisation: $\gamma=0.1,\beta=0.7,v=3\Rightarrow\kappa_1=2.2$; $\delta=0.9$. $X_1\in\{0.2,1.0\}$ equally likely; $L\in\{0,1.2\}$ with $p=0.6$. Packages: none $(a=0,c=0;F=1,h=3)$; standard $N$ $(0.8,0.30;\,F=1,h=3)$; upgrade-ready $R$ $(0.8,0.75;\,F=0.2,h=1.5)$, so $R$ has no period-1 advantage. Here $\bar g_N=0.54/0.58=0.931$.

| Package | Period-1 cost only | FIXED total | CONT total | CONT margin at $X_1=0.2$ / $1.0$ |
|---|---|---|---|---|
| none | 1.320 | 3.804 | 3.804 | 0 / 0 |
| N | **0.520** | 2.518 | 2.422 | 0.6 / 0 |
| R | 0.970 | **1.807** | **1.807** | 0 / 0 |

REACT picks $N$ (2.518); FIXED and CONT pick $R$ (1.807). REACT therefore costs 39% more. Hand check, $N$ under FIXED: $0.3+2.2(0.5)(0.2)+0.9\cdot0.6\cdot\tfrac12[(1+3\cdot0.6)+(1+3\cdot1.2)]=0.52+1.998=2.518$. Under CONT, $N$ tops up 0.6 dB when $X_1=0.2$ ($g=0.6<0.931$) but not when $X_1=1.0$ ($g=1.2>0.931$): Result 3's non-monotonicity.

*Variant B ($c_R=1.40$):* FIXED picks $R$ (2.457), CONT picks $N$ with top-up (2.422), REACT 2.518. Because $V^C<V^F$, the package choice flips once a margin is allowed.
*Variant C ($F=0$ for all):* CONT = FIXED (no margins) since $\delta p h_N=1.62<\kappa_1$. *Variant D ($F=0$, $h_N=4.5$):* $\delta p h_N=2.43>\kappa_1$, so $N$ gets total spare 1.2 under CONT (2.500 vs 2.707). $R$ is still optimal (1.699).
*Substitution in $a$* (gross value of accommodation, FIXED / CONT): $a=0$: 1.404/1.404; $0.8$: 1.161/1.065; $1.2$: 0.918/0.706; $2.0$: 0.297/0.085; $2.4$: 0/0.

## 4. Novelty verdict

| Result | Nearest known result | Source and how checked | Verdict |
|---|---|---|---|
| 1 | Carried-forward capacity/inventory as state | Luss (1982), *OR* 30(5) survey of capacity expansion, from memory, unverified | standard |
| 2 | Base-stock / newsvendor fractile in irreversible capacity expansion; two-stage recourse | Manne (1961), *Econometrica*; Eppen, Martin & Schrage (1989), *OR* 37(4); Van Mieghem (2003), *MSOM* 5(4) review; Birge & Louveaux textbook: all from memory, unverified | standard |
| 3 | Fixed-charge expansion / lot-sizing: build early to avoid a setup; option value of waiting under irreversibility | Wagner & Whitin (1958), *MS*; Dixit & Pindyck (1994), *Investment under Uncertainty*: from memory, unverified | close to standard |
| 4 | Flexibility vs. capacity as substitutes; design-for-flexibility in engineering systems | Fine & Freund (1990), *MS* 36(4); de Neufville & Scholtes (2011), *Flexibility in Engineering Design*: from memory, unverified | close to standard |
| Policy comparison | Committed vs. flexible government policy across two periods | Chemama, Cohen, Lobel & Perakis (2019), *MS* 65(2), project reading note `lit/reports/09_reading_notes.md` (not re-read). Their flexibility gain comes from a strategic supplier and demand correlation, both absent here | different mechanism; not a source of novelty |

Chronopoulos et al. (JEDC 2015) is listed in `lit/reports/03_or_modeling.md` as a staged real-options reference. I have not checked it.

**Would a referee say "this is X applied to noise"?** Yes: two-stage capacity expansion with irreversibility, fixed-charge recourse and a flexibility premium, with dB in place of units of capacity. The proofs are textbook (convexity, concavity of a minimum of affine functions).

**What is left that is specific to data-center agreements?** Only the mapping from clauses to policies. The observed noise clauses implement REACT (Loudoun III.E.b–c: study after each CO, mitigate within 60 days). The one forward-looking upgrade clause (Frye 2.1) is an unconditional replace-before-expansion-CO mandate, i.e. a fixed upfront requirement with very large $F$. The model says the optimal requirement is either a tightened target (Result 2) or a top-up triggered by a *compliant* study with small headroom (Result 3). It also says the agreement should price upgrade readiness explicitly (Result 4). No sampled clause does any of these [inference; the sample is small and mostly drafts, so "absent" is not "rare"]. This is a useful framing paragraph for the paper, not a contribution.

**Strongest reason this verdict could be wrong.** Results 2–4 rely on $L$ being independent of $X_1$ and on load being unobservable before study 2. If the first study is informative about future load, or the contract can index requirements to observable load bands (advisor note §5.3), the contingent rule could differ from a fixed margin in ways not covered here. That case overlaps the learning add-on (05) and remains open.

## 5. What would change the verdict

1. **Load observable and contractible before the upgrade** (load bands, phase announcements), with lead time $\beta_{2j}$ so that the upgrade must start before the need is known. That is a timing / lead-time problem with a contractual trigger. It is still close to capacity planning with lead times, but the trigger design (study vs. load band vs. CO) could be paper-specific.
2. **Correlation between $X_1$ and $L$.** The study would then carry information and the margin would depend on $X_1$. This is the learning add-on's territory.
3. **Combining with Section 4 hidden effort.** A margin requirement changes the developer's private return to effort, much as $\beta$ does in the Section 4 reversal. Whether a stricter target crowds out effort would be a non-standard interaction, but that is two changes, not one.
4. **Package-dependent period-1 correction cost** (an upgrade-ready design that also makes today's correction cheaper). This can make margin and accommodation complements and overturn Result 4(b).
5. **Evidence that agreements actually price accommodation or require margins** would make the clause-to-policy mapping a contribution. Executed agreements from multi-phase campuses (Cedar Rapids QTS, El Paso phases) are where to look.
