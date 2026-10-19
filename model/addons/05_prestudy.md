# Add-on 05: Whether to require a pre-construction study

*Derivation note, 2026-10-18. Base: `advisor_model_v0.tex` Section 3.2 (several packages, full compliance) for §2.1–2.2; Section 4 (hidden effort) for §2.3. Verification scripts: session scratchpad `prestudy.py`, `kink.py`, `neg.py` (outputs copied below).*

**One change.** Before choosing the package, the jurisdiction may require a pre-construction study that costs $c_s$, adds $d_s$ days to time-to-opening, and returns a noisy signal $S$ of the exceedance $X$; the package may then depend on $S$.

## 0 Bottom line

Under full compliance (Section 3 base) the add-on is a textbook value-of-sample-information problem and a referee would say exactly that: the study is worth requiring iff its EVSI exceeds $c_s+vd_s$, and EVSI is a tent in the correction cost $\gamma$ and the correction speed $\beta$ (zero when correction is so cheap or so slow that one package is optimal whatever the study says, largest at prior indifference). Taken alone, this part fails the kill criterion. The one feature that is not in the textbook form is that the delay value $v$ enters the package cost, the correction cost and the study's cost together; with two signals and a binary package, the set of $v$ for which the study pays is an interval, and it is unbounded above only if the package is "time-ambiguous" (it delays opening after a low reading and speeds it after a high one) by more than the study's own duration. On the Section 4 base the answer to the advisor's question is yes, and with a sign: a study that reveals low need lowers the developer's effort, and for a fixed package this *raises* social cost when, without the study, the developer would already have exerted full effort (derived; the cause is the cap $e\le1$). The harm grows with the community's share of delay losses, $(v-\pi)\beta$. It disappears if the jurisdiction drops the package after a low reading, and it cannot be avoided by not mandating the study if the developer can model noise on its own, which the clauses suggest it does. All Section 4 results are close to the known result that information delivered to an agent before effort can hurt the principal; I would offer them at most as a remark, not as a contribution.

## 1 Setup change and clause motivation

### 1.1 What the files say

`stylized_v0.tex` (Timeline): "A pre-construction study is left out: if it is free and always done, it only replaces $\bar F$ by its conditional version and changes nothing below. It returns when whether to study becomes a choice." `advisor_model_v0.tex` Section 3.1 treats only the post-construction study, whose cost is constant and omitted and whose duration sits in $T_0$.

Clauses (`dataset/clauses_v1.1.csv`; status from `projects_registry_v1.csv`):

| Row | Document status | What it says (brief quote) | Component it motivates |
|---|---|---|---|
| `loudoun_crossmill-047` | Rezoning proffers, approved 5-4 (in force) | a noise study "shall be submitted ... prior to the approval of the first site plan", prepared "by a professional acoustical consultant or professional engineer" | study before the package is fixed |
| `loudoun_crossmill-049`, `-050`, `-051` | same | "If the Pre-Construction Noise Study exceeds 55 dB(A) ... noise mitigation measures shall be required"; measures "identified by the Pre-Construction Noise Study, shown on the first site plan ..., bonded prior to approval" | package chosen as a function of the signal, $j(s)$ |
| `loudoun_crossmill-048`, `-052` | same | post-construction study within 6 months of each certificate of occupancy; mitigation if it exceeds 55 dB(A) | the existing post-study + correction |
| `deforest-079`, `-080` | Pre-annexation agreement, draft, withdrawn 2026-01-20 | "The Developer shall retain" a certified noise control engineer to "determine the pre-existing background sound level, conduct modeling of sound levels" at residences within 1/4 mile and "recommend sound mitigation measures", "approved by the Village's consultant"; approvals "conditioned upon implementation" | predictive study; developer commissions, jurisdiction's consultant approves |
| `deforest-001` | same | developer "shall reimburse the Village its costs and expenses in connection with ... the Village's review" | who pays for review |
| `wallingford-161`, `-163`, `-165`, `-167` | Host fee agreement, unsigned copy | "Noise Baseline": 168 hours of continuous monitoring; "The Owner's Consultant shall then model sound levels ... propose controls and demonstrate compliance through modeling"; model in Cadna/A format for "their consultant's review" | study has real duration; developer's consultant, town's reviewer |
| `lancaster-001`, `-006`, `-017`, `-018` | CBA, public PDF is a draft | limit = ambient "measured at pre-construction"; noise plan to include "a detailed acoustic study"; certified acoustic engineer, City approval | pre-construction measurement sets the *standard*; predictive study in the plan |
| `frye-011`–`-014` | Development agreement, approved | developer "shall have the right ... but not the obligation, to again study ... the baseline ambient sound levels"; the City "shall replace the baseline sound study" | developer-optional study (of the baseline, not of $X$) |

