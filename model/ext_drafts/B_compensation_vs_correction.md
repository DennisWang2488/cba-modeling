# Extension B: compensating residents instead of correcting

Draft for discussion, 2026-10-15. Builds on Extension 1 (`model/requirement_game_v0.tex`, Section 3) with $g=0$ and Version C (hidden effort). One change: after opening, the measured shortfall $Z_1$ may be met by compensation to nearby residents instead of physical correction.

Verification script: `scratchpad/B/verify_B.py` (session scratchpad, not in the repo); its full output is in `scratchpad/B/verify_B_output.txt`. Every number below is copied from that output.

**Short version.** The useful result is not "compensate versus correct". That comparison is Pigou or least-cost-avoider logic (Proposition B1). What matters is the **payment base** of the compensation clause:

- *Persistence-based* compensation is owed only while the exceedance lasts. The developer can stop it by correcting, so its per-dB cost is $\min\{\gamma,t\}\le\gamma$, and the interim harm $h\beta$ from correction stays unpriced.
- *Shortfall-based* compensation is a claim that crystallises on measured early exceedance and survives later correction (a buyout put). The developer must then buy the residents' consent to correct, and that side payment prices the interim harm.

With bargaining among a few near households, the shortfall-based claim implements first best. The persistence-based option cannot, whenever correction is worth doing (Proposition B4). This is Coase, Calabresi–Melamed and Edlin–Reichelstein applied to the remedy-for-breach question; the novelty is modest (Section 5).

---

## 1. Setup change

### 1.1 Clause motivation

- `deforest-033`: the developer "will commit to purchase any residentially improved property … within ¼ mile of the Development, if the owner of that property is materially adversely affected by noise, vibration…". The coding has verification `third_party`, enforcer `affected property owner`, remedy `none stated`, and `q_status = absent` (no amount stated).
- `deforest-034`: eligibility requires a baseline valuation, and claims must be made **within one year following commencement of operations**. Inference: the claim crystallises on early operating effects, so it is closer to the shortfall-based base defined below than to a per-period payment.
- `festus-056`–`060` (found while checking; not in the brief): a voluntary buyout program for 11 + 1 named residences, open until 36 months after the occupancy permit, at fair market value as of June 1, 2025 plus 10%. This is a resident-held put option at a pre-project valuation. Its trigger is the resident's own election, not a measurement.
- `cedar_google-085`/`086`/`088`: flat Community Betterment Fund payments of \$400,000 per building per year, capped at \$6M per building. These are community-wide, outcome-independent transfers. They enter Proposition B7 as the fund that compensation crowds out.

The sample has two outcome-linked buyout clauses (deforest, festus) and no per-period noise compensation clause. The per-period form below is **hypothetical** and is kept as the comparison case.

### 1.2 Model

Everything in Extension 1 with $g=0$ is unchanged:

- effort $e\in[0,1]$ at cost $ke^2/2$;
- the package works with probability $e$, independently of $X$;
- $Z_1=(X-a)_+$ if the package works and $Z_1=X$ otherwise, so $\mathbb E[Z_1\mid e]=m(e):=M-eA$;
- no opening delay;
- correction costs $\gamma$ per dB and takes $\beta$ days per dB, during which near residents suffer $h$ per day, so interim harm is $h\beta$ per dB.

New primitives:

- **Persistent harm.** An uncorrected dB harms near residents $\eta$ per day over horizon $H$. Write $D:=\eta H$ for the persistent harm per dB. (Notation clash: in Extension 2, $H$ denotes operating harm in $W_C$. Here $H$ is the horizon.)
- **Compensation price** $t$ per dB of $Z_1$, paid to near residents. Two forms map to $t$: a per-period rate $s$ gives $t=sH$; a buyout appears in Remark B6.
- **Outcome payment** $p$ to the city. It stays at $\bar p=0$, the weak post-opening consequence of Extension 1. Assumption, labelled: compensation owed to identifiable harmed households is enforceable up to $\bar t$ (private enforcer, third-party verification in `deforest-033`), while payments tied to the correction obligation are not.

