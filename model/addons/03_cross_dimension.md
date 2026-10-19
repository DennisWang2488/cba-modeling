# Add-on 03: Protection in one dimension affects another

*Source: `advisor_model_v0.tex` §5.3. Derivations checked with a script kept in the session scratchpad (`addon03.py`); outputs are copied below. Status labels: derived / numerical / conjecture; standard / close to standard / possibly new.*

**One change.** The upfront choice now includes a cooling technology that helps one standard (water) and hurts another (noise). Then we compare a jurisdiction that writes each requirement separately ("siloed") with one that chooses both jointly.

## 0. Bottom line

**Verdict: kill as a stand-alone contribution; keep at most as one remark or scenario.** Under full compliance, siloed drafting picks the wrong cooling technology exactly when the ignored noise cost exceeds the water office's net gain, and joint design pairs the louder technology with a stronger noise package; both are textbook externality/complementarity results (Topkis; Milgrom–Roberts). The only baseline-specific feature is that mandatory study and full correction cap the siloing loss at $K_N\delta\Pr(\text{noise binds})$ and turn the coordination failure into a later opening rather than an unmet standard (example: parallel siloing raises social cost 1.70 → 2.22 and expected delay 0.20 → 0.45). Under Section 4's hidden effort this is **not** Holmström–Milgrom multitasking: both dimensions are measured and corrected, so with substitutable efforts the only distortion is the delay wedge $b=v-\pi$, and with $b=0$ effort is efficient. The one finding worth a sentence (close to standard): if the noise package may fail, a cross-effect that full compliance makes free becomes costly, while the developer's effort response offsets part of it; in the example, louder chillers can even lower expected noise-correction delay, which is the Section 4 "stakes" mechanism again. Clause motivation exists for the technology mandates (St. Louis, Frye, Lancaster), but no clause in the sample states the cross-effect itself, so that part is **hypothetical**.

## 1. Setup change and clause motivation

### 1.1 Clause motivation (files)

The files contain clauses that set cooling technology for water reasons in the same document as noise or electricity standards:

- **St. Louis Armory (`stlouis`).** Registry status: "future CBA term sheet; coded separately from the approved permit conditions." [inference: the rows below, with locators such as "Noise and Vibration Controls" and "Water Responsibility", come from the separately coded permit (CUP) conditions; I did not re-check the source PDF.] Three interacting requirements sit under three different headings:
  - `stlouis-116` (Water Responsibility): "Must use a closed loop system and air-cooled chillers to minimize water consumption."
  - `stlouis-108`, `-111` (Noise; Building Design & Equipment Screening): "Abide by the City of St. Louis Noise Ordinance"; "Noise-emitting equipment must be fully enclosed within acoustically treated structures…"
  - `stlouis-125` (Energy): "Maintain a Power Usage Effectiveness (PUE) of 1.25 or better…"
  - No clause links them. [inference, engineering, not in files: air-cooled chillers move load from water to fan and compressor power and raise rooftop noise. Fully enclosing heat-rejection equipment can restrict airflow. The water clause therefore tightens both the noise and the PUE constraints.] This is the clearest "siloed" form in the sample.
- **Frye Road, Chandler AZ (`frye`), approved development agreement.** `frye-002`: "may not incorporate or use any Water-Based Cooling Systems"; `frye-003`: replacements only with "Mechanical Cooling Systems that do not rely on evaporative cooling." Separately, `frye-010`: "A violation of the City's Data Center Sound Requirements will be deemed a violation of this Agreement." `frye-012` requires an updated baseline sound study "prior to commencing operation of, and issuance of a certificate of occupancy." This matches the baseline's study-then-correct-before-opening timing. The water ban fixes the technology; the noise outcome is checked later. The agreement does not link the two.
- **Lancaster AI Hub (`lancaster`), draft CBA.** This is the jointly specified form. `lancaster-004`/`-056` require "low noise, magnetic levitation-based chiller systems specifically designed for use in urban areas." `lancaster-057` adds: "Those chillers will be part of a closed-loop cooling system … operated with minimal use of municipal water." Standards on both sides appear in the same document: ambient-noise non-exceedance (`lancaster-001`) and a municipal-water cap of 20,000 gal/day (`lancaster-037`). One package clause addresses both dimensions.
- **Others, for context:**
  - `loudoun_crossmill-066`/`-067` (approved proffers): "reduce energy and water usage", with "air-cooled/adiabatic chiller plant and/or liquid to chip … closed loop."
  - `pima_blue-003` (MOA, county signature blank): "air cooling technology incorporating a closed-loop system."
  - `deforest-059` (withdrawn draft): closed-loop systems "that do not rely on evaporation."
  - `desoto-291` (approved): acknowledges operations "requires continuous evaporative cooling", i.e. the opposite technology.

