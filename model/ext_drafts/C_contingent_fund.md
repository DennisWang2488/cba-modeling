# Extension C: a performance-contingent community fund (endogenous cap)

Draft, 2026-10-15. Builds on Version C of `model/requirement_game_v0.tex` (Sections 2.2 and 3, Proposition 6). Verification script: `scratchpad/C/verify_C.py`, with output in `scratchpad/C/out.txt`. The two-crossing example is in `scratchpad/C/extra_C.py`. The scratchpad is `/private/tmp/claude-501/-Users-dennis-fun-projects-cba-modeling/2a474050-fd7f-4790-a8e3-209036663af3/scratchpad/C/`.

Status labels follow the note: **derived** means proved here; **standard** means a referee would recognise it; **numerical** means shown only in the examples; **conjecture** means not proved.

---

## 0. Clause motivation (what the files say)

Rows read from `dataset/clauses_v1.1.csv`:

- `cedar_google-085`/`-086`: annual Community Betterment Payments of \$400,000 per data-center building, starting "January 1 following the completion of each Data Center building ... as evidenced by ... an occupancy permit", for up to 15 years. `-088`: an aggregate cap of \$6M per building. `-089`: a project cap of \$36M.
- `cedar_qts_full-179`: up to 20 annual payments of \$300,000 per project phase, with \$6M per phase (`-181`) and \$18M in total (`-182`). `-143`: each year's grant is conditioned on the developer being current on these payments. `-183`: the developer may prepay at an 8% NPV.
- `cedar_google-081` and `cedar_qts_full-154`: if the City fails to pay its rebates or grants (non-appropriation or court invalidation), the developer may terminate, or **withhold** fund payments up to the unpaid amount.

What the files say: the fund is **flat**. It starts after occupancy, is capped, and is tied to the city's own incentive payments, not to any mitigation outcome. No row in the sample makes a fund payment depend on a study result.

What I infer (not in the files): (a) payments that start after occupancy are paid out of post-opening rents, so their size is limited by what the developer can be made to pay after opening; (b) the withholding right in `-081` shows that the developer can stop paying ex post when its side of the deal is not honoured. Both motivate an ex-post payment bound $L$. The contingent fund modelled below is **hypothetical**: it does not appear in the sample.

---

## 1. Setup change (one change relative to Version C)

Everything in Version C is kept: $m=1$, the design is verified, hidden effort $e\in[0,1]$ costs $ke^2/2$, and the package works with probability $e$, independently of $X$. The gate $g\in\{1,0\}$ is as in Extension 1. The per-dB developer cost (excluding the fund) is $G_g:=\gamma+\pi\beta g$, and the per-dB social cost is $\gamma+\beta s_g$, with $s_1=v$ and $s_0=h$. Write

$$p_g^{FB}:=\beta(s_g-\pi g)\quad(p_1^{FB}=b\beta,\ p_0^{FB}=h\beta),$$
$$C_g(e)=c+vd+\tfrac{k e^2}{2}+(\gamma+\beta s_g)(M-eA),\qquad K_g(e)=c+\pi d+\tfrac{ke^2}{2}+G_g(M-eA).$$

$K_g$ is the developer's real cost. The identity $C_g-K_g=bd+p_g^{FB}(M-eA)$ is checked in the script, section 8.

**Additional distributional assumptions.** $X$ has support $[0,\bar X]$ with $\bar X<\infty$ (relaxed where stated), $\Pr(X=0)=0$, and a density $\varphi$ that is positive and nonincreasing on $(0,\bar X]$. Uniform and truncated exponential distributions satisfy this. Let $\Phi$ be the law of $Z_1$ when the package fails, which is the law of $X$. Let $\Psi$ be the law of $Z_1$ when it works, which is the law of $(X-a)_+$. Let $P_0:=\Pr(X\le a)=\Psi(\{0\})$. Two facts are used repeatedly:

- $Z_1=0$ arises only if the package works, since $\Phi(\{0\})=0$.
- $Z_1>\bar X-a$ arises only if it fails, since $\Psi((\bar X-a,\bar X])=0$, and $\Phi((\bar X-a,\bar X])>0$ when $a>0$.

**The single change.** The flat fund $f$ of Proposition 6 becomes a schedule $f(Z_1)$, paid by the developer to the city after opening (as in `cedar_google-086`). The linear case is $f(z)=f_0+pz$. Three constraints apply:

$$\text{(LL}^-)\ f(z)\ge 0\ \ \forall z \quad(\text{the city never pays the developer; the fund cannot go negative}),$$
$$\text{(LL}^+)\ f(z)\le L\ \ \forall z\quad(\text{ex-post capacity: the most the developer can be held to after opening}),$$
$$\text{(PC)}\ \ \mathbb E_e[f]\le \rho-K_g(e),\qquad \rho:=R-\underline U.$$

Here $\rho$ is the developer's ex-ante rent. $L$ is a separate primitive. If all costs are sunk at payment time and the developer's ex-post walk-away value is $\underline U$, then $L=\rho$. A cheap ex-post exit, or the withholding right in `cedar_google-081`, makes $L<\rho$.

**Incentives.** Let $\Delta_f:=\mathbb E_\Phi f-\mathbb E_\Psi f$, the expected extra fund payment when the package fails. The developer's best response is
$$e=\min\Bigl\{1,\frac{G_gA+\Delta_f}{k}\Bigr\},\qquad \text{so effort } e \text{ needs } \Delta_f=D_g(e):=ke-G_gA .$$
For a linear fund, $\Delta_f=pA$. This is the formula $e(p)$ of the note.

**Welfare.** Use $W_C+\kappa U$ with $\kappa=1$ and weight $\alpha\ge1$ on fund receipts (Extension 2). Then
$$W=R-C_g(e)+(\alpha-1)\,\mathbb E_e[f].$$
With $\alpha=1$ only effort matters, and the fund's shape matters only through feasibility.

---

## 2. Results

### Proposition C1 (the cap is endogenous; derived, standard)

Let $\alpha=1$.

**(a) Ex-post capacity binds (PC slack).** Every $f$ satisfying (LL$^\pm$) has $\Delta_f\le L\,P_0$. The bound is attained by the pass/fail fund $f=L\cdot\mathbf 1\{Z_1>0\}$, which is the same contract as "base $L$, rebate $L$ if the study shows $Z_1=0$". A linear fund attains at most $\Delta_f=(L-f_0)A/\bar X\le LA/\bar X\le LP_0$. The per-dB cap is therefore
$$\bar p=\frac{L-f_0}{\bar X}\ \ (\text{linear}),\qquad \bar p_{\text{eff}}=\frac{L P_0}{A}\ \ (\text{any shape}).$$
First-best effort $e_g^{FB}$ is implementable iff $D_g(e_g^{FB})\le LP_0$; at an interior first best this reads $L\ge p_g^{FB}A/P_0$. A flat component $f_0$ reduces the linear cap one for one: **the flat fund and the incentive part compete for the same ex-post capacity.**

**(b) Ex-ante rent binds ($L=\infty$).** Every $f\ge0$ with $\Delta_f=D$ has $\mathbb E_e f\ge(1-e)D$, with equality iff $f=0$ $\Psi$-a.e. Equality is attained by a top-tail penalty $f=t\,\mathbf 1\{Z_1>\bar X-a\}$. Effort $e\ge e_g(0)$ is implementable iff
$$H_g(e):=K_g(e)+(1-e)D_g(e)\le\rho ,$$
and $H_g'(e)=(1-e)k\ge0$. The implementable set is therefore $[e_g(0),e_g^{\max}(\rho)]$, with $e_g^{\max}$ nondecreasing in $\rho$. A linear fund needs $K_g+D_g(M-eA)/A\le\rho$, and a pass/fail penalty needs $K_g+D_g(1-eP_0)/P_0\le\rho$. Both requirements are stricter, because $(M-eA)/A\ge 1-e$ and $(1-eP_0)/P_0\ge1-e$.

*Proof.* (a) $\Delta_f=\int f\,d(\Phi-\Psi)\le L\int d(\Phi-\Psi)^+=L\cdot TV(\Phi,\Psi)$, since $0\le f\le L$. On $\{0\}$, $\Phi-\Psi$ has mass $-P_0<0$. On $(0,\bar X]$ it has density $\varphi(z)-\varphi(z+a)\ge0$, with $\varphi:=0$ beyond $\bar X$, by monotonicity. So $TV=\int_0^{\bar X}[\varphi(z)-\varphi(z+a)]dz=1-\Pr(X>a)=P_0$, and $f=L\mathbf 1\{z>0\}$ attains it. A linear fund with $0\le f_0+pz\le L$ on $[0,\bar X]$ has $p\le(L-f_0)/\bar X$ and $\Delta_f=pA$. It is one feasible $f$, so $LA/\bar X\le LP_0$. The first-best condition follows because $e$ is increasing in $\Delta_f$ and $C_g$ is decreasing on $[0,e_g^{FB}]$.