**Post-opening remedy regimes** (the one change):

| Regime | Rule | Developer pays per dB | Harm per dB |
|---|---|---|---|
| Corr | correction mandatory (Extension 1, $g=0$, $p=0$) | $\gamma$ | $h\beta$ |
| Opt | persistence-based: compensation $t$ owed only if the developer does not correct; developer chooses | $\min\{\gamma,t\}$ | $h\beta$ or $D$ |
| Comp | shortfall-based: residents hold a claim $tZ_1$ that crystallises at the study and survives correction; correction not required | $t$ (before renegotiation) | $D$ (before renegotiation) |

**Welfare.** Propositions B1–B6 use the Extension-2 benchmark $\alpha=\kappa=1$, so transfers cancel. Proposition B7 uses weights with binding developer participation.

**Per-dB reduction (Lemma 0).** In each regime the remedy choice and payments are linear in $Z_1$, and the per-dB comparison does not depend on $Z_1$. Hence each regime is summarised by a developer per-dB cost $\rho_D$ and a social per-dB cost $\rho_S$:
$$
e(\rho_D)=\min\Bigl\{1,\tfrac{\rho_D A}{k}\Bigr\},\qquad
C(\rho_D,\rho_S)=K_0+\tfrac{k}{2}e(\rho_D)^2+\rho_S\,m\bigl(e(\rho_D)\bigr),\qquad K_0:=c+vd .
$$
Define $F(\rho):=C(\rho,\rho)-K_0=\min_{e\in[0,1]}\{ke^2/2+\rho\,m(e)\}$. For given $\rho_S$, $C$ is minimised at $\rho_D=\rho_S$.

*Proof.* The expression is strictly convex in $e$ with minimiser $\min\{1,\rho_SA/k\}=e(\rho_S)$, and $e(\cdot)$ is non-decreasing. $\square$

The first best within $g=0$ uses the ex-post-efficient remedy, $\rho^*:=\min\{\gamma+h\beta,\,D\}$, and effort $e^{FB}=e(\rho^*)$.

---

## 2. Results

### Proposition B1 (ex post remedy; derived, standard)

Given $Z_1>0$, participation slack, and weights $(\alpha,\kappa)$, the social per-dB cost of correction is $\kappa\gamma+h\beta-(\alpha-\kappa)p$; that of compensation is $D-(\alpha-\kappa)t$. Compensation is socially preferred iff
$$
D-h\beta-\kappa\gamma\;<\;(\alpha-\kappa)(t-p).
$$
With $\alpha=\kappa=1$ this is $D<\gamma+h\beta$, whatever the value of $t$.

*Proof.* Direct accounting. Each dollar transferred enters $W_C$ with weight $\alpha$ and $U$ with weight $-\kappa$. $\square$

With $\alpha>\kappa$ and slack participation, the term $(\alpha-\kappa)t$ rewards compensation simply because it extracts rent, so the jurisdiction would push $t$ to $\bar t$ for reasons unrelated to noise. That is why the weighted case is treated with binding participation (B7).

### Proposition B2 (incentives and the option, no renegotiation; derived, standard)

Take $p=0$, known $\gamma$, and no renegotiation.

1. The developer's per-dB costs are $\rho_D^{Corr}=\gamma$, $\rho_D^{Comp}=t$, and $\rho_D^{Opt}=\min\{\gamma,t\}$. Hence $e^{Opt}\le\min\{e^{Corr},e^{Comp}\}$. Adding a compensation option to mandatory correction never raises effort. Mandating compensation raises effort iff $t>\gamma$.
2. Opt$(t)$ produces the same outcome as Corr when $t\ge\gamma$ and as Comp$(t)$ when $t<\gamma$. So the jurisdiction choosing the remedy ex ante weakly dominates giving the developer the option. The domination is strict whenever the best Comp price exceeds $\gamma$.
3. If interim harm were also paid ($p=h\beta$) and $t=D$, then Opt gives $\rho_D=\rho_S=\rho^*$. This is first best: a liability rule with full damages and the injurer's choice of abatement.
4. *Gate corollary.* Under $g=1$, letting the developer open without correcting by paying $tZ_1$ gives $\rho_D=\min\{\gamma+\pi\beta,t\}$. A compensation escape dissolves the gate's hostage unless $t\ge\gamma+\pi\beta$.