Two caveats from the text. `loudoun_crossmill-047` calls the pre-study a study "of existing conditions"; that it predicts post-construction levels is my reading of `-049`–`-051`, which use it to identify mitigation measures [inference]. In Lancaster and Frye the pre-construction study measures ambient sound, which moves the *standard*; that is a different object from a noisy signal of $X$ and is not modeled here.

### 1.2 What the clauses support and what they do not

- **Supported:** a study before the package, a package conditioned on the study's result (Loudoun), real study duration (Wallingford's one-week baseline plus modeling), and developer-commissioned studies reviewed or approved by the jurisdiction's consultant, with the developer reimbursing review costs (DeForest, Wallingford).
- **Not supported:** a jurisdiction choosing *not* to require a study. Wherever a pre-study appears in the sample it is mandatory. The study/no-study choice is therefore the modeler's question, consistent with `stylized_v0.tex`, not something observed. Many agreements in the sample have no pre-study clause, but the requirement may sit in the zoning code (Frye refers to a code "Baseline Study Section"), so absence says nothing about prevalence.
- **Who commissions/pays:** under no transfers and assumed participation, who pays $c_s$ is a transfer and drops out of welfare. Who *conducts* the study would matter only if the developer could bias it; the clauses guard against this with certified engineers and the jurisdiction's own reviewer, and no clause suggests manipulation, so I do not model it. The one place where commissioning matters is Corollary 5(b): a developer that can study on its own.

### 1.3 Model

Keep Section 3.2: packages $j=0,\dots,J$ with $(a_j,c_j,d_j)$, $a_0=c_0=d_0=0$; mandatory post-study and full correction $w_1=Z_1=(X-a_j)_+$. Write
$$\kappa:=\gamma+v\beta,\qquad K_j:=c_j+vd_j,$$
the social cost of one dB of correction and the social cost of package $j$ (only shorthands added). Social cost of package $j$ in state $x$: $L_j(x)=K_j+\kappa(x-a_j)_+$.

New stage 0: the jurisdiction chooses $\sigma\in\{0,1\}$. If $\sigma=1$, a study with cost $c_s$ and duration $d_s$ (added to opening time) reveals $S$, with known joint law of $(X,S)$; then the package $j(S)$ is chosen. Write $M(s)=\E[X\mid s]$ and $A_j(s)=\E[\min\{X,a_j\}\mid s]$, so $\E[L_j(X)\mid s]=K_j+\kappa(M(s)-A_j(s))$.

Expected value of sample information:
$$\mathrm{VOI}:=\min_j \E[L_j(X)]-\E\Big[\min_j \E[L_j(X)\mid S]\Big]\ \ge 0 .$$

## 2 Results

### 2.1 Full compliance: when to require the study

**Proposition 1** (*derived; standard*). The study is worth requiring iff $\mathrm{VOI}\ge c_s+vd_s$. $\mathrm{VOI}=0$ iff a single package is optimal for almost every signal. $\mathrm{VOI}\le\mathrm{EVPI}:=\min_j\E L_j(X)-\E\min_jL_j(X)$.