(b) $\mathbb E_e f=e\int f d\Psi+(1-e)\int fd\Phi\ge(1-e)\int f d\Phi\ge(1-e)\int f\,d(\Phi-\Psi)=(1-e)D$, using $f\ge0$ twice. Equality requires $\int fd\Psi=0$. The top-tail penalty with $t=D/\Phi((\bar X-a,\bar X])$ achieves it. (PC) then reads $H_g(e)\le\rho$. Differentiating, $H_g'=(ke-G_gA)+(1-e)k-D_g=(1-e)k$. The costs of the linear and pass/fail funds follow from $\mathbb E_e f=p(M-eA)$ with $p=D/A$, and from $\mathbb E_e[t\mathbf 1\{Z>0\}]=t(1-eP_0)$ with $t=D/P_0$. $\square$

Remarks. With unbounded $X$ (for example exponential), a linear fund is infeasible under (LL$^+$), but the pass/fail fund still delivers $LP_0$. The script checks this: $0.3934$ against $1-e^{-0.5}=0.3935$. The bound $(1-e)D$ in (b) is then not attained. For exponential $X$, the likelihood ratio $\varphi(z+a)/\varphi(z)$ is constant on $z>0$.

### Proposition C2 (ex-post capacity and the gate; derived, part (3) numerical)

Let $\alpha=1$, let PC be slack in both regimes, and let the city use the best shape, so the incentive cap is $\bar\Delta=LP_0$ in both regimes. Assume $M>A$, that is, $\Pr(X>a)>0$. Let $V(L):=\min C_0-\min C_1$, the value of gating, where each minimum is taken over implementable effort.

1. If $h\ge v$, the gate is (weakly) optimal for every $L$.
2. If $b\le h<v$, $V$ is nonincreasing in $L$, and $V(L)<0$ once $L P_0\ge \max\{b,h\}\beta A$. Hence there is $\hat L\ge0$ such that **the gate is optimal iff $L\le\hat L$**. A developer that can be held to large post-opening payments does not need to be gated; a weak one does. The gate and the contingent fund are substitutes.
3. If $h<b$, then on any range where both efforts are interior and $LP_0<h\beta A$, $V'(L)=(b-h)\beta AP_0/k>0$. A larger fund then raises the value of the gate. *Numerical:* $V$ can cross zero twice, so the gate is optimal only at intermediate $L$.

*Proof.* With incentive $\Delta\le\bar\Delta$, the city sets $\Delta_g=\min\{\bar\Delta,p_g^{FB}A\}$, and $e_g=\min\{1,(G_gA+\Delta_g)/k\}$. At interior $e_g$, $C_g'(e_g)=ke_g-(G_g+p_g^{FB})A=\Delta_g-p_g^{FB}A$ and $de_g/d\bar\Delta=1/k$. Hence
$$\frac{dV}{d\bar\Delta}=\frac1k\Bigl[(b\beta A-\bar\Delta)^+\mathbf 1\{e_1<1\}-(h\beta A-\bar\Delta)^+\mathbf 1\{e_0<1\}\Bigr]$$
almost everywhere. $V$ is continuous and piecewise $C^1$.

(2) Take $h\ge b$. If the first term is nonzero, then $\bar\Delta<b\beta A$. So $\Delta_0=\Delta_1=\bar\Delta$, $e_0=\min\{1,(\gamma A+\bar\Delta)/k\}\le e_1<1$, and $(h\beta A-\bar\Delta)^+\ge(b\beta A-\bar\Delta)^+$. Thus $dV/d\bar\Delta\le0$. Once $\bar\Delta\ge\max\{b,h\}\beta A$, both regimes are at their first best. For $h<v$, $C_0(e)<C_1(e)$ for all $e$, because $M-eA\ge M-A>0$, so $\min C_0<\min C_1$.