*Proof.*
1. The developer minimises a linear per-dB cost, so effort follows from (eq. effort) of the v0 note, and $e(\cdot)$ is monotone.
2. Under Opt the choice does not depend on $Z_1$, so $(\rho_D,\rho_S)$ equals one of the two mandatory pairs.
3. The developer corrects iff $\gamma+h\beta\le D$, which is efficient, and pays exactly $\rho^*$. Then apply Lemma 0.
4. Same argument as part 1 with the gate cost $\gamma+\pi\beta$. $\square$

### Proposition B3 (commit to an ex-post-inefficient remedy; derived)

Take $p=0$, no renegotiation, $\bar t\ge D$, $h\beta>0$, $A>0$, and $\gamma A<k$. Then:

1. If $D\le\gamma+h\beta$, Comp with $t=D$ attains the $g=0$ first best and strictly beats Corr.
2. There is a threshold $D^{**}>\gamma+h\beta$ such that Comp$(t=D)$ beats Corr iff $D\le D^{**}$. $D^{**}$ solves $F(D^{**})=C^{Corr}-K_0$. This needs $M>A$. If $M=A$ (that is, $X\le a$ a.s.), then $F\le k/2$, and Comp beats Corr for every $D$ whenever $C^{Corr}-K_0>k/2$.

So the jurisdiction may commit to letting a correctable exceedance persist, paid, even though correction is cheaper ex post. The reason is that compensation is the only post-opening consequence that bites before opening.

*Proof.*
1. Here $\rho^*=D=\rho_S^{Comp}$ and $\rho_D=t=D$, so Lemma 0 applies.
2. $F$ is continuous and non-decreasing, with $F'(\rho)=m(e(\rho))\ge M-A$ by the envelope theorem; when $M>A$ it is strictly increasing and unbounded. At $D=\gamma+h\beta$ we have $F(\gamma+h\beta)=C(\gamma+h\beta,\gamma+h\beta)-K_0<C(\gamma,\gamma+h\beta)-K_0=C^{Corr}-K_0$. The inequality is strict because $e(\gamma)<e(\gamma+h\beta)$ (using $\gamma A<k$ and $h\beta>0$) and the problem is strictly convex in $e$. The intermediate value theorem then gives the threshold. $\square$

B3 is the Extension-1 result ($h^*<v$) in a new place. Both say that weak post-opening consequences make it worth committing to a remedy that is inefficient ex post.

### Proposition B4 (entitlement location with renegotiation; derived)

Now allow ex post Nash bargaining between the developer and the near residents, treated as one party (few households, no holdout), with developer share $\theta\in[0,1]$, complete information and known $\gamma$. Let $S:=D-\gamma-h\beta$ be the joint surplus from correcting.

1. **Comp + renegotiation.** The remedy is ex post efficient. The developer's per-dB cost is $\rho_D=t-\theta S^+$ and the social cost is $\rho_S=\rho^*$. The price
$$
t^\dagger=\rho^*+\theta S^+\in[\rho^*,D]
$$
implements the $g=0$ first best. So $\bar t\ge D$ is always sufficient, and $t=D$ is exact when $\theta=1$.
2. **Opt + renegotiation.** The remedy is ex post efficient, but $\rho_D\le\gamma$ for every $t$. If $D>\gamma$, $h\beta>0$ and $\gamma A<k$, effort is strictly below $e^{FB}$ and welfare strictly below first best for every $t$. If $D<\gamma$, $t=D$ attains first best.

*Proof.*