*Proof.* Expected cost with the study is $\E[\min_j\E[L_j\mid S]]+c_s+vd_s$, without it $\min_j\E L_j$. Since $\min$ is concave, Jensen gives $\mathrm{VOI}\ge0$, with equality iff one $j$ attains the inner minimum a.s. The upper bound applies the same argument to $S=X$, since sample information is a garbling of $X$. $\square$

**Proposition 2** (*derived; (a) standard, (b) close to standard*). Binary package $(a,c,d)$, binary signal $s\in\{l,h\}$ with $A(l)<A(h)$ and $\Pr(s)=p_s$. Let $\varphi_s:=\kappa A(s)-K=(\gamma A(s)-c)+v(\beta A(s)-d)$, the expected social saving of the package after signal $s$. Then
$$\mathrm{VOI}=\begin{cases}\min\{p_h\varphi_h,\,-p_l\varphi_l\} & \text{if } \varphi_l<0<\varphi_h,\\ 0&\text{otherwise.}\end{cases}$$
(a) *Correction cost and speed.* Holding everything else fixed, $\mathrm{VOI}$ is a tent in $\gamma$ and in $\beta$: zero outside an interval, increasing up to the prior-indifference point $\kappa\bar A=K$ ($\bar A=\E A(S)$), decreasing after it. So the set of $\gamma$ (or $\beta$) for which the study pays is an interval. Below indifference, so that no package is required without the study, slower or costlier correction makes the study *more* valuable (complements). Above it, so that the package is required anyway, slower or costlier correction makes the study *less* valuable (substitutes).

(b) *Delay value.* The set $\{v\ge0:\ \mathrm{VOI}(v)\ge c_s+vd_s\}$ is an interval. It is unbounded above if
$$\min\{p_h(\beta A(h)-d),\ p_l(d-\beta A(l))\}>d_s,$$
and bounded above if this minimum is $<d_s$. In particular, if the package shortens expected opening after both signals ($d<\beta A(l)$) or lengthens it after both ($d>\beta A(h)$), sufficiently high time pressure makes the study not worth requiring for any $d_s>0$.

*Proof.* With two actions and two signals, the study changes the decision only if $\varphi_l<0<\varphi_h$. If the prior decision is "package" ($p_l\varphi_l+p_h\varphi_h\ge0$), the study saves $-p_l\varphi_l$ by dropping it after $l$; otherwise it saves $p_h\varphi_h$ by adding it after $h$. In each case the saving is the smaller of the two, because $p_h\varphi_h+p_l\varphi_l$ changes sign at indifference. (a) $\varphi_s$ is increasing and affine in $\gamma$ and in $\beta$, so $p_h\varphi_h$ increases and $-p_l\varphi_l$ decreases; their minimum is a tent peaking where they are equal, i.e. at $p_h\varphi_h+p_l\varphi_l=0$. The region $\{\varphi_l<0<\varphi_h\}$ is an interval because each condition is a half-line. (b) Each $\varphi_s$ is affine in $v$, so $\{\varphi_l<0<\varphi_h\}$ is an interval $I$. On $I$, $N(v):=\mathrm{VOI}(v)-c_s-vd_s$ is a minimum of affine functions minus an affine function, hence concave; outside $I$, $N=-c_s-vd_s<0$. A concave function's upper level set is an interval. $I$ is unbounded above iff $\beta A(h)>d$ and $\beta A(l)<d$, and then $N(v)/v\to\min\{p_h(\beta A(h)-d),p_l(d-\beta A(l))\}-d_s$. $\square$

