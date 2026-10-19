# Extension A: decaying leverage across stages, and a hostage the community also values

Draft, 2026-10-15. Builds on `model/requirement_game_v0.tex`, Section 4 (Extension 1, Proposition "When to gate"), Version C. Verification scripts: `scratchpad/A/check_A.py`, `check_A2.py`, `check_A3.py` (session scratchpad; outputs reproduced in Section 3).

## 0. Bottom line

1. **Weak post-opening enforcement lowers the gate threshold, and the threshold splits into two parts.** With enforcement probability $\lambda<1$ after opening and a persistence horizon $H$, the gate is optimal iff $h\ge h^*$. The ordering is $h^*<h_s<v$. The gap $v-h_s$ is a *correction-security* wedge: the gate guarantees that correction happens. It survives a large secured bond. The gap $h_s-h^*$ is an *incentive* wedge: the gate makes the developer pay $\pi\beta$ per dB. A large enough secured bond removes it. Both wedges are derived. Both are close to standard.
2. **The "hostage the community also values" twist does not by itself produce a non-monotonicity.** With a binary gate, $b$ raises only the cost of gating and never its incentive power, because the developer values the hostage at $\pi$, not $v$. The set of $b$ for which the gate is optimal is a lower interval in every case (Proposition A3). This is a negative answer to the conjecture in the task, and it is proved.
3. **Two places where $b$ does matter qualitatively, both derived.**
   (a) *Composition.* Part of $b$ is often a transfer that starts at the certificate of occupancy (CO), such as a community fund (`cedar_google-086/087`). Such a transfer raises $b$ and lowers $\pi$ one for one. It leaves social delay cost $v$ unchanged but blunts the gate as an incentive (Corollary A3′).
   (b) *Partial gate.* Let the jurisdiction allow a fraction of operation before correction, like a temporary or phased CO. The community's exposure to the hostage is $\theta(1-e(\theta))$, which is hump-shaped in gate strength $\theta$: a stronger gate is triggered less often. As a result, the optimal gate strength rises with $b$ over an interval, and then collapses to "no gate" (Proposition A4, with a constructed example). This is the only non-monotonicity in $b$ that I found. It is Becker-style costly-sanction logic, so it is not novel as a mechanism.
4. **Allocation across stages (Proposition A5).** With no bond, the plan-approval requirement and the CO gate come as a bundle: as $\lambda\to0$, a requirement without a gate has negative value $-(c+vd)$. A bond posted at plan approval that is secured (does not decay with $\lambda$) unbundles them. The gate is then kept only for correction security, and the region where the gate is used still grows as $\lambda$ falls. This is consistent with `loudoun_crossmill-051`, which bonds at site-plan approval and requires installation before the first CO.

---

## 1. Setup change

**The one change.** Under $g=0$ (open first, correct during operation), post-opening correction is enforced with probability $\lambda\in[0,1]$, independently of everything else.

- *Enforced* (probability $\lambda$): as in v0. The developer pays $\gamma$ per dB and the payment $p$ per dB. Correction takes $\beta Z_1$ days of operation, and the community bears harm $h$ per day.
- *Not enforced* (probability $1-\lambda$): the exceedance persists for $H$ days with harm $h$ per day (the v0 reading of $h$: harm per day of non-compliant operation). The developer pays nothing. It does not correct, so it saves $\gamma$, and it pays no $p$.

Under $g=1$, nothing changes: correction and payment are completed before the certificate, so leverage is full.

**Clause motivation.**
- The post-certificate study sequence `wallingford-170` (measurement within 40 days after the CO), `-171` (notarised certification), `-172` (corrective recommendations within 14 days), and `-173` ("The Owner shall perform the corrective work within said time frame") states no remedy in any of its steps. That motivates $\lambda<1$.
- `loudoun_crossmill-048` requires a noise study within 6 months after each CO, with no remedy stated. `frye-015` requires annual studies after operation begins, self-reported, with no remedy stated. Both motivate $H$: a non-compliant state can last until the next study or longer.
- The pre-opening levers are `deforest-080` ("approvals will be conditioned upon implementation" of sound mitigation), `loudoun_crossmill-051` (bonded before site-plan approval, installed before the first CO), and `cedar_google-152` / `cedar_qts_full-216` ("The City may withhold the occupancy permit"). These motivate $g=1$ with full leverage.