Part 1. The default is persistence: the developer pays $t$ and the residents get $t-D$. If $S>0$, the parties switch to correction: residents keep the claim and pay the developer $\sigma=\gamma+\theta S$ to correct. The developer's net cost is $t+\gamma-\sigma=t-\theta S$. If $S\le0$ there is no deal and the cost is $t$. Joint payoffs always realise $\max\{-D,-(\gamma+h\beta)\}$, so $\rho_S=\rho^*$. Setting $t=t^\dagger$ gives $\rho_D=\rho^*$. Apply Lemma 0. Finally, $t^\dagger\le D$ because, for $S>0$, $\gamma+h\beta+\theta S\le\gamma+h\beta+S=D$.

Part 2, case by case:

- If $t\ge\gamma$ the default is correction, and $\rho_D=\gamma-\theta(-S)^+\le\gamma$.
- If $t<\gamma$ the default is compensation, and $\rho_D=t-\theta S^+<\gamma$.
- Hence $\rho_D\le\gamma<\min\{\gamma+h\beta,D\}=\rho^*$ when $D>\gamma$. So $e(\rho_D)\le e(\gamma)<e(\rho^*)$, and strict convexity in $e$ gives a strict loss.
- If $D<\gamma$, set $t=D$: the default is compensation, $S<0$, there is no deal, and $\rho_D=D=\rho^*$. $\square$

The bargaining formula was also checked by brute-force Nash bargaining in the script.

**Reading.** The option lets the developer fall back on correction without the residents' consent, so it never pays for $h\beta$. A shortfall-based claim forces the developer to buy that consent, and the price of consent includes $h\beta$. In Calabresi–Melamed terms, the residents' claim becomes property-rule-like once it survives correction and is waivable only by agreement.

In clause terms, inference only: the one-year claim window of `deforest-034` and the post-occupancy window of `festus-058` make the buyout depend on early operating exposure, which is the shortfall-based form.

### Proposition B5 (when the option has value: private correction cost; derived)

Let $\tilde\gamma\sim G$ on $[0,\bar\gamma]$ with continuous density. It is realised after the study, observed only by the developer, independent of $X$ and $e$. Take Opt$(t)$, $p=0$, no renegotiation. The developer corrects iff $\tilde\gamma<t$, so
$$
\rho_D(t)=\mathbb E\min\{\tilde\gamma,t\},\qquad
\rho_S(t)=\mathbb E\bigl[(\tilde\gamma+h\beta)\mathbf 1\{\tilde\gamma<t\}\bigr]+D\,(1-G(t)).
$$
The ex-post-efficient price is $t_0:=D-h\beta$. If $t_0\in(0,\bar\gamma)$, $h\beta>0$, $A>0$ and $e(\rho_D(t_0))<1$, then every minimiser of $C(t)$ satisfies $t^*>t_0$. The option contract over-prices the compensation branch and accepts excess correction to recover upfront effort.

*Proof.* Write $C(t)=K_0+ke^2/2+\rho_S m(e)$ with $e=e(\rho_D(t))$. Then
$$
C'(t)=(ke-\rho_SA)\,e'(t)+\rho_S'(t)\,m(e),\qquad \rho_S'(t)=(t+h\beta-D)\,g(t).
$$
On $[0,t_0]$, $\rho_S'\le0$. Also $\rho_S(t)-\rho_D(t)=h\beta G(t)+(D-t)(1-G(t))>0$ for $t<D$. Where $e$ is interior, $ke=\rho_DA$, so $ke-\rho_SA<0$; where $e=1$, $e'=0$. Together with $e'\ge0$ this gives $C'\le0$ on $[0,t_0]$, so $C$ is minimised over $[0,t_0]$ at $t_0$. At $t_0$, $\rho_S'(t_0)=0$, $ke-\rho_SA=-h\beta A<0$ and $e'(t_0)=(1-G(t_0))A/k>0$, so $C'(t_0)<0$. A minimiser of the continuous function $C$ exists on $[0,\bar\gamma]$, and every such minimiser lies above $t_0$. $\square$

This is the only case in the note where the developer's option has value. In the numerical example it is still beaten by Comp$(t=D)$ without renegotiation (Section 3).