*Remark* (*standard newsvendor; continuous package*). If the package is a continuous attenuation $a\ge0$ at cost $c'$ and delay $d'$ per dB, the post-study design solves $\min_a (c'+vd')a+\kappa\E[(X-a)_+\mid s]$, so $a^*(s)$ is the posterior quantile with $\Pr(X>a^*\mid s)=(c'+vd')/\kappa$. `loudoun_crossmill-051` has the design follow "all mitigation measures identified by the Pre-Construction Noise Study", i.e. design to the study's prediction. The model says the target should be a posterior quantile that moves with $(c'+vd')/(\gamma+v\beta)$: designing to the point prediction is optimal only for one particular cost ratio [inference; whether consultants in fact add margins cannot be seen in the clauses].

### 2.2 What is and is not new in 2.1

Proposition 1 is the definition of EVSI. Proposition 2(a) is the standard tent shape of information value in a two-action problem. The only setting-specific element is 2(b): $v$ prices the package's delay, correction's delay and the study's delay at once. With a two-point signal and a binary package, $v$ therefore defines an interval [*derived*]. For many signals or packages, $\mathrm{VOI}(v)$ is a difference of convex functions and the interval property may fail [*conjecture*; I have not built a counterexample]. [inference] The data-center reading is that speed-to-market pressure (large $\pi$, hence large $v$) argues *against* a mandatory pre-study unless the package choice is itself a timing decision.

### 2.3 Hidden effort (Section 4 base): does a better-informed choice change effort?

Retain Section 4: for package $j\ge1$ the developer chooses $e\in[0,1]$ at cost $k_je^2/2$, succeeds with probability $e$, and bears $\rho:=\gamma+\pi\beta\le\kappa$ per dB of correction. **Assumption:** the developer observes $S$ before choosing effort. The clauses support this, since the developer's own consultant prepares the study (`deforest-079`, `wallingford-165`). Then $e_j(s)=\min\{1,\rho A_j(s)/k_j\}$ and the social cost of package $j$ after $s$ is
$$C_j(s)=K_j+\kappa M(s)+f_j(A_j(s)),\qquad f_j(A):=\tfrac{k_j}{2}e_j(A)^2-\kappa\,e_j(A)A.$$
Plugging in: $f_j(A)=-(\kappa\rho-\rho^2/2)A^2/k_j$ for $A\le k_j/\rho$ (concave), and $f_j(A)=k_j/2-\kappa A$ for $A\ge k_j/\rho$ (linear). At $A=k_j/\rho$ the slope jumps up from $-(2\kappa-\rho)$ to $-\kappa$. This is a *convex* kink of size $\kappa-\rho=(v-\pi)\beta$.

**Proposition 3** (*derived; standard*). Fix package $j$. If effort is interior after every signal ($\rho A_j(s)<k_j$), the study lowers social cost by
$$\Big(\kappa\rho-\tfrac{\rho^2}{2}\Big)\frac{\mathrm{Var}(A_j(S))}{k_j}\ \ge0 .$$
Average effort is unchanged, $\E e_j(S)=\rho\bar A_j/k_j$. Effort is reallocated toward high-need signals, and expected corrective work falls by $\rho\,\mathrm{Var}(A_j(S))/k_j$. The value is increasing in $\pi$ (for $\rho\le\kappa$) and in $\gamma$.

*Proof.* $f_j$ is concave quadratic on the interior region and $\E A_j(S)=\bar A_j$, so $f_j(\bar A_j)-\E f_j(A_j(S))=(\kappa\rho-\rho^2/2)\mathrm{Var}(A_j(S))/k_j$. Effort is linear in $A$, so its mean is unchanged. Expected residual need is $\E M(S)-\E[e_j(S)A_j(S)]=\E X-\rho\E[A_j(S)^2]/k_j$. $\square$

So in the interior a study that reveals low $X$ lowers effort, and that is efficient: effort moves to where it is needed.