The sample does not show how common either form is, and I infer none. The St. Louis/Frye vs. Lancaster contrast serves only as a scenario. No clause in the sample states the cross-effect itself; the link between technology and the other dimension comes from outside the files (`advisor_model_v0.tex` cites Microsoft's description of higher power use under mechanical cooling).

### 1.2 Model

**Base: §3.2 (several packages, full compliance) for Results 1–3; §4 (hidden effort) for Results 4–5.**

- **Dimensions.** $i\in\{N,W\}$ (noise, water). Each has an exceedance $X_i\ge0$ with known distribution, correction cost $\gamma_i$ and correction time $\beta_i$ per unit. Write $K_i:=\gamma_i+v\beta_i$ (social) and $K_i^p:=\gamma_i+\pi\beta_i$ (private).
- **Cooling technology.** $t\in\{E,A\}$ (evaporative = status quo, normalized to zero; air-cooled/closed-loop). $A$ costs $c_A$ and takes $d_A$ days. It reduces water exceedance by $a^W$ and raises noise exceedance by $\delta\ge0$. **This sign pattern is the one change.**
- **Noise package.** $j\in\{0,\dots,J\}$ with $(a_j,c_j,d_j)$, as in §3.2.
- **Study and correction (both dimensions):**
$$Z_W=\big(X_W-a^W\mathbf 1\{t=A\}\big)_+,\qquad Z_N=\big(X_N+\delta\mathbf 1\{t=A\}-a_j\big)_+,\qquad m_{1i}=w_{1i}=Z_i.$$
  Opening time is $T=T_0+d_t+d_j+\beta_NZ_N+\beta_WZ_W$; the additive, non-overlapping assumption is carried over from §3.
- **Social cost.**
$$C(t,j)=\underbrace{c_t+vd_t+K_W\,\E Z_W}_{C_W(t)}+\underbrace{c_j+vd_j+K_N\,\E Z_N}_{C_N(j\mid t)}.$$
- **Joint jurisdiction.** It chooses $\min_{t,j}C(t,j)$.
- **Siloed jurisdiction.** The water clause picks $t^S=\arg\min_t C_W(t)$. Two versions:
  - **Sequential siloed:** the noise clause picks $j=\arg\min_j C_N(j\mid t^S)$ knowing $t^S$.
  - **Parallel siloed:** the noise clause picks $j^0=\arg\min_j C_N(j\mid E)$, as if the cooling technology were the status quo.
  - [inference] Clause-by-clause drafting under separate headings, as in St. Louis, is closer to the parallel version.

Define $\Delta_W:=c_A+vd_A-K_WA^W$ with $A^W:=\E\min\{X_W,a^W\}$. This is the §3 package comparison for water alone; $A$ is water-optimal iff $\Delta_W\le0$. Define the cost of the cross-effect after the noise clause re-optimizes:
$$\Gamma:=\min_jC_N(j\mid A)-\min_jC_N(j\mid E).$$

## 2. Results

**Result 1 (complementarity).** *Derived; standard.* Let the packages be ordered by attenuation. The cross-difference $C_N(j\mid A)-C_N(j\mid E)=K_N\big(\E(X_N+\delta-a_j)_+-\E(X_N-a_j)_+\big)$ is non-increasing in $a_j$. Hence the jointly optimal noise package is weakly stronger under $A$ than under $E$.

*Proof.* $g(a):=\E(X+\delta-a)_+-\E(X-a)_+$ has derivative $-[\bar F(a-\delta)-\bar F(a)]\le0$. So $C$ has decreasing differences in $(\mathbf 1\{t=A\},a_j)$, and Topkis's theorem gives the monotone selection. $\square$

**Result 2 (siloing error and its bound).** *Derived; standard (the bound's form is specific to the full-correction baseline).*
(i) Joint chooses $A$ iff $\Delta_W+\Gamma\le0$; sequential siloed chooses $A$ iff $\Delta_W\le0$. Siloed over-adopts the air-cooled technology exactly when $-\Gamma<\Delta_W\le0$, and the loss is then $\Delta_W+\Gamma$.
(ii) $0\le\Gamma\le K_N\big(\E(X_N+\delta-a_{j^0})_+-\E(X_N-a_{j^0})_+\big)\le K_N\,\delta\,\Pr(X_N>a_{j^0}-\delta)\le K_N\delta.$
So siloing costs nothing when, after the default noise package, the noise standard has enough slack to absorb $\delta$ in every realization.

*Proof.* (i) is a direct comparison. (ii) The lower bound holds because $C_N(j\mid A)\ge C_N(j\mid E)$ for each $j$. The upper bound evaluates $\min_jC_N(j\mid A)$ at $j^0$. The last steps use $(x+\delta)_+-x_+\le\delta\mathbf 1\{x>-\delta\}$. $\square$
(Script: 20,000 random instances, zero violations of (ii) or of Result 1.)

**Result 3 (parallel siloing moves the error into delay).** *Derived; close to standard.* Under parallel siloing the noise package $j^0$ may be too weak for $t^S=A$. The additional loss relative to sequential siloing is $C_N(j^0\mid A)-\min_jC_N(j\mid A)\ge0$. All of it arises through larger expected correction $\E Z_N$, i.e. corrective cost plus delay $\beta_N\E Z_N$ before opening. The standard is still met because correction is mandatory. [inference] The Frye structure (technology fixed by the water ban, noise verified by a sound study before the certificate of occupancy) is where this cost would show up: as a delayed certificate, not as an unmet noise limit.

**Result 4 (cross-effects when the noise package may fail).** *Derived; close to standard.* Use the §4 base: the noise package succeeds with probability $e$, effort costs $k_je^2/2$, and the water technology is fully verifiable. Let $A_j(\delta):=\E\min\{X_N+\delta,a_j\}$ and $F_\delta:=\Pr(X_N+\delta<a_j)$. Then:

(a) **Effort rises with the cross-effect.** $e_j^*(\delta)=\min\{1,K_N^pA_j(\delta)/k_j\}$, with $A_j'(\delta)=F_\delta\ge0$. A louder cooling plant raises the developer's stake in making the enclosure work.

(b) **Unreliability creates a cross-cost that full compliance hides.** With $e$ held fixed, the cross-cost is $K_N[\delta-e(A_j(\delta)-A_j(0))]$, which exceeds the guaranteed-implementation cross-cost $K_N[\delta-(A_j(\delta)-A_j(0))]$ by $(1-e)K_N(A_j(\delta)-A_j(0))\ge0$. The slack in Result 2(ii) no longer protects a siloed design.

(c) **The effort response offsets part of it.** At interior effort, the social noise cost $S_j(\delta)$ satisfies
$$S_j'(\delta)=K_N(1-eF_\delta)-(v-\pi)\beta_N\,eF_\delta,$$
which is strictly below the fixed-effort derivative $K_N(1-eF_\delta)$ when $b\beta_NeF_\delta>0$. It is negative iff
$$eF_\delta>\frac{\gamma_N+v\beta_N}{\gamma_N+(2v-\pi)\beta_N}.$$
Since $e^*(0)<e^*(\delta)\le e^{s}(\delta)$ and social cost is convex in $e$, responsive effort always gives a lower cross-cost than effort held at $e^*(0)$.

*Proof.* Social cost is $c_j+k_je^2/2+K_N(\E X_N+\delta-eA_j(\delta))$. Differentiate in $\delta$ with $e=e^*(\delta)$. Using $k_je^*=K_N^pA_j$ and $de^*/d\delta=K_N^pF_\delta/k_j$, the effort term is $(k_je-K_NA_j)\,de/d\delta=-(v-\pi)\beta_NA_j\cdot K_N^pF_\delta/k_j=-b\beta_NeF_\delta$. For the comparison with fixed effort: the socially optimal effort at $\delta$ is $e^s(\delta)=K_NA_j(\delta)/k_j>e^*(\delta)$. $\square$
(Script: finite-difference check on 5,000 random interior instances, zero mismatches.)

Implication [inference]: under hidden effort the siloed error can run in either direction. Siloed drafting understates the cross-cost through (b) and overstates it through (c). Which effect dominates depends on parameters, so no general sign claim is available.

**Result 5 (is this Holmström–Milgrom?).** *Derived; standard as algebra; the answer is "no".* Suppose instead the developer exerts hidden efforts $e=(e_N,e_W)$ on the packages for the two dimensions, with cost $\tfrac12e^\top\mathbf Ke$, $\mathbf K=\begin{psmallmatrix}k_N&\kappa\\\kappa&k_W\end{psmallmatrix}$, $\kappa>0$ (substitutes), interior. Each dimension is studied and corrected. Then
$$e^p-e^s=-b\,\mathbf K^{-1}(\beta_NA_N,\ \beta_WA_W)^\top,$$
so
$$e^p_N>e^s_N\iff\kappa\beta_WA_W>k_W\beta_NA_N.$$
The developer over-invests in the dimension that is faster to correct and under-invests in the slower one, because it under-weights delay. With $b=0$, $e^p=e^s$ for every $\mathbf K$.
This is not HM: (i) no task is unmeasured or measured with noise, since the study and full correction cover both; (ii) there is no risk-sharing or wage instrument, since the jurisdiction chooses only packages; (iii) cost substitutability alone causes no distortion. In HM, by contrast, an unmeasured task distorts incentives even without a wedge. What remains is the single-dimension §4 wedge, stacked into a vector. It would become HM only if one dimension were reported without correction (e.g. `stlouis-013`/`-126`: annual reporting of electricity, water, and PUE, with no remedy coded); that is a different add-on (§5).

## 3. Numerical example (constructed numbers, not estimates)

**Parameters.** $v=3,\ \pi=1$.
- Water: $X_W\in\{0.5,1.5\}$ equally likely, $\gamma_W=0.2$, $\beta_W=0.5$ ($K_W=1.7$). Air-cooled: $a^W=1.5$, $c_A=0.6$, $d_A=0.1$. So $A^W=1.0$ and $\Delta_W=-0.80$: water alone favors $A$.
- Noise: $X_N\in\{0.2,0.8\}$ equally likely, $\gamma_N=0.1$, $\beta_N=0.7$ ($K_N=2.2$), $\delta=0.6$.
- Noise packages $(a,c,d)$: none $(0,0,0)$, moderate $(0.6,0.22,0)$, strong $(1.4,0.5,0.1)$.

Script output (full compliance):

```
E none     C_W=1.700 C_N=1.100 total=2.800 delay=0.850
E moderate C_W=1.700 C_N=0.440 total=2.140 delay=0.570
E strong   C_W=1.700 C_N=0.800 total=2.500 delay=0.600
A none     C_W=0.900 C_N=2.420 total=3.320 delay=0.870
A moderate C_W=0.900 C_N=1.320 total=2.220 delay=0.450
A strong   C_W=0.900 C_N=0.800 total=1.700 delay=0.200
joint        (A, strong)    1.700  delay 0.200
seq siloed   (A, strong)    1.700  delay 0.200
par siloed   (A, moderate)  2.220  delay 0.450
Gamma = 0.360;  Delta_W + Gamma = -0.440
cross-difference: none 1.32, moderate 0.88, strong 0.00   (Result 1)
```

How to read it:
- The joint choice pairs the air-cooled plant with the strong enclosure (Result 1: the cross-difference falls to zero at the strong package).
- Sequential siloing happens to match the joint choice here, since $\Delta_W+\Gamma<0$.
- Parallel siloing keeps the moderate package chosen for evaporative cooling. Social cost rises by 0.52 and expected opening delay more than doubles (0.20 → 0.45). All of the increase is noise correction (noise-correction delay 0.35 vs 0); this is Result 3.
- To get siloed over-adoption of $A$ (Result 2(i)), raise $c_A$ so that $-0.36<\Delta_W\le0$.

**Hidden effort (Result 4).** Strong-type package $a=1.5$, $c=0.1$, $k=1$, $X_N\in\{0.2,0.4\}$ (spare attenuation, $F_\delta=1$ throughout). Threshold for $S'<0$: $eF>0.611$.

```
delta  e     S       dS/dδ (num = formula)  fixed-effort dS/dδ  exp. noise-correction delay
0.0   0.24  0.6304   1.336                  1.672               0.160
0.3   0.48  0.9016   0.472                  1.144               0.218
0.5   0.64  0.9384  -0.104                  0.792               0.202
0.7   0.80  0.8600  -0.680                  0.440               0.140
cross-cost S(δ)-S(0):  guaranteed e=1: 0.000 at every δ
                       fixed e=0.24:   0.50, 0.84, 1.17   (δ=0.3,0.5,0.7)
                       responsive e:   0.27, 0.31, 0.23
```

With guaranteed implementation the cross-effect costs nothing: spare attenuation absorbs it, so siloing is harmless. With hidden effort it costs 0.23–0.31, about a quarter to a half of what it would cost if effort did not respond. Past $\delta\approx0.46$, louder chillers lower both the marginal social cost and the expected correction delay ($0.16\to0.14$ between $\delta=0$ and $0.7$). This is the §4 reversal logic reappearing through another dimension.

**HM check (Result 5).** $\gamma=(0.3,0.1)$, $\beta=(0.2,0.9)$, $A=(1.0,0.4)$, $k_1=k_2=2$, $\kappa=1.5$: private $e=(0.229,0.029)$, social $e=(0.069,0.509)$. Over-effort on the fast-correcting dimension; the formula's prediction of $+0.160$ matches. Setting $v=\pi$ gives zero difference.

## 4. Novelty verdict

| Result | Nearest known result | Source status | Verdict |
|---|---|---|---|
| 1 Complementarity | Topkis (1978, *OR*) monotone comparative statics; Milgrom & Roberts (1990, *AER*) complementarities | from memory, unverified | standard |
| 2 Siloing error = ignored externality; bound | Coordinate-wise optimization of a non-separable objective; Alonso, Dessein & Matouschek (2008, *AER*), "When does coordination require centralization?" (value of central coordination rises with interdependence) | from memory, unverified | standard; the $K_N\delta\Pr(\cdot)$ bound is the full-correction baseline restated |
| 3 Parallel siloing → delay | Same as 2 combined with the §3 recourse structure | — | close to standard |
| 4 Unreliability raises cross-cost; effort offsets | Second-best envelope (Lipsey & Lancaster 1956, *RES*); "higher stakes raise effort" is the §4 mechanism itself. Restoration/performance contracts: Kim, Cohen, Netessine & Veeraraghavan (2010, *MS*), cited in the advisor note | Lipsey–Lancaster from memory; Kim et al. abstract-level (cited in `advisor_model_v0.tex`, PDF not in `lit/`) | close to standard |
| 5 Not HM | Holmström & Milgrom (1991, *JLEO*); Baker (1992, *JPE*) | from memory, unverified | standard algebra; useful negative answer |
| Multi-attribute regulation generally | Weitzman (1974, *REStud*) instrument choice; Drake, Kleindorfer & Van Wassenhove (2016, *POM*) technology choice under emissions regulation; Ambec & Coria (2013, *JEEM*) prices vs quantities with multiple pollutants | Weitzman and Drake et al. abstract-level via `lit/reports/03_or_modeling.md`; Ambec & Coria from memory, unverified | Drake et al. is the nearest OR/OM template (technology portfolio under a regulated externality) |

`lit/` and `lit/reports/` contain nothing on multitask agency or multi-pollutant regulation. Every citation above except Weitzman and Drake et al. still needs a full-text check before it goes to the advisor.

**Would a referee say "this is X applied to noise"?** Yes. Results 1–3 would read as "complementarity / coordination failure applied to cooling equipment"; Result 4 as "the second-best effect of raising stakes, already in your §4"; and Result 5 shows the add-on is *not* multitasking, which removes one candidate framing without adding a result.

**What is specific to data-center agreements?**
- (a) The technology that saves water is the one that adds noise and electricity load. Together with the clause pattern (water-motivated cooling mandates under one heading, noise and PUE standards under others: St. Louis, Frye), this gives a concrete, documentable reason why siloed drafting could matter.
- (b) Mandatory pre-opening studies (Frye, Lancaster) turn a coordination failure into delay rather than unmet standards. This is a scenario for the paper's motivation, not a theorem.

## 5. What would change the verdict

- **Unequal verification across dimensions.** If one dimension were measured by a study with mandatory correction while another were only reported (PUE or electricity reported annually, as in `stlouis-013`/`-126`, with no remedy coded), and efforts were substitutes, HM would apply directly. The answer would be the HM one: weaker incentives on the measured dimension, or bundling the unmeasured one into the package specification. That is still standard, but it would be a clean, data-motivated application. The clause data would need to show consistent differences in verification and remedies across issues within the same agreement.
- **Endogenous local resource conditions** (the second half of §5.3): water scarcity rising over time, making the preferred technology switch after construction. This combines with the multistage add-on; the cross-effect would then work through switching costs between installed technologies. It could be possibly new only if the switching cost structure comes from actual clauses (e.g. `frye-004`: replacement required before the certificate of occupancy for the expansion).
- **A sign result in Result 4(c) that survives a calibrated $X_N$ distribution.** If, for realistic attenuation margins, siloed drafting systematically *under*-adopts water-saving technology under hidden effort, that would be an unexpected policy message. I have only a constructed example, so this is a **conjecture**.
- **Evidence I could not obtain:** the actual cross-effect size $\delta$ for air-cooled vs. evaporative chillers at a property line, and whether any agreement prices or caps it. No clause in the sample does; the component is clause-motivated in its technology mandates but **hypothetical** in its cross-effect.