### Remark B6 (capped buyout as a threshold scheme; derived, standard: Innes 1990)

A buyout bounds the developer's payment in every realisation by $K$ (net cost of buying the affected houses). Among schedules $P(z)\in[0,K]$, the upfront incentive $\mathbb E[P(X)]-\mathbb E[P((X-a)_+)]$ is at most $K\int(f_{\text{fail}}-f_{\text{work}})^+$. A threshold $P=K\,\mathbf 1\{f_{\text{fail}}(z)>f_{\text{work}}(z)\}$ attains this bound.

*Proof.* Maximise the integrand pointwise. $\square$

Under MLRP the set where $f_{\text{fail}}>f_{\text{work}}$ is $\{z>\bar z\}$. "Materially adversely affected" is a threshold trigger of this shape, while a capped per-dB rule $\min\{tz,K\}$ is weakly worse. Inference only: whether the legal threshold sits near the likelihood-ratio threshold is unknowable from the text.

Caveat: a buyout also **relocates** the resident, which ends that household's exposure. It is therefore partly a remedy, not only a transfer, and this note does not model that.

### Proposition B7 (two groups, fund crowding; derived)

There are two groups:

- **Near residents** bear $h\beta$ and $D$ and receive the compensation. The jurisdiction weights their harm by $\omega$ and their money by $\alpha_N$.
- **The rest** receive the fund $f$ (weight $\alpha_R$) and would bear $b$ per day of delay. There is no delay at $g=0$, so $b$ enters only through $d$.

Developer participation binds, with $f$ absorbing rent as in Proposition 7 of the v0 note, so every dollar of expected compensation is a dollar out of the fund. Under Comp without renegotiation, with $\Delta:=\alpha_R-\alpha_N$, the jurisdiction minimises
$$
L(t)=\omega D\,m(e)+\alpha_R\tfrac{k}{2}e^2+\Delta\,t\,m(e),\qquad e=tA/k .
$$

1. If $2\alpha_N>\alpha_R$, $L$ is strictly convex and an interior optimum is
$$
t^*=\frac{\omega D-\Delta Mk/A^2}{2\alpha_N-\alpha_R}.
$$
Otherwise the solution is at a corner.
2. If $\alpha_N=\alpha_R$, then $t^*=\omega D/\alpha_R$: compensation equals the harm converted into fund units, and near residents are held exactly harmless in the jurisdiction's weights. The expected compensation $t^*m(e)$ is paid entirely by the rest, through a smaller fund.
3. At an interior optimum, near residents' weighted net per dB is
$$
\alpha_Nt^*-\omega D=\frac{\Delta\,(\omega D-\alpha_NMk/A^2)}{2\alpha_N-\alpha_R}.
$$
With $\Delta>0$ they are under-compensated iff $\omega D<\alpha_NMk/A^2$. If $t^*\le0$ the jurisdiction pays no compensation, and because compensation is the only consequence, upfront effort is zero.

*Proof.* Substitute $f$ from the binding participation constraint into $\omega(-Dm)+\alpha_Ntm+\alpha_Rf$ and drop terms independent of $t$. Then
$$
L'(t)=\tfrac{A^2}{k}(\alpha_Rt-\omega D)+\Delta\bigl(M-2tA^2/k\bigr),\qquad L''=\tfrac{A^2}{k}(2\alpha_N-\alpha_R),
$$
and parts 1–3 follow by algebra. $\square$

**Distributional reading (inference).** The no-gate regime moves the cost of an unmet standard from the rest and the developer (delay, $b$ and $\pi$) onto near residents ($h$, $D$). Compensation under binding participation moves it back onto the rest. A jurisdiction that values fund dollars above near-resident dollars cuts compensation, and with it upfront effort. The efficiency loss and the distributional loss coincide.

---

## 3. Numerical check

Script: `verify_B.py`. Main example:

- $X\sim U[0,2]$, $a=1$, so $A=0.75$, $M=1$ and $\mathbb E[(X-a)_+]=0.25$;
- $k=1$, $\gamma=0.1$, $h=1$, $\beta=0.7$, so $h\beta=0.7$ and $\gamma+h\beta=0.8$;
- costs are reported net of $K_0$.

Monte Carlo (2M draws) matches the closed form:

| $(\rho_D,\rho_S)$ | Closed form | Monte Carlo |
|---|---|---|
| $(0.1,\,0.8)$ | 0.7578 | 0.7581 |
| $(1,\,1)$ | 0.7188 | 0.7185 |
| $(0.9,\,0.8)$ | 0.6228 | 0.6230 |

**B2.** Under Opt, every $t\in\{0.05,0.1,0.5,1\}$ reproduces either Corr ($t\ge\gamma$: cost 0.7578, $e=0.075$) or Comp$(t)$ ($t=0.05$: $e=0.038$). With $p=h\beta$ and $t=D$, Opt equals the first best: 0.4297 for $D=0.5$ and 0.6200 for $D=1$.

**B3.** Corr gives $e=0.075$ and cost 0.7578. $D^{**}=1.0951$ from both root-finding and the closed form $D-\tfrac{A^2}{2k}D^2=C^{Corr}$.

| $D$ | Comp$(t=D)$ cost | $e$ | Corr cost | $g=0$ first best |
|---|---|---|---|---|
| 0.5 | 0.4297 | 0.375 | 0.7578 | 0.4297 |
| 0.8 | 0.6200 | 0.600 | 0.7578 | 0.6200 |
| 1.0 | 0.7188 | 0.750 | 0.7578 | 0.6200 |
| 1.095 | 0.7578 | 0.821 | 0.7578 | 0.6200 |
| 1.2 | 0.7950 | 0.900 | 0.7578 | 0.6200 |

At $D=1$, letting the noise persist and paying for it beats mandatory correction, 0.7188 against 0.7578, although correction is 20% cheaper ex post (0.8 against 1.0).

**B4.** For $D\in\{0.5,1\}$ and $\theta\in\{0,0.5,1\}$, Comp + renegotiation at $t^\dagger$ reaches the first best exactly. The first best is 0.4297 ($e=0.375$) at $D=0.5$ and 0.6200 ($e=0.600$) at $D=1$. The prices $t^\dagger$ are 0.8, 0.9 and 1.0 at $D=1$, all $\le D$.

Opt + renegotiation, optimised over a grid of $t\in[0,3]$, does worse:

| $D$ | Best Opt + renegotiation | First best |
|---|---|---|
| 0.5 | 0.4747 | 0.4297 |
| 1.0 | 0.7578 | 0.6200 |

The brute-force Nash bargaining matches the formula.

**B5.** $\tilde\gamma\sim U[0,0.4]$, $D=1$, $t_0=0.3$.

- $C'(t_0)=-0.0984$, and $\max C'$ on $(0,t_0]$ is $-0.0984<0$.
- $t^*=0.3305>t_0$, with $C(t^*)=0.80229<C(t_0)=0.80378$.
- For comparison: Corr 0.810, Comp$(t=D)$ 0.7188, first best 0.6660.

The option's information value is small next to its incentive loss.

**B6.** With $X\sim\text{Gamma}(2,1)$, $a=1$ and $K=1$, the likelihood ratio exceeds 1 iff $z>1/(e-1)=0.582$. The threshold scheme attains the bound 0.3532. The best capped linear rule gives 0.3342. In the uniform main example the two tie at 0.5000, because the densities coincide on $(0,1]$: the gain needs MLRP with a non-flat ratio.

**B7.**

| $(\omega,\alpha_R,\alpha_N,D)$ | $t^*$ | $e$ | Near net $\alpha_Nt^*-\omega D$ |
|---|---|---|---|
| $(1,1.5,1.5,1)$ | 0.6667 | 0.500 | 0 |
| $(1,1.5,1.0,1)$ | 0.2222 (numeric = formula) | 0.167 | −0.778 (sign formula −0.778) |
| $(1,1.5,1.0,0.6)$ | formula −0.578, corner $t^*=0$ | 0 | — |
| $(1,2.0,1.2,1)$ | formula −1.056, corner $t^*=0$ | 0 | — |