**Proposition 4** (*derived; close to standard*). Fix package $j$. If, without the study, the developer exerts full effort ($\rho\bar A_j\ge k_j$), and a low signal makes effort interior, the study can *raise* social cost. For a symmetric two-point signal $A_j(s)\in\{\bar A_j-\delta,\bar A_j+\delta\}$ at the threshold $k_j=\rho\bar A_j$,
$$\mathrm{VOI}_{\text{fixed }j}=\tfrac12\Big[-(\kappa-\rho)\delta+\big(\kappa-\tfrac{\rho}{2}\big)\frac{\delta^2}{\bar A_j}\Big],$$
which is negative iff $0<\delta<2(\kappa-\rho)\bar A_j/(2\kappa-\rho)$. This needs $v>\pi$ and $\beta>0$. The harm increases in $v$ and $\beta$ (through $\kappa-\rho=(v-\pi)\beta$) and is reduced by larger $\gamma$.

*Proof.* At $\bar A_j=k_j/\rho$: $f_j(\bar A_j)=k_j/2-\kappa\bar A_j$. The high signal gives $k_j/2-\kappa(\bar A_j+\delta)$; the low signal gives $-(\kappa\rho-\rho^2/2)(\bar A_j-\delta)^2/k_j$. Substituting $k_j=\rho\bar A_j$ and simplifying gives the display. Its derivative in $\kappa$ is $\tfrac12(-\delta+\delta^2/\bar A_j)<0$ for $\delta<\bar A_j$. An increase in $\gamma$ raises $\kappa$ and $\rho$ equally, leaving $\kappa-\rho$ fixed and raising $\kappa-\rho/2$. $\square$

*Mechanism.* Without the study, the developer's private stake already buys full effort, which is socially right. A low reading cuts private effort below the social optimum (here first-best effort is still 1, since $\kappa A_j(l)\ge k_j$ for small $\delta$). A high reading cannot raise effort above the cap. The response is one-sided, so information lowers expected implementation. This is the precise sense in which "a study that reveals low $X$ lowers effort" is harmful. The $e\le1$ cap is not an artefact: $e$ is a success probability.

**Corollary 5** (*derived; (a)(c) standard, (b) close to standard*).
(a) If the jurisdiction also conditions the package on $S$, the harm in Proposition 4 arises only if the package stays required after the low signal. When the low signal also makes "no package" optimal, the low-effort state is never reached and total VOI can exceed its full-compliance value (Example A below).
(b) The developer's private value of the study for its own effort choice, with the package fixed, is always $\ge0$ (single decision-maker). A developer free to commission its own study, as Frye's optional re-study allows for the baseline (`frye-011`), would therefore study even when Proposition 4 makes this socially harmful. That the right would be used this way for $X$ is [hypothetical]; no clause gives such an option for a predictive study.
(c) If the developer learns $S$ regardless (it can always run its own acoustic model), the comparison "require the study vs not" holds the developer's information fixed and only adds the jurisdiction's ability to set $j(S)$. Its value is $\min_j\E C_j(S)-\E\min_jC_j(S)\ge0$. Proposition 4 then argues for *conditioning the package on the study*, not for avoiding it.

## 3 Numerical example

Constructed numbers, not estimates. $X\in\{0.2,\,1.6\}$ equally likely; symmetric signal accuracy $q=0.8$, so $\Pr(X=1.6\mid h)=0.8$, $\Pr(X=1.6\mid l)=0.2$, $p_l=p_h=0.5$. Package $a=1$, $c=0.25$, $d=0.3$; $\gamma=0.1$, $\beta=0.7$, $\pi=1$; study $c_s=0.02$, $d_s=0.05$. Then $A(l)=0.36$, $A(h)=0.84$, $\bar A=0.60$. The closed form of Proposition 2 matches brute-force enumeration to $3\times10^{-15}$ on a grid of $v\in[0,20]$.

**Full compliance, varying $v$** (script output):

| $v$ | VOI | $c_s+vd_s$ | net |
|---|---|---|---|
| 0.5 | 0.0000 | 0.045 | −0.045 |
| 1 | 0.0610 | 0.070 | −0.009 |
| 2 | 0.1550 | 0.120 | +0.035 |
| 3 | 0.1790 | 0.170 | +0.009 |
| 5 | 0.2270 | 0.270 | −0.043 |
| 8 | 0.2990 | 0.420 | −0.121 |