**Payment enforcement: two variants.**
- *Unsecured* (the default, as in the task statement): $p$ is collected only if enforced. Under $g=0$ the expected marginal cost of a dB is $\lambda(\gamma+p)$.
- *Secured bond*: $p$ is drawn from a bond posted at plan approval, as in `loudoun_crossmill-051`, so it does not decay. Under $g=0$ the expected marginal cost of a dB is $\lambda\gamma+p$. Calling a bond is assumed to be self-executing. That is an assumption, not a data fact.

**Assumption P (used for the orderings and examples, not for Propositions A1 and A3).** $X\in\{0,1\}$ and $a\ge 1$, with $\mu:=\Pr(X=1)$. A working package then fully cures, and
$$M=A=\Pr(X>0)=\Pr(0<X\le a)=\mu,\qquad Z_1\in\{0,1\},\qquad \mathbb E[Z_1\mid e]=\Pr(Z_1>0\mid e)=\mu(1-e).$$
Without Assumption P, the persistent harm scales with $\Pr(Z_1>0\mid e)=P_0-eQ$, where $P_0=\Pr(X>0)$ and $Q=\Pr(0<X\le a)$. The correction terms scale with $M-eA$. Everything stays linear in $e$, but the two measures do not collapse into one. The v0 example ($X=a=k=1$) satisfies Assumption P with $\mu=1$.

**Notation.** Write $m_g$ for the developer's marginal cost of a dB of shortfall under regime $g$, and $s_g$ for the social cost of a dB of shortfall:
$$m_1=\gamma+\pi\beta+p,\qquad s_1=\gamma+v\beta,$$
$$m_0=\lambda(\gamma+p)\ \text{(unsecured)}\ \text{ or }\ \lambda\gamma+p\ \text{(bond)},\qquad s_0=\lambda(\gamma+h\beta)+(1-\lambda)hH .$$
Under Assumption P, social cost under regime $g$ with the package required is $c+vd+\Phi(m_g,s_g)$, where
$$\Phi(m,s):=\tfrac{k}{2}e^2+s\mu(1-e),\qquad e=\min\{1,m\mu/k\}.$$
Without the package ($m=0$), social cost is $s_g\mu$.

---

## 2. Results

### Proposition A1 (effort; derived)

$$e_1=\min\Big\{1,\tfrac{(\gamma+\pi\beta+p)A}{k}\Big\},\qquad e_0=\min\Big\{1,\tfrac{\lambda(\gamma+p)A}{k}\Big\}\ \text{(unsecured)},\qquad e_0=\min\Big\{1,\tfrac{(\lambda\gamma+p)A}{k}\Big\}\ \text{(bond)}.$$

*Proof.* The developer minimises $ke^2/2+m_g(M-eA)$, which is strictly convex in $e$. The first-order condition is $ke=m_gA$; truncate at 1. The persistent harm $hH$ does not enter because the developer does not bear it. $\square$ (Script §1 confirms the three FOCs.)

Effort under $g=0$ falls linearly in $\lambda$. Without a bond, $e_0\to0$ as $\lambda\to0$: the payment cannot replace lost leverage, because it is collected only when enforcement happens.

### Proposition A2 (gate threshold; derived)

Fix $p$, for example $\bar p=0$.

**(i) Threshold.** $C_0$ is affine and increasing in $h$, and $C_1$ does not depend on $h$. Hence the gate is optimal iff $h\ge h^*$, with
$$h^*=\frac{C_1-c-vd-\tfrac{k}{2}e_0^2-\lambda\gamma(M-e_0A)}{\lambda\beta(M-e_0A)+(1-\lambda)H(P_0-e_0Q)} .$$
Under Assumption P this becomes
$$h^*=\frac{s_0^\star-\lambda\gamma}{\lambda\beta+(1-\lambda)H},\qquad s_0^\star=\frac{\Phi(m_1,s_1)-\tfrac{k}{2}e_0^2}{\mu(1-e_0)} .$$

**(ii) Two wedges.** Assume Assumption P, $\lambda<1$, $v(H-\beta)>\gamma$, $p\le b\beta$ under the gate, $m_0<m_1$, and $e_0<1$. Then
$$h^*<h_s<v,\qquad h_s:=\frac{(1-\lambda)\gamma+v\beta}{\lambda\beta+(1-\lambda)H}\quad(\text{the }h\text{ that solves }s_0=s_1).$$