---

## 4. Standard versus possibly new

- **B1 is standard.** It is the least-cost-avoider / Pigou comparison. The weighted version only adds rent extraction.
- **B2 is standard.** It is a liability rule with the injurer's choice of abatement, and full damages give first best (Kaplow and Shavell 1996). That an option a developer exercises uniformly is replicated by an ex ante assignment is trivial.
- **B3 is standard logic.** It is commitment to an ex-post-inefficient sanction for ex ante incentives, the same as $h^*<v$ in Extension 1 and the hostage logic of Babich–Tang. The only specific content is that the "sanction" is tolerated persistent noise.
- **B4 is closest to new, but a referee will cite** Coase, Calabresi–Melamed, Kaplow–Shavell (property rules suit settings where bargaining is cheap: few households within ¼ mile), and especially **Edlin and Reichelstein (1996, AER), "Holdups, standard breach remedies, and optimal investment"**. That paper shows how the remedy for breach plus renegotiation determines investment incentives, which is structurally our upfront-effort problem. What may be new is the application: the payment base of community compensation clauses (shortfall-based versus persistence-based) decides whether interim harm is priced. The data link is that buyout clauses have early claim windows (`deforest-034`, `festus-058`) while correction clauses have no stated remedy. I would not claim more than an application.
- **B5 is close to standard.** It is a second-best distortion of a liability price under private abatement cost. The direction (over-price the compensation branch) is a clean envelope result, but I would expect it in the law-and-economics literature on undercompensatory damages.
- **B6 is standard** (Innes 1990, limited-liability bang-bang contracts).
- **B7 uses a standard technique** (rent extraction with distributional weights). The interpretation that the rest of the community pays near residents' compensation through fund crowding, and that a majority-weighted jurisdiction under-compensates and thereby under-incentivises, is project-specific and fits the observed clauses: fund in Cedar Rapids, buyout in DeForest and Festus. It is not a theory contribution.

---

## 5. Strongest reason this may be wrong

1. **Asymmetric enforceability is assumed, not shown.** Everything interesting (B3, B4) requires $\bar p\approx0$ for correction-linked payments but $\bar t\ge\rho^*$ for resident compensation. If either is enforceable to the same degree, Extension 1's gate result (Proposition 5(1) of the v0 note, with $p=h\beta$) already gives first best, and compensation adds nothing. The data cannot settle this:
   - `deforest-033` has no amount (`q_status = absent`), remedy "none stated", and an undefined "materially adversely affected" standard;
   - Festus is a voluntary put, not measurement-linked;
   - we observe no claims or enforcement.
2. **A buyout is not a transfer with harm persisting.** It relocates the household. Social cost becomes moving costs plus the subjective premium plus the harm to the next occupant (capitalised in resale value), not $D$. The resident's exercise decision ignores the next occupant's harm (borne by the developer through the resale price), so exercise can be excessive. This changes $\rho_S$ under Comp and could reverse B3's ranking.
3. **Renegotiation in B4 assumes one bargaining party.** With heterogeneous households, holdouts and free-riding over a non-excludable good (correction benefits all near households), Coasean bargaining can fail, and B3's no-renegotiation world applies. The sample cannot say how many households sit within ¼ mile of each site (Festus names 12).
4. **Linearity.** Per-dB constant costs make every remedy choice uniform across $Z_1$, which drives B2(2). With convex correction cost, or a household-level threshold harm, the developer's option would vary with $Z_1$ and could have value even with known costs. That case is not derived (conjecture: B4's ranking survives, because the interim-harm wedge persists per dB).

What the data cannot rule out: that buyout clauses are negotiated mainly to buy near-resident consent at zoning (a participation payment, outcome-independent like the Festus list), with no incentive role at all. In that case the incentive analysis here is beside the point, and only B7's distributional accounting applies.