The study pays for $v\in[1.096,\,3.346]$; the analytic endpoints solve $p_h\varphi_h(v)=c_s+vd_s$ and $-p_l\varphi_l(v)=c_s+vd_s$, and the grid gives $[1.100,3.345]$. VOI keeps rising in $v$ because the package is time-ambiguous ($\beta A(l)=0.252<d=0.3<\beta A(h)=0.588$), but its asymptotic slope $\min\{0.5\cdot0.288,\ 0.5\cdot0.048\}=0.024$ is below $d_s=0.05$, so the interval is bounded above, as Proposition 2(b) says.

**Full compliance, varying $\beta$ at $v=3$:** VOI $=0$ for $\beta\le0.4$, $0.223$ at $\beta=0.6$, $0.179$ at $0.7$, $0.071$ at $0.9$, $0$ for $\beta\ge1.2$. This is the tent; the study pays only for $\beta$ around $0.6$–$0.7$.

**Hidden effort, interior (Prop. 3):** package fixed, $k=2$, $v=3$. Effort $0.144$ after $l$, $0.336$ after $h$, $0.240$ without the study; mean unchanged. Value $=0.041472$ by simulation and by formula. $\E Z_1$ falls from $0.7560$ to $0.7330$ (formula $\rho\mathrm{Var}/k=0.0230$). The agency loss relative to first-best effort *rises* ($0.1764\to0.2046$) but by less than the efficiency gain.

**Hidden effort at the cap, Example B (Prop. 4):** cheap package $c=0.05$, $d=0$, $k=0.48=\rho\bar A$. The package is optimal after every signal, so under full compliance VOI $=0$. Under hidden effort, effort is $1$ without the study, and $0.6$ after $l$ and $1$ after $h$ with it. Expected corrective delay rises from $0.2100$ to $0.2604$.

| $v$ | 1 ($=\pi$) | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|
| VOI, hidden effort | +0.0192 | −0.0312 | −0.0816 | −0.1824 | −0.3336 |

The developer's private VOI is $+0.0192$ at every $v$ (Corollary 5b). At $v=3$ the formula of Proposition 4 with $\delta=0.24$ gives $-0.0816$, matching.

**Example A (Corollary 5a):** same as Example B but $c=0.25$, $d=0.3$, so the low signal drops the package. At $v=3$, VOI is $0.229$ under hidden effort, equal to its first-best-effort value, against $0.179$ under full compliance. For the fixed package the value would have been $-0.0816$. By $v$: $0,\ 0.085,\ 0.229,\ 0.347,\ 0.419$ for $v=1,2,3,5,8$ (full compliance: $0.061,\ 0.155,\ 0.179,\ 0.227,\ 0.299$).

**Robustness check:** over 20,000 random instances (3 states, 3 signals, random parameters with $v\ge\pi$), VOI under hidden effort was negative in some instances (minimum $-0.54$), including instances with package choice. So negative values are not specific to the constructed example. I did not tabulate how often.

## 4 Novelty verdict