**(iii) Horizon.** $h^*$ and $h_s$ are decreasing in $H$ whenever they are positive.

**(iv) Enforcement probability.** $h_s$ is increasing in $\lambda$ iff $v(H-\beta)>\gamma$. If $h^*(H-\beta)\ge\gamma$ and $p\le h^*\beta$ (unsecured), then $h^*$ is non-decreasing in $\lambda$. Weaker post-opening enforcement therefore enlarges the gate region.

**(v) Large secured bond.** With a large secured bond and interior first-best effort in both regimes, $h^*=h_s$.

*Proof.*

(i) $C_0=c+vd+\tfrac{k}{2}e_0^2+\lambda(\gamma+h\beta)(M-e_0A)+(1-\lambda)hH(P_0-e_0Q)$, and $e_0$ does not depend on $h$. Solve $C_0=C_1$. The script (§2) confirms $\Phi_0(h^*)-\Phi_1\equiv0$.

(ii) We have $s_0(h_s)=s_1$ (script §2). The function $\Phi(m,s)$ is non-increasing in $m$ for $m\le s$, because $\partial\Phi/\partial m=(ke-s\mu)\mu/k\le0$ when $e=m\mu/k\le s\mu/k$. It is strictly decreasing while $m\mu/k<1$. Since $m_0<m_1\le s_1$, at $h=h_s$ we get $\Phi(m_0,s_1)>\Phi(m_1,s_1)$: the gate is strictly better there. Since $\Phi_0$ increases in $h$, it follows that $h^*<h_s$. For the second inequality, the script (§2) gives
$$h_s-v=-\frac{(1-\lambda)\,[v(H-\beta)-\gamma]}{(1-\lambda)H+\lambda\beta}<0 .$$

(iii) $s_0^\star$ does not depend on $H$; only the denominator does.