(1) Take $h\ge v$, so $C_1\le C_0$ pointwise. If $e_0\le e_1$, then $C_1(e_1)\le C_1(e_0)\le C_0(e_0)$, since $C_1$ is decreasing on $[0,e_1^{FB}]\ni e_0,e_1$. If $e_0>e_1$, then $\min\{\bar\Delta,h\beta A\}>\pi\beta A+\min\{\bar\Delta,b\beta A\}$, which forces $\bar\Delta>b\beta A$. So $e_1=e_1^{FB}$, and $C_1(e_1)=\min C_1\le\min C_0\le C_0(e_0)$.

(3) In the stated range both indicators equal 1 and both positive parts are active, so the bracket is $(b-h)\beta A$. Multiply by $d\bar\Delta/dL=P_0$. $\square$

The threshold $h^*(0)$ in Proposition 5(2) of the note has a closed form when efforts are interior at $\bar\Delta=0$ (derived; checked against the note's $1.06$):
$$h^*(0)=v-\frac{(A^2/k)\,\pi\beta\,(v-\pi/2)}{M-(A^2/k)\gamma}.$$
Moreover $h^*(0)<b$ iff $M<(A^2/k)(\gamma+\beta b+\beta\pi/2)$. Case (3), with $h\in(h^*,b)$, is non-empty exactly then.

### Proposition C3 (a shortage of ex-ante rent alone never calls for the gate; derived)

Let $\alpha=1$ and $L=\infty$, so only (LL$^-$) and PC constrain the fund, and suppose the top-tail penalty is available ($\Pr(X>\bar X-a)>0$). If $h<v$, then **no gate is strictly better than the gate at every $\rho$ at which the gated project is feasible**. Feasibility of the gate also requires more rent: $\min_e K_1\ge\min_e K_0$.

*Proof.* $K_1-K_0=\pi\beta(M-eA)$ and $D_1-D_0=-\pi\beta A$. So $H_1(e)-H_0(e)=\pi\beta(M-eA)-(1-e)\pi\beta A=\pi\beta(M-A)\ge0$, and therefore $e_0^{\max}(\rho)\ge e_1^{\max}(\rho)$. Let $e_g=\min\{e_g^{\max},e_g^{FB}\}$, and note $C_0<C_1$ pointwise because $h<v$. If $e_1\le e_0^{FB}$, then $e_1\le e_1^{\max}\le e_0^{\max}$ gives $e_1\le e_0\le e_0^{FB}$, and $C_0(e_0)\le C_0(e_1)<C_1(e_1)$. Otherwise $e_0^{\max}\ge e_1>e_0^{FB}$, so $e_0=e_0^{FB}$ and $C_0(e_0)=\min C_0\le C_0(e_1)<C_1(e_1)$. $\square$

Reading C2 and C3 together answers task (ii). The gate is a **substitute for ex-post enforceability, not for rent**. Under the gate, the developer's incentive comes from delay. Delay is a hostage that (LL$^+$) cannot touch, but it destroys value ($\pi\beta+b\beta$ per dB) instead of transferring it. When only ex-ante rent is short (high $\underline U$ from inter-jurisdiction competition, or a mediocre site), a contingent fund that penalises only outcomes a working package cannot produce is cheaper. Its expected cost is $(1-e)$ per unit of incentive, and it is a transfer. Competition among jurisdictions therefore does not by itself justify gating, and it can make the gated project infeasible. Gating is justified when post-opening payments cannot be enforced (small $L$), for example under `cedar_google-081`-style withholding rights. The joint LP in section 3 shows the resulting region: gate iff $L$ is small and $\rho$ is large enough to fund the gate.

### Proposition C4 (why funds might be flat I: the community values cash; derived)

Let $\alpha>1$, and assume PC is slack at the maximal fund: $\rho\ge L+\max_e K_g(e)$. This is Case I, where ex-post capacity binds.

**(a) Optimal shape.** For any target $e$ with $0\le D_g(e)\le LP_0$, the largest expected fund is $L-eD_g(e)$. It is attained only by the **bonus (rebate) form**: pay $L$ unless the study shows $Z_1=0$, and pay $L-r$ with $r=D_g(e)/P_0$ if it does. A per-dB penalty $f_0+pZ_1$ is dominated: for the same incentive it collects $L-p(\bar X-M+eA)\le L-eD$.

**(b) Optimal effort and rebate.** $W(e)=R+(\alpha-1)L-C_g(e)-(\alpha-1)eD_g(e)$ is strictly concave. Its unconstrained maximiser is
$$e^*=\frac{(p_g^{FB}+\alpha G_g)A}{(2\alpha-1)k},\qquad r^*=\frac{A\,[\,p_g^{FB}-(\alpha-1)G_g\,]}{(2\alpha-1)P_0},$$
and the optimum is the projection of $e^*$ onto $[e_g(0),\min\{1,(G_gA+LP_0)/k\}]$. The rebate $r^*$ does not depend on $L$ when interior.

**(c) Flatness.** The flat fund ($r=0$, $f\equiv L$) is optimal iff
$$(\alpha-1)\,G_g\ \ge\ p_g^{FB}\iff\begin{cases}(\alpha-1)(\gamma+\pi\beta)\ge b\beta & (g=1)\\ (\alpha-1)\gamma\ge h\beta & (g=0).\end{cases}$$
If $h\ge b$, flatness without the gate implies flatness with it. **The gate makes a flat fund more likely to be optimal.**

*Proof.* (a) Let $\ell:=L-f\in[0,L]$. Then $\Delta_f=\int\ell\,d(\Psi-\Phi)\le\int\ell\,d\Psi$, and
$$\mathbb E_e\ell=e\int\ell d\Psi+(1-e)\int\ell d\Phi\ge e\int\ell d\Psi\ge e\Delta_f=eD.$$
Equality requires $\int\ell d\Phi=0$. Because $\varphi>0$ on $(0,\bar X]$, $\Psi|_{(0,\bar X]}\ll\Phi$, so $\ell=0$ $\Psi$-a.e. on $(0,\bar X]$ and $\ell$ is supported on $\{0\}$. Then $\Delta_f=\ell(0)P_0$, which requires $D\le LP_0$. For the linear fund, $\mathbb E_e f=f_0+p(M-eA)$ with $f_0\le L-p\bar X$, and $p(\bar X-M+eA)\ge peA=eD$ because $\bar X\ge M$.

(b) $-C_g''=-k$ and $-(\alpha-1)(eD_g)''=-2(\alpha-1)k$. The first-order condition is $p_g^{FB}A-D_g(e)-(\alpha-1)(D_g(e)+ke)=0$, using $-C_g'(e)=p_g^{FB}A-D_g(e)$. Solving gives $e^*$, and $r^*=D_g(e^*)/P_0$.

(c) $r^*\le0$ iff $p_g^{FB}\le(\alpha-1)G_g$. By concavity, the corner $e=e_g(0)$ is then optimal. If $h\ge b$, then $(\alpha-1)(\gamma+\pi\beta)>(\alpha-1)\gamma\ge h\beta\ge b\beta$. $\square$

Interpretation. A rebate also pays for effort the developer would supply anyway, $e_g(0)=G_gA/k$, because it bears $\gamma$ and, under the gate, $\pi\beta$ per dB. A community that values cash ($\alpha>1$) will not give up fund revenue to buy marginal effort when the developer's own exposure $G_g$ is large relative to the uninternalised externality $p_g^{FB}$. The gate raises that exposure. This links the shape of the fund to the opening timing, and it is the most project-specific statement in this draft.

### Proposition C5 (why funds might be flat II: a risk-averse developer; derived, standard)

This is a separate variant, not nested in C1 to C4. Drop (LL$^\pm$) and write $Z_1=M-eA+\varepsilon$, with $\mathbb E\varepsilon=0$, $\operatorname{Var}\varepsilon=\sigma^2$, and $\varepsilon$ independent of $e$. This is the Holmström–Milgrom linear approximation, which ignores bounded support. The developer has mean-variance preferences with coefficient $r$ over its total exposure $(G_g+p)Z_1+f_0$. Let $\alpha=\kappa=1$, so the risk premium is a social cost. Then $e=(G_g+p)A/k$, and with $u:=A^2/k$,
$$p^*=\frac{p_g^{FB}u-r\sigma^2G_g}{u+r\sigma^2}.$$
With $p\ge0$ imposed, the fund is flat iff $r\sigma^2G_g\ge p_g^{FB}u$. If $p<0$ is allowed (feasible with a large $f_0$), $p^*<0$ means the optimal fund partly **insures** the developer's correction risk: the fund is lower when the shortfall is larger.

*Proof.* $W(p)=R-C_g(e(p))-\tfrac r2(G_g+p)^2\sigma^2$, with $dC_g/dp=-(p_g^{FB}-p)u$ at interior $e$. The function is strictly concave, and the first-order condition gives $p^*$. $\square$

As in C4, the developer's existing exposure $G_g$ is what pushes toward flatness, and the gate adds $\pi\beta$ to it. This is the standard background-risk logic of HM (1987).

*Verification cost (remark, trivial).* If conditioning requires a verified post-construction study at cost $\kappa_v$, the flat fund is optimal whenever the welfare gain of the best contingent fund is below $\kappa_v$. Third-party verification is coded for only 62 of 3,572 statements. That is consistent with this explanation but does not test it.

### Remark C6 (binding PC with $\alpha>1$: link to Proposition 6; derived)

If PC binds ($\mathbb E f=\rho-K_g(e)$) and $L$ is large, then $W=R+(\alpha-1)\rho-\alpha K_g(e)-bd-p_g^{FB}(M-eA)$. The target is
$$e^{**}=\min\Bigl\{1,\frac{(G_g+p_g^{FB}/\alpha)A}{k}\Bigr\},$$
which is implemented by any shape with $\Delta_f=D_g(e^{**})$, for example a linear fund with $p=p_g^{FB}/\alpha$ ($=b\beta/\alpha$ under the gate). This is the per-dB version of Proposition 6's $b/\alpha$. The flat fund of Proposition 6 implements only $e_g(0)$ and leaves the gain from $e_g(0)$ to $e^{**}$ unrealised. With $L=\rho$ and the rebate form, feasibility requires $K_g(e^{**})\ge e^{**}D_g(e^{**})$, independent of $\rho$ (derived from $F=\rho-K_g+eD\le L$).

### Task (iv): bonus versus penalty

With risk neutrality and two-sided bounds $[0,L]$, "bonus" and "penalty" are relabellings of the same function. What matters is **which liability side binds**, and both answers come from the same two-line inequality:

- If ex-post capacity $L$ binds and the community values cash (C4), the optimal fund sits at $L$ except at the outcome that **only a working package produces** ($Z_1=0$): a rebate for a clean study, the bonus style.
- If ex-ante rent binds and $L$ is ample (C1(b)), the optimal fund is zero except at outcomes that **only a failing package produces** ($Z_1>\bar X-a$): a large penalty for extreme shortfall, the penalty style.
- A linear per-dB charge, the natural reading of "outcome payment $p$", is never optimal in either case.

All three rest on perfect-signal outcomes, which is the Mirrlees shifting-support logic. They fail if the study measures $Z_1$ with noise (see Section 5).

---

## 3. Numerical check

Example 1: $X\sim U[0,2]$, $a=1$, so $M=1$, $A=0.75$, $P_0=0.5$, $\bar X=2$. Also $k=2$, $\gamma=0.1$, $\pi=1$, $b=2$ ($v=3$), $\beta=0.7$, $c=0.3$, $d=0.1$. The values of $c$ and $d$ are added here and cancel in every comparison. The script discretises $X$ on 4,000 points (400 for the LPs) and solves each shape problem as an LP (scipy HiGHS).

| Check | Formula | Script |
|---|---|---|
| Max $\Delta_f$ with $0\le f\le1$ | $LP_0=0.5$ | LP $0.5000$. Pass/fail $0.5000$. Linear $0.375$ ($LA/\bar X$) |
| Exponential(1), $a=0.5$ | $P_0=0.3935$ | LP $0.3934$ |
| Min $\mathbb E_ef$ s.t. $\Delta_f=D$, $f\ge0$ | $(1-e)D$: $0.18$, $0.27$ | LP $0.18000$, $0.27000$. Zero mass below $\bar X-a$ |
| $dH_g/de$ at $e=0.5$ | $(1-e)k=1$ | $1.00000$ |
| $H_1-H_0$ | $\pi\beta(M-A)=0.175$ | $0.1750$ |
| $e^{\max}_g(\rho=1.2)$ | bisection on $H_g$ | LP: $0.3665$ / $0.5236$; formula $0.3675$ / $0.5257$ (grid error) |
| $h^*(0)$, Example 1 / note example | closed form | $2.4936$ / $1.0556$ (note: 1.06). Root-finding agrees |
| $dV/dp$, $h<b$, interior (note example, $h=1.5$) | $(b-h)\beta A^2/k=0.35$ | $0.3500$ |

**C1 and C2, Example 1 with $h=2.75\in[b,v)$.** First best under the gate needs $L\ge2.10$ with the best shape and $L\ge2.80$ with a linear fund. Without the gate the requirements are $2.89$ and $3.85$. $V(L)$ is nonincreasing; the largest grid increase over all $h\in[b,v)$ in both examples is $8.9\times10^{-16}$. The gate is optimal iff $L\le\hat L=1.772$ with the best shape, and iff $L\le2.363$ with a linear fund.

| $L$ | $e_1$ | $C_1$ | $e_0$ | $C_0$ | gate? |
|---|---|---|---|---|---|
| 0 | 0.300 | 2.395 | 0.038 | 2.570 | yes |
| 1.0 | 0.550 | 2.195 | 0.288 | 2.271 | yes |
| 1.772 | 0.743 | 2.126 | 0.481 | 2.126 | tie |
| 3.0 | 0.825 | 2.119 | 0.759 | 2.048 | no |

**C2(3), the non-monotone case.** This uses the note's own example ($X=a=k=1$, $\gamma=0.1$, $\pi=1$, $b=2$, $\beta=0.7$) with $h=0.9<h^*(0)=1.056<b$. $V(0)=-0.098$. $V$ rises to $+0.056$ at $L=0.2$ and returns below zero. **The gate is optimal only for $L\in[0.127,0.360]$.** A random search over 3,000 draws (with $X=a=1$) found 78 such two-crossing cases.

**C3 (Case II, $L=\infty$).** Over the $\rho$ grid and $h\in\{1,2,2.75,2.95\}$ there are 0 cases with the gate strictly better. At $\rho=1.0$ the gated project is infeasible ($\min K_1=1.11>1$), while the ungated one implements $e=0.348$.

**Joint LP (finite $L$ and $\rho$), Example 1 with $h=2.75$.** G means the gate is optimal; a dot means it is not.

```
rho\L  0.25  0.5  1.0  1.5  2.0  3.0  6.0
 0.8     .    .    .    .    .    .    .
 1.0     .    .    .    .    .    .    .
 1.2     G    G    .    .    .    .    .
 1.5     G    G    G    G    .    .    .
2.0+     G    G    G    G    .    .    .
```

The gate is used only when $L$ is small, and only if $\rho$ can pay for it.

**C4 ($L=2$, $\rho\ge3.4$ so PC is slack, $h=2.75$).** "Brute" means the LP over all shapes $f$ for each $e$ on a grid, then a maximisation over $e$.

| $g$ | $\alpha$ | brute $e$ / rebate | closed form $e$ / $r$ | flat predicted | best linear vs best $W$ |
|---|---|---|---|---|---|
| 1 | 1.5 | 0.488 / 0.753 | 0.4875 / 0.750 | no | linear $p=0$, $W=-1.395<-1.325$ |
| 1 | 2 | 0.374 / 0.298 | 0.375 / 0.300 | no | $-0.395<-0.378$ |
| 1 | 3 | 0.300 / 0.000 | 0.300 / 0.000 | **yes** | equal (flat) |
| 0 | 3 | 0.170 / 0.529 | 0.167 / 0.518 | no | $1.431<1.514$ |

At $\alpha=3$ the same community chooses a **flat fund under the gate** and a **clean-study rebate without it**. Across regimes, gate plus flat fund wins: $W=1.605$ against $1.514$. In every brute solution $f=L$ on $Z_1>0$, as C4(a) states. The small brute/closed-form gaps come from the $e$ grid.

**C5.** Numerical maximisation matches the formula for $p^*$ to 4 decimals in 6 cases. Under the gate with $r=2$ and $\sigma^2=0.3$, $p^*=-0.098$, which is the insurance case. Without the gate in the same case, $p^*=0.546$.

**C6.** Numerical $e^{**}$ equals the formula: $0.5625$ ($g=1$, $\alpha=2$) and $0.5188$ ($g=0$, $\alpha=1.5$).

All checks passed.

---

## 4. Standard versus possibly new

**Standard (a referee will recognise these immediately):**
- C1(a). Under limited liability the best contract is bang-bang on the likelihood ratio, and the power is $L\cdot TV$ (Innes 1990; Laffont–Martimort 2002, ch. 4).
- C1(b), the bound $\mathbb E f\ge(1-e)D$, and the "punish only impossible-if-diligent outcomes" construction. This is Mirrlees's shifting-support argument.
- C4(a). The rebate at the perfect "works" signal is the mirror image of the same argument.
- C5. This is Holmström–Milgrom (1987) with background risk.
- That inefficient punishments (the gate's delay) are used only when transfers are constrained, which underlies C3, is folk wisdom in the hostage and deferred-payment literature (Babich–Tang 2012).

**Possibly specific to this setting (not yet a novelty claim; needs a lit check, notably against `lit/reports/13_ppp_stage_enforcement_lit.md` and Xu–Zhao–Petruzzi 2021):**
1. The cap on outcome payments is tied to the fund itself. A flat post-opening fund uses up the ex-post capacity that contingent pay would need (C1(a), $\bar p=(L-f_0)/\bar X$). This gives a mechanical reason why a flat fund and strong mitigation incentives conflict, which Proposition 6 (crowding through PC) does not capture.
2. Which rent shortage matters. Gating substitutes for ex-post enforceability ($L$), not for ex-ante rent ($\rho$) (C2 versus C3). This says inter-jurisdiction competition alone does not justify a certificate-of-occupancy gate.
3. The direction of substitution depends on $h$ versus $b$. With $h<b$ (the community loses more from delayed opening than from a day of non-compliant noise), the contingent fund and the gate can be **complements**, and the gate is optimal only at intermediate capacity (C2(3), numerical). The hostage literature does not have the principal's constituents valuing the hostage ($b>0$), which is where this comes from.
4. The flatness condition $(\alpha-1)G_g\ge p_g^{FB}$ and the result that the gate makes flatness more likely (C4(c)) tie the fund's shape to opening timing. The ingredients are standard; the link may be useful for the paper's story ("gate plus flat fund" as a coherent package, which is roughly what Cedar Rapids has, though Cedar's fund is not about noise).

---

## 5. Strongest reasons this may be wrong

1. **$L$ may not be small for data centers.** After opening, the developer has sunk large capital costs, so its quasi-rent, and hence the plausible $L$, is large. If $L$ is large, C2 says the gate is unnecessary and C3 says rent shortages do not call for it either. That contradicts the observed reliance on gates (`loudoun_crossmill-051`). Either the binding constraint is legal rather than financial, or the model is missing something. A legal constraint would be, for example, that outcome-contingent payments to a city can be struck down as penalties or as exactions without nexus. That constraint is not a cap of the form $f\le L$ and is not modelled here.
2. **Perfect-signal outcomes drive C1(b), C3, and C4(a).** They exist only because $Z_1$ is measured exactly, $\Pr(X=0)=0$, and $X$ is bounded. With measurement error in the study, both perfect signals disappear. The cost of incentives rises above $(1-e)D$, and C3 can fail: the gate may again beat the fund even when only $\rho$ is short. *Conjecture:* C3 survives if measurement noise is small relative to $a$. Not proved.
3. **The fund in the data is not a mitigation instrument.** Cedar's fund is general betterment money, offset against the city's own rebates (`cedar_google-081`), and prepayable (`cedar_qts_full-183`). Its flatness may simply reflect its fiscal role and legal form. The sample has two agreements, both in one city, so it cannot distinguish C4 (cash value), C5 (risk), verification cost, or "nobody thought of it". The model shows that flatness *can* be optimal; it does not show why Cedar's fund is flat.
4. Smaller points. C2(2)'s monotonicity is proved for the best shape, under which both regimes face a common cap $LP_0$. For linear funds the cap is also common ($L/\bar X$), so the proof carries over, but it has been checked only numerically for Example 1 ($\hat L=2.363$). C4 assumes PC slack at $\rho\ge L+\max K$. If PC binds instead, Remark C6 applies, and the flatness condition changes to $p_g^{FB}/\alpha$ against zero, which means never flat when $p_g^{FB}>0$.