| Result | Nearest known result | Source and how checked | Label |
|---|---|---|---|
| Prop. 1 (study iff EVSI ≥ cost) | EVSI; EVPI and stochastic programming | Raiffa & Schlaifer (1961), *Applied Statistical Decision Theory*; Avriel & Williams (1970), "The value of information and stochastic programming," *Operations Research* 18(5); Birge (1982), "The value of the stochastic solution...," *Math. Programming* 24. All **from memory, unverified** | standard |
| Prop. 2(a) (tent in $\gamma,\beta$; substitutes/complements switch at prior indifference) | value of information maximal near indifference; no general monotonicity of information value in problem parameters | Hilton (1981), "The determinants of information value," *Management Science* 27(1). **From memory, unverified** | standard |
| Prop. 2(b) (interval in $v$; time-ambiguity condition) | ex ante experimentation with an opportunity cost of delaying adoption, plus ex post learning and withdrawal; a higher cost of delay lowers the value of ex ante information | Henry, Loseto & Ottaviani (2021 working paper), "Regulation with Experimentation: Ex Ante Approval, Ex Post Withdrawal, and Liability," `lit/hlo_final.pdf`. **Partly read** (abstract, introduction, discussion around Props. 1–3) | close to standard |
| Newsvendor remark | critical-fractile design | textbook | standard |
| Prop. 3 (interior: information reallocates effort, value ∝ Var) | information is valuable when the agent's objective is a scaled version of the principal's; linear response, so Jensen on a quadratic | no specific source needed | standard |
| Prop. 4 / Cor. 5 (information before effort can lower welfare; developer wants it anyway) | information given to an agent before effort can hurt the principal; principal may prefer the agent uninformed | Crémer (1995), "Arm's length relationships," *QJE* 110(2); Lewis & Sappington (1997), "Information management in incentive problems," *JPE* 105(4). Both **from memory, unverified**; I have not checked that either has this exact no-transfer, capped-probability form | close to standard |

**Would a referee say "this is X applied to noise"?** For Section 2.1, yes: "EVSI in a two-stage problem with recourse." For Section 2.3, probably: "the known point that information delivered to an agent before effort can hurt the principal, here via a capped effort response." The capped-success-probability channel and the closed-form threshold in Proposition 4 are specific, but a referee would see them as an example rather than a theorem. The OR/OM framing (EVSI in two-stage stochastic programs) does not change this. The stochastic-programming EVPI/VSS literature takes the first-stage decision as the only one that uses information, and has no agent.

**What is specific to data-center agreements?** Little beyond the clauses that motivate it:
1. Loudoun's rule makes the package a deterministic function of the pre-study and sizes it to the study's prediction. The model says the design target should be a posterior quantile that depends on correction cost and speed (the newsvendor remark) [inference].
2. Studies are developer-commissioned and jurisdiction-reviewed, so the developer is informed whether or not the jurisdiction requires a study. This makes Corollary 5(c), not Proposition 4, the relevant comparison [inference].
3. Speed-to-market pressure enters through $v$ in three places. Proposition 2(b) is the only result whose form depends on that.

None of these would carry a paper. My recommendation is to keep this add-on as a short remark in the merged document: "a pre-study pays only in an intermediate band of correction cost, speed and delay value; under hidden effort it should be paired with a package conditioned on its result."

## 5 What would change the verdict

- **Evidence that pre-studies are discretionary.** If agreements or code variants exist where the jurisdiction chose *not* to require a pre-study, or where its scope (monitoring length, modeling) is negotiated, Proposition 2(b) would describe an observed decision. The sample does not show this.
- **Strategic study design.** If clauses let the developer choose the study's precision or timing, the model becomes Bayesian persuasion or strategic experimentation by the regulated party (Henry & Ottaviani-type). That is a different and possibly more interesting model, but it is currently [hypothetical]; the certified-engineer and reviewer clauses point the other way.
- **A dynamic version.** If multi-building phasing lets the post-study of building 1 act as the pre-study of building 2 (Loudoun requires a post-study per certificate of occupancy, `loudoun_crossmill-048`), learning across phases is a small dynamic program. The question would be whether to front-load mitigation in phase 1 to learn. This links to the multistage extension in `advisor_model_v0.tex` Section 5.1 and could give a non-textbook result, but it is a second change.
- **Generality of Proposition 4.** If the negative-VOI region in the random instances turns out to be large under plausible parameters, Proposition 4 becomes a substantive warning rather than a corner case. If it requires the knife-edge $k_j\approx\rho\bar A_j$, it is a curiosity. I have not mapped this.
- **Reading the cited papers.** If Crémer (1995) or Lewis & Sappington (1997) does not contain the no-transfer case, Proposition 4's label might move to "possibly new". I doubt it.