(iv) The script (§2) gives $\partial h_s/\partial\lambda=\beta[v(H-\beta)-\gamma]/D^2$. For $h^*$: with $e_0$ interior,
$$\frac{d\Phi_0}{d\lambda}=\frac{(\gamma+p)\mu}{k}(ke_0-s_0\mu)+\mu(1-e_0)(\gamma+h\beta-hH).$$
The second term is $\le0$ when $h(H-\beta)\ge\gamma$. The first term is $\le0$ because $ke_0=\lambda(\gamma+p)\mu\le\lambda(\gamma+h\beta)\mu\le s_0\mu$. So at $h=h^*(\lambda)$ a higher $\lambda$ weakly lowers $\Phi_0$, and the gate becomes weakly suboptimal there. Hence $h^*(\lambda')\ge h^*(\lambda)$. At the corner $e_0=1$ the first term vanishes.

(v) With interior first-best effort, $\min_e\Phi=s\mu-s^2\mu^2/(2k)$, which is increasing in $s$ for $s\mu<k$. The gate is then optimal iff $s_1\le s_0$, that is, iff $h\ge h_s$. If both regimes reach $e=1$, they tie. $\square$

Random-parameter tests (script §3, 19,100 draws): no violation of $h^*<h_s$, $h_s<v$, $d\Phi_0/d\lambda\le0$ under the stated condition, or monotonicity in $H$.

**How $\bar p$ shifts the gate (numerical observation, not proved).** With an unsecured payment, $h^*$ is *non-monotone* in $\bar p$. A small $\bar p$ is used first under the gate, where it is fully collected, so $h^*$ falls. A larger $\bar p$ also raises $g=0$ effort, so $h^*$ rises towards $h_s$. In script §7 ($k=4$, $b=2$, $H=3$, $\lambda=.5$), $h^*$ goes $0.980\to0.958\ (\bar p=.5)\to1.162\ (\bar p\ge6)$. With a secured bond, $h^*$ rises monotonically to $h_s=1.162$ in that run. I have not proved monotonicity in general.

### Proposition A3 ($b$ with a binary gate: no non-monotonicity; derived, general $X$)

For any cap $\bar p$ and any payment variant, $C_1^\star(b)-C_0^\star$ is non-decreasing in $b$. It is strictly increasing if $M-e_1A>0$. Hence:
- the set of $b$ at which gating is optimal is a lower interval $\{b\le b^*\}$;
- $h^*$ is non-decreasing in $b$.

With $\bar p=0$ and Assumption P,
$$\frac{\partial h^*}{\partial b}=\frac{\beta(1-e_1)}{(1-e_0)\,[\lambda\beta+(1-\lambda)H]}>0 .$$

*Proof.* The construction-delay term $vd$ is common to both regimes and cancels. Under $g=0$, neither the developer's problem nor social cost involves $b$, because opening is not delayed. Under $g=1$, for each $p$, effort $e_1(p)$ does not depend on $b$: the developer's hostage value is $\pi\beta$, not $v\beta$. So $\partial C_1(p)/\partial b=\beta(M-e_1(p)A)\ge0$. A pointwise minimum over $p\le\bar p$ of non-decreasing functions is non-decreasing. The derivative formula is confirmed in script §2. $\square$

**Interpretation.** The conjectured channel ("$b$ raises the effort wedge $b\beta$, which favours gating") is absent. $b\beta$ raises *first-best* effort, but not the effort the gate *induces*. With a binary gate, the community's stake in opening is purely a cost of using the hostage.

Relative to a costless hostage (Babich & Tang 2012, where deferred payment is a transfer), the gate here is costly in two ways:
- the developer's delay loss $\pi\beta$ is deadweight, so the gate burns money even when $b=0$;
- $b$ adds collateral damage to the principal's own constituents.

Both features push the gate threshold up but leave its comparative statics standard.

### Corollary A3′ (CO-triggered transfers blunt the gate; derived)

Let $\tau$ be a net daily transfer from the developer to the community that starts at the CO (fund minus rebates). Then $\pi=\pi_r-\tau$ and $b=b_r+\tau$, and $v=\pi_r+b_r$ does not depend on $\tau$. Under Assumption P with interior $e_1$,
$$\frac{\partial\Phi(m_1,s_1)}{\partial\tau}=\frac{\beta\mu^2}{k}(s_1-m_1)=\frac{\beta^2\mu^2 b}{k}>0\qquad(p=0).$$
So $h^*$ rises in $\tau$ (script §4 for the derivative; §6 for numbers).

*Clauses.*
- `cedar_google-086/087`: the community betterment payments commence after the occupancy permit, so $\tau>0$ and the gate is blunted.
- `cedar_google-070` (a rebate to the company from the CO) and `-052` (an exemption beginning after completion): $\tau<0$, so the gate is sharpened.

*Inference, not derived.* A fund schedule fixed by calendar date rather than by the CO would restore the developer's delay cost at no welfare cost, assuming participation is slack. If the fund term is fixed in length and only shifted by delay, $\tau$ reduces to the time value of the shifted payments.

### Proposition A4 (partial gate; derived for $\lambda=1$, Assumption P, $p=0$)

**Setting.** Before correction, the facility may operate at load $1-\theta$, where $\theta\in[0,1]$ is gate strength. Harm is $(1-\theta)h$ per day, and the delay loss is $\theta v$ per day, of which $\theta\pi$ falls on the developer. Correction is enforced because the final certificate is still withheld; this is why $\lambda=1$ in this proposition. Then
$$e(\theta)=\tfrac{(\gamma+\theta\pi\beta)\mu}{k},\qquad C(\theta)=c+vd+\tfrac{k}{2}e(\theta)^2+\big[\gamma+\beta(\theta v+(1-\theta)h)\big]\mu\,(1-e(\theta)).$$

1. $C''(\theta)=\dfrac{\beta^2\mu^2\pi}{k}\,(2h-2b-\pi)$. If $h>b+\pi/2$, $C$ is strictly convex and an interior $\theta^*$ solves the first-order condition (closed form in script §5). If $h<b+\pi/2$, $C$ is concave and the optimum is bang-bang, $\theta^*\in\{0,1\}$.
2. Community exposure to the hostage is $\partial C/\partial b=\beta\mu\,\theta(1-e(\theta))$. This is hump-shaped in $\theta$ with peak at $\hat\theta=(k-\gamma\mu)/(2\beta\mu\pi)$. Moreover, $\partial^2C/\partial\theta\partial b=\beta\mu(k-\gamma\mu-2\beta\mu\pi\theta)/k$.
3. At an interior optimum,
$$\frac{d\theta^*}{db}=\frac{2\beta h\mu+\gamma\mu-k}{\beta\mu(2b-2h+\pi)^2}.$$
So $\theta^*$ rises with $b$ iff $\theta^*>\hat\theta$, equivalently iff $2\beta h\mu>k-\gamma\mu$.
4. $C(1)-C(0)$ is affine in $b$ with slope $\beta\mu(1-e(1))>0$. For $b$ large enough, $\theta^*=0$.

*Proof.* Items 1–3 are direct differentiation (script §5). The sign in item 3 is the implicit function theorem, $d\theta^*/db=-C_{\theta b}/C_{\theta\theta}$ with $C_{\theta\theta}>0$. Item 4 is direct. $\square$

**The non-monotonicity.** Take $k=1.2$, $\gamma=.1$, $\pi=1$, $\beta=.7$, $\mu=1$, $h=0.8$ (script §8):

| $b$ | $\theta^*$ |
|---|---|
| 0 | 0.810 |
| 0.10 | 0.821 |
| 0.20 | 0.857 |
| 0.25 | 0.929 |
| 0.267 to 0.325 | 1 |
| above 0.325 | 0 |

The grid optimum matches the closed form to $10^{-4}$.

A larger community stake in opening first makes the jurisdiction *gate harder*, because a stronger gate is triggered less often. Then, once the full gate costs more than open-and-correct, it abandons the gate entirely. Intermediate gates disappear as $b$ grows, since $C$ becomes concave for $b>h-\pi/2$.

*Clause analogue, structure only (none is about noise):* `lancaster-036` (obligations between temporary and permanent CO), `dekalb_vector-047` (phased CO per building), `frye-005` (temporary CO withheld until cooling systems are removed).

*Conjecture, not derived.* With $\lambda<1$ the $\theta=0$ end point becomes $C_0(\lambda)$. Any $\theta>0$ that keeps the final certificate withheld would then restore $\lambda=1$, which produces an artificial "token gate" optimum. A credible model of the partial gate needs the temporary permit's own non-renewal to be enforced with a probability that depends on $\theta$. I have not done this.

### Proposition A5 (three-stage allocation; derived parts and numerical map)

**Stages and what each carries.**
- *Plan approval:* the design requirement $m$, verified, and optionally a bond.
- *CO gate:* $g$.
- *Operation:* enforcement probability $\lambda$.

Let $V_g$ be the social value of requiring the package under regime $g$. Under Assumption P,
$$V_g:=s_g\mu e_g-\tfrac{k}{2}e_g^2-(c+vd).$$

1. **Paper requirement without a gate (no bond).** $V_1$ does not depend on $\lambda$. Unsecured, $V_0=s_0\lambda\gamma\mu^2/k-(\lambda\gamma\mu)^2/(2k)-(c+vd)$, which tends to $-(c+vd)<0$ as $\lambda\to0$. So for $\lambda$ small, requiring the package is optimal only together with the gate: $m$ and $g$ are complements. *Proof:* substitute $e_0=\lambda\gamma\mu/k$.
2. **A secured bond unbundles $m$ and $g$.** With a large secured bond, effort is first best in each regime, and the choice of $g$ depends only on correction security ($h\gtrless h_s$, Proposition A2(v)). The requirement can then stand without the gate.
3. **As $\lambda$ falls, the gate region expands, with or without a bond.** This follows from Propositions A2(iv) and A2(ii).

**Map** (script §9b; $k=4$, $b=2$, $c=.05$, $d=.02$, $H=3$). Each cell is the optimal (requirement, gate) pair: `MG` = package and gate, `M-` = package without gate, `--` = neither.

| | $h=.2$ | .3 | .4 | .5 | .6 | .8 | 1.0 | 1.5 | 2.0 | 3.0 |
|---|---|---|---|---|---|---|---|---|---|---|
| no bond, $\lambda=1$ | -- | -- | -- | -- | -- | -- | -- | -- | -- | MG |
| no bond, $\lambda=.6$ | -- | -- | -- | -- | -- | -- | -- | MG | MG | MG |
| no bond, $\lambda=0$ | -- | -- | -- | -- | -- | MG | MG | MG | MG | MG |
| bond, $\lambda=1$ | -- | -- | -- | -- | -- | -- | -- | M- | M- | MG* |
| bond, $\lambda=.6$ | -- | -- | -- | -- | M- | M- | M- | MG | MG | MG |
| bond, $\lambda=0$ | -- | -- | M- | M- | M- | MG | MG | MG | MG | MG |

\*Tie: $h=v$, so $s_0=s_1$.

**Reading the map.**
- Without a bond, `M-` never appears in this map: requirement and gate are bundled. Point 1 explains this at low $\lambda$; elsewhere in the map it is a numerical observation, not a general theorem, because $V_0>0$ is possible when $s_0$ is large.
- A bond posted at plan approval moves the incentive job to stage 1. The gate is then kept for high-harm cases, to secure correction.
- As $\lambda$ falls, every boundary moves left.

**Stage allocation rule (summary, derived pieces as cited).**
- *Verifiable inputs* go to plan approval.
- *Money-backed outcome incentives* should be collected at plan approval as a secured bond, because a post-opening payment decays with $\lambda$ (Proposition A1).
- *Physical correction* goes to the CO gate iff $h\ge h_s(\lambda,H)$ with a bond, or iff $h\ge h^*$ without one.
- *Operation* carries only what is left.

---

## 3. Numerical check (script output, abridged)

```
=== 1. Effort FOCs ===
g=1 interior e = [mu*(beta*pi + gamma + p)/k]
g=0 unsecured interior e = [lambda*mu*(gamma + p)/k]
g=0 bond interior e = [mu*(gamma*lambda + p)/k]
=== 2. h* closed form (pbar=0) ===
Phi0(h*)-Phi1 simplifies to: 0
s0(h_s)-s1 = 0
h_s - v numerator factor: -(lambda - 1)*(H*b + H*pi - b*beta - beta*pi - gamma)/(H*lambda - H - beta*lambda)
dh_s/dlam = beta*(H*b + H*pi - b*beta - beta*pi - gamma)/(H*lambda - H - beta*lambda)**2
dh*/db check vs beta*(1-e1)/((1-e0)(lam*beta+(1-lam)H)): 0
=== 3. random tests ===
cases 19100 violations {'h*<h_s': 0, 'h_s<v': 0, 'dPhi0/dlam<=0': 0, 'Phi1 incr in b': 0, 'h* decr in H': 0}
=== 4. CO-triggered transfer ===
dPhi1/dtau = beta**2*mu**2*(b_r + tau)/k
=== 5. Partial gate ===
C''(theta) = -beta**2*mu**2*pi*(2*b - 2*h + pi)/k
dtheta*/db = (2*beta*h*mu + gamma*mu - k)/(beta*mu*(2*b - 2*h + pi)**2)
d2C/dtheta db = beta*mu*(-2*beta*mu*pi*theta - gamma*mu + k)/k
exposure theta(1-e) maximised at [(-gamma*mu + k)/(2*beta*mu*pi)]
=== 6. v0 example (k=mu=1, gamma=.1, pi=1, beta=.7), b=2 (v=3), H=3 ===
  lam=1.00 e0=0.100 h*=1.0556 h_s=3.0000   <- reproduces v0 Proposition (h*~1.06)
  lam=0.75 e0=0.075 h*=0.5832 h_s=1.6667
  lam=0.50 e0=0.050 h*=0.4047 h_s=1.1622
  lam=0.25 e0=0.025 h*=0.3110 h_s=0.8969
  lam=0.00 e0=0.000 h*=0.2533 h_s=0.7333
  (H=10: lam=.5 -> h*=0.1399, h_s=0.4019)
--- h* vs b (lam=.5,H=3): b=0:0.2454  1:0.3250  2:0.4047  4:0.5640  (linear, increasing)
--- tau at fixed v=3: tau=0: e1=1.000 h*=0.2568; .5: e1=.800 h*=0.4047; .75: e1=.625 h*=0.5528
=== 7. pbar, k=4, b=2, H=3, lam=.5 ===
  pbar=0: 0.9800/0.9800  0.5: 0.9576/1.0123  1.4: 0.9873/1.1025  3: 1.1156/1.1622  6: 1.1622/1.1622  (unsecured/bond); h_s=1.1622
=== 8. Partial gate k=1.2, h=0.8 ===
  b=0.00 theta*=0.8095 (analytic 0.8095)   b=0.20 theta*=0.8572 (0.8571)   b=0.25 theta*=0.9286 (0.9286)
  b=0.27..0.32 theta*=1     b>=0.33 theta*=0
  analytic: interior theta* reaches 1 at b=0.2667; C(1)=C(0) at b=0.3250
```

**Constructed example in words.** This is the v0 example with $v=3$ and $H=3$. With full post-opening enforcement, the gate pays iff $h\ge1.06$. At $\lambda=.5$ that falls to $0.40$, of which $h_s=1.16$ is the correction-security part and $0.76$ the incentive wedge. At $\lambda=0$ it falls to $0.25$. Shifting \$0.5/day of the community's delay loss into a CO-triggered fund, holding $v=3$ fixed, raises $h^*$ at $\lambda=.5$ from $0.26$ to $0.40$.

---

## 4. What is standard and what may be new

**Standard; a referee would recognise these.**
- Weaker ex post enforcement makes ex ante gating more attractive (Proposition A2(iv)). This is the Henry, Loseto & Ottaviani (2022) intuition, and Xu, Zhao & Petruzzi (2021) treat enforceability as a parameter.
- A bond or deferred payment substitutes for an inspection or hostage (Proposition A2(v) and A5.2). This is Babich & Tang (2012) and Rui & Lai (2015).
- The two-wedge decomposition is an accounting identity once $h_s$ is defined.
- The partial-gate non-monotonicity (Proposition A4) is Becker / Polinsky–Shavell costly-sanction logic: a harsher sanction is imposed less often, so a higher cost of imposing it can favour severity. Polinsky–Shavell is not in the literature report and should be checked before citing.
- Complementarity of the requirement and the gate (A5.1) is "requirement without consequence is a paper requirement", already in v0 Proposition 2.

**Possibly new, but small.**
1. The hostage's value to the agent is reduced by transfers that the hostage itself delays (Corollary A3′). This gives a clause-level prediction: CO-triggered community funds weaken the CO gate, and CO-triggered rebates strengthen it. I did not find this in the report's literature; there the hostage is the principal's own payment. It is still a one-line corollary.
2. The negative result itself (Proposition A3): with a binary gate, the principal's stake in the hostage cannot create non-monotonicity, because the agent values the hostage at $\pi$, not $v$. It is useful for the advisor because it closes off the conjecture cleanly.
3. The allocation map (A5) is a concrete OR/OM-style design output: which stage carries which instrument as $\lambda$ falls. Its components are standard.

**Overall:** nothing here is a headline theorem. The most defensible contribution is the clause-mapped allocation rule plus Corollary A3′.

## 5. Strongest reason this may be wrong

1. **$\lambda$ is exogenous here, but it should depend on $b$.** Post-opening enforcement in practice means suspending operation or litigating. A suspension costs the community $b$ per day, so credibility falls with $b$: $\lambda=\lambda(b)$, decreasing. That would add a channel through which higher $b$ *favours* the gate, and could overturn Proposition A3's monotonicity. I reasoned through, but did not script, a version where enforcement is suspension and the jurisdiction decides ex post. With welfare-maximising ex post choices, credibility requires $hH\ge\gamma+v\beta$. In that region $g=0$ is a gate applied with probability $\lambda$ and lower effort, so the full gate already dominates, and no non-monotonicity appears. A random enforcement cost or political weight might change this. *Not derived; conjecture.*
2. **Assumption P drives the orderings.** With $X$ continuous, persistent harm scales with $\Pr(Z_1>0)$ while correction scales with $\mathbb E[Z_1]$. The wedge ordering $h^*<h_s$ then needs a per-unit comparison that can fail if $Q/A$ and $P_0/M$ differ a lot.
3. **The secured bond is assumed self-executing.** If calling the bond is itself subject to $\lambda$, the bond results collapse to the unsecured case. `loudoun_crossmill-051` bonds *installation*, not post-opening *performance*. Bonds for operational noise performance are not observed in the sample.
4. **What the data cannot rule out.**
   - The "none stated" remedies in `wallingford-170..173`, `loudoun_crossmill-048`, and `frye-015` may be backed by zoning enforcement outside the agreement (v0 already flags `frederick-017`). That would make $\lambda$ close to 1, in which case only the v0 result is needed.
   - The sample is small and mostly drafts. It motivates the components and does not measure $\lambda$.
