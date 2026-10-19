# Add-on 07: Post-opening enforcement chosen by the county under fiscal exposure

**One change.** The exogenous probability $\lambda$ that post-opening correction is enforced (`requirement_game_v0.tex` §5.1) is replaced by the county's sequentially rational decision to revoke a tax abatement, given what it gains and loses fiscally, while the developer holds an exit option.

**Baseline.** `advisor_model_v0.tex` §4 (hidden effort $e$, cost $ke^2/2$) in the ungated regime $g=0$ of `requirement_game_v0.tex` §§4–5.1 (correction after opening, harm $h$ per day, persistence $N$ days if uncorrected), under its Assumption P ($X\in\{0,1\}$, $\Pr(X=1)=\mu$, $a\ge 1$, so $M=A=\mu$). That is the smallest base in which post-opening enforcement exists at all. Notation follows those files: $\gamma,\beta,\pi,b,v=\pi+b,k,h,N$. **Renaming:** the task's abatement $A$, payment $P$ and tax base $T$ clash with $A_j=\E[\min\{X,a_j\}]$ and with opening time $T$. Here they are $R_1$, $P_1$ and $\Theta$ (defined in §1).

## 0. Bottom line

The core result is standard, and I say so first. With payments tied to the abatement and an at-will exit, the only post-opening fiscal sanction (revoking the abatement) has bite and credibility equal to one number: the net remaining subsidy $D:=R_1-P_1$. Correction is carried out iff $D\ge\kappa$ (the county's cost of enforcing) and $\gamma Z\le D$. This is deferred-payment / relational-contract logic: the most the principal can take is the agent's remaining rent (Babich–Tang 2012; Levin 2003; Taylor–Plambeck 2007). The "credible iff $A>P$" condition comes out, but it does not bind in practice. Exit means any agreement still alive at the study already has $D\ge 0$. The binding conditions are $\kappa$ and *linkage*: is a noise breach a default that triggers revocation? In the sample, only Wallingford (unsigned) has that link. The timing question does not reverse Babich–Tang. The county should defer what it pays (abatement) and front-load what it is paid (community payment). That is Babich–Tang's rule applied to a transfer running in each direction. What is useful for the merged document: requirement_game's $\lambda$ and its post-opening cap $L$ both become functions of one observable design variable, $D$. In that model, an annual, locally revocable abatement is a substitute for the certificate gate. Moving from front-loaded to annual abatement moves the gate threshold $h^*$ from 0.253 to 1.056 in the v0 example. Novelty verdict: standard mechanism, with a clause-specific application. It is not a stand-alone contribution.

## 1. Setup change and clause motivation

### 1.1 Clause facts ([file] = text says so; status from `projects_registry_v1.csv`)

- **Developer exit at will, facility keeps operating.** [file] `desoto-117` "Developer may terminate this Agreement at any time" (DeSoto, approved, redacted). `dekalb_vector-067` "at any time and for any reason" (DeKalb, adopted). `elpaso-027`, `-251`, same wording (El Paso, executed). Cedar Google allows exit only if "in compliance with all material terms … and no Event of Default has occurred" (`cedar_google-157`). After termination the company is "free to proceed with the construction and operation of the Project" (`cedar_google-205`) (public version; execution unverified).
- **Community payments conditioned on the abatement.** [file] `piqua-021`: the PILOT "shall not apply for any tax year in which … no Building … is subject to the CRA Exemption" (scanned copy). `desoto-215`: PILOTs run "during the term of the real property tax abatement". `cedar_google-063/-074`: being current on Community Betterment Fund payments is a condition of the incentives. `wallingford-069`: a final prorated payment on termination (unsigned). Festus: no abatement means no payments (`festus-022`, illegible in OCR; re-OCR in `notes/planning/phase0/02_payment_and_sanctions.md`; approved, residents' lawsuit). The phase-0 note counts 7 of 10 annual-payment projects as abatement-linked. That count describes a small, mostly draft sample and says nothing about prevalence.
- **Revocation as the post-opening sanction.** [file] `desoto-109` "terminate existing Abatements". `cedar_google-148` the City "may terminate the provisions of Section 6.1 and Section 6.4" (the incentives). `piqua-034`: the company must terminate the CRA or not object to its removal. `elpaso-147`: the City's "sole remedy" is termination per phase, and `elpaso-148` says no repayment of grants already received.
- **Noise default linked to revocation: one document.** [file] Wallingford (unsigned) has the following chain. Post-CO measurement (`-170`). Corrective work (`-172`, `-173`). "Compliance is required at all times" (`-174`). Failure is "deemed a breach" (`-176`). Termination (`-095`) and retroactive tax recapture "from the date of notice of noncompliance" (`-099`, `-100`). In the other abatement deals, the phase-0 note finds revocation attached to jobs and investment, not to harm. That is [file note]; I did not re-verify it row by row.
- **Reverse hostages on regulatory action.** [file] `frederick-260`: refund of "all funding" if a County moratorium lasts more than 90 days (rejected proposal). `desoto-014`: the City must rebate other fees if a future council refuses an IRB phase. `cedar_google-081`: the company may withhold Fund payments if rebates go unpaid.
- **Abatement not controlled by the county.** Festus: abatement granted by the Port Authority, not the City [file note, phase 0]. `festus-101`: payments are not excused by force majeure, including moratoria.

### 1.2 Model change

Two dates matter after signing: before the study (construction and opening) and after the study. At signing the agreement fixes:

- $R_1\ge0$: present value, at the study date, of the abatement still to be granted. A front-loaded or state-level exemption has $R_1=0$ for the county.
- $P_1\ge0$: present value of community payments still due. They stop if the abatement ends (bundling, §1.1).
- $\Theta$: present value of the full local tax on the operating facility.

Revenue in the status quo is $\Theta-R_1+P_1$. Define the **net remaining subsidy** $D:=R_1-P_1$.

After the study reveals a shortfall $Z>0$, the county demands correction (notice, as in `cedar_google-146`). The county's enforcement cost $\kappa\sim F$ is realised and observed: legal, administrative, business-climate reputation. Then:

1. The developer corrects (cost $\gamma Z$; the agreement continues), exits (forgoes $R_1$, stops $P_1$), or does neither.
2. If it does neither, the county revokes (it receives $D$, pays $\kappa$; the developer loses $D$) or forbears.

Revocation does not reduce noise. The facility keeps operating (`cedar_google-205`) and $\Theta$ is unaffected. Transfers $R_1,P_1$ carry equal welfare weights. $\kappa$ is a real cost, but it is never incurred on the equilibrium path. Everything else is as in requirement_game §5.1 with an unsecured payment and $p=0$.

## 2. Results

**Proposition 1 (Endogenous enforcement).** *Derived; standard.* In any agreement that reaches the study, $D\ge0$. Correction of a shortfall $Z$ is carried out iff
$$\kappa\le D\quad\text{and}\quad \gamma Z\le D .$$
The developer's expected loss from a shortfall is $F(D)\,\min\{\gamma Z,D\}$. Hence the exogenous parameters of requirement_game §5 become functions of $D$:
$$\lambda=F(D)\cdot\Pr(\gamma Z\le D),\qquad L=D .$$
Under Assumption P, $e_0=\min\{1,\mu F(D)\min\{\gamma,D\}/k\}$. The correction probability is non-decreasing in $R_1$ and non-increasing in $P_1$. It does not depend on $\Theta$, on $h$, or on the county's welfare weight on residents.

*Proof.* Backward induction.

1. If the developer neither corrects nor exits, revoking gives the county $D-\kappa$ relative to forbearing, so it revokes iff $D\ge\kappa$.
2. The developer's continuation value is $D$ under the agreement and $0$ after exit or revocation. If $D<0$ it exits at the first opportunity: at will in DeSoto, DeKalb and El Paso, and in Cedar while still compliant. This proves $D\ge0$.
3. If $\kappa\le D$, correcting yields $D-\gamma Z$ and not correcting yields $0$, so the developer corrects iff $\gamma Z\le D$ and otherwise loses $D$.
4. If $\kappa>D$, it does nothing and keeps $D$.
5. Hence the loss is $\mathbf 1\{\kappa\le D\}\min\{\gamma Z,D\}$; take expectations over $\kappa$.
6. $\Theta$, $h$ and the welfare weight do not enter step 1, because at that node noise persists whatever the county does. $\square$

*Remarks.*

1. **Truncation.** With general $X$, large shortfalls ($Z>D/\gamma$) are never corrected. The county collects $D$ instead: correction is replaced by compensation paid to the treasury, not to residents. This links to requirement_game §"Compensating residents" [inference].
2. **Other obligations.** If the same abatement also secures obligations worth $J_c$ to the county and costing the developer $J_d$ (jobs, investment, as in El Paso), the same proof gives $\kappa+J_c\le D$ and $\gamma Z+J_d\le D$. Revoking for noise also ends the county's leverage over jobs. *Derived; standard (multitask relational contracts).*
3. **Clawback.** A clawback $H$ triggered by default (Wallingford `-100`) raises the bite to $D+H$ only if the developer cannot exit once in breach. Under Cedar-style conditional exit it cannot. Under the at-will wording of DeSoto, DeKalb and El Paso, it can exit before default is declared [inference about legal effect; not verified].

**Corollary 1 (Front-loading and the survival of annual payments).** *Derived; standard (dynamic participation / limited commitment).*

- If the abatement is front-loaded or not held by the county ($R_1=0$), then $D=-P_1$. Any annual payment $P_1>0$ is abandoned at opening under at-will exit. With $P_1=0$, $D=0$ and $\lambda=0$, which is requirement_game's $\lambda=0$ case.
- So under at-will exit, an annual community payment can last only if a larger remaining abatement backs it, or if it is enforced outside the exit right: by courts (Liberty `liberty-025`, specific performance, unsigned) or by a tax lien (`wallingford-144`).
- [Inference] This fits the clause pattern: annual payments are mostly abatement-linked, and the large non-abatement payments (Frederick, Middlesex, Lancaster, Pima) are front-loaded. The sample cannot test this.

**On the Babich–Tang ordering.** *Derived.* The suggested "opposite" ordering does not come out. In Babich & Tang (2012, §4.1) the buyer withholds a contingent payment $q$ that is its own money, and the withholding is costless to it. $R_1$ is exactly that: a deferred payment by the principal, so deferring it raises leverage. $P_1$ is a deferred payment by the *agent*, a hostage held against the principal, so deferring it lowers leverage one for one. The only reversal is in the observable variable (it is better to front-load $P$). The mechanism and the ordering are the same as in Babich–Tang. Their financing-rate wedge ($\alpha_S\ge\alpha_B$) gives the cost of deferral here too. In the example, buying full credibility ($D=K$) stays optimal unless the wedge exceeds about 1–2 per unit of deferred subsidy (§3, Table 3), so the wedge is not an interesting constraint here.

**Proposition 2 (Annual abatement substitutes for the certificate gate).** *Derived given requirement_game Prop. 5.1; monotonicity numerical.*

- For $D\ge\gamma$, the gate threshold is $h^*(D)=h^*_{RG}(\lambda=F(D))$. The reason is that the developer's per-shortfall cost $F(D)\gamma=\lambda\gamma$ and the correction probability $\lambda$ coincide with requirement_game's unsecured, $p=0$ case.
- For $0\le D<\gamma$, correction never happens, but $e_0=\mu F(D)D/k>0$.
- Under requirement_game's condition $h^*(N-\beta)\ge\gamma$, $h^*$ is non-decreasing in $\lambda$, hence in $D$. The gate region shrinks as the remaining net abatement grows.
- [Inference] Withholding the occupancy permit (`cedar_google-152`) matters most where the abatement is front-loaded or held by another body (Festus).

**Proposition 3 (Which sanction depends on the tax base).** *Derived; standard (forbearance / soft budget).* Let a stop order (regulatory sanction) last $\sigma$ days if carried out. Let:

- $\phi$ be the county's daily loss of fiscal and community flows during the stop;
- $\rho$ be the probability the developer then abandons, which loses $\Theta-R_1+P_1$;
- $Q$ be any contractual payout the stop triggers (`frederick-260`, `desoto-014`);
- $w_hhN$ be the weighted harm avoided.

The stop order is credible iff
$$w_h hN\ \ge\ \sigma\phi+\rho(\Theta-R_1+P_1)+Q .$$
Its bite, $\pi\sigma$, is large, so if credible it induces correction.

Credibility falls in $\Theta$, $P_1$ and $Q$, and rises in $R_1$ and $w_h$. Fiscal revocation (Prop. 1) depends on none of $\Theta$, $Q$ or $w_h$. So fiscal dependence weakens only the regulatory channel. The abatement channel is revenue-raising for the enforcer. *Proof:* compare the county's payoffs at the node where the developer has refused. $\square$

[Inference] The flip side of a revenue-raising sanction is the temptation to revoke without a breach. Notice-and-cure clauses (`cedar_google-146`, 60 days; `desoto-104`; `elpaso-147`; `wallingford-095`) can be read as the developer's protection against that.

## 3. Numerical example

Script: `addon07.py` in the session scratchpad. Parameters are requirement_game's v0 example: $\mu=k=1$, $\gamma=0.1$, $\pi=1$, $b=2$, $\beta=0.7$, $N=3$, $c=d=0$. Under the gate, $e_1=0.8$ and $C_1=0.76$. Check: the script reproduces requirement_game's $h^*$ row for $\lambda=1,.75,.5,.25,0$: 1.056, 0.583, 0.405, 0.311, 0.253.

**Table 1.** $\kappa\sim U[0,1]$.

| $D=R_1-P_1$ | $F(D)$ | $\lambda$ | $e_0$ | $h^*$ |
|---|---|---|---|---|
| −0.2 (developer exits) | 0 | 0 | 0 | 0.253 |
| 0 (front-loaded) | 0 | 0 | 0 | 0.253 |
| 0.05 | 0.05 | 0 | 0.0025 | 0.254 |
| 0.1 | 0.1 | 0.1 | 0.010 | 0.274 |
| 0.25 | 0.25 | 0.25 | 0.025 | 0.311 |
| 0.5 | 0.5 | 0.5 | 0.050 | 0.405 |
| 1.0 or more (annual, credible) | 1 | 1 | 0.100 | 1.056 |

With $\kappa\equiv0$, $h^*$ jumps at $D=\gamma$: $D=0.05$ gives $h^*=0.266$ ($e_0=0.05$, no correction), and $D=0.1$ gives $h^*=1.056$. The leverage needed for bite is only $\gamma$ per dB. In real deals, remaining abatements are millions per year and correction costs are of similar or smaller size [inference, no project-level abatement amounts in hand]. So bite is rarely the binding constraint; $\kappa$ and linkage are.

**Truncation** (general $X$, $X\sim U[0,2]$, package failed so $Z=X$, $\kappa=0$): $D=0.05,0.1,0.2$ correct 25%, 50% and 100% of shortfalls.

**Tables 2–3** (financing wedge $w$ per unit of $D$, $K=1$): $D^*=1$ for every $w\le2$ at $h=1$ and every $w\le0.6$ at $h=0.5$. $D^*$ drops to 0 at $w=2.5$ ($h=1$) and $w=1.5$ ($h=0.5$), with an interior $D^*=0.909$ at $h=0.5$, $w=1$.

## 4. Novelty verdict

- **Prop. 1.** Punishment bounded by the agent's remaining rent, and credible when withholding is costless to the principal. Nearest results:
  - Babich & Tang (2012, MSOM 14(2):301–314), deferred payment. Full text read for §§1, 4.1.
  - Levin (2003, AER, relational incentive contracts). From memory, unverified.
  - Taylor & Plambeck (2007, MS, repeated interaction and capacity investment). From memory, unverified.

  A referee would say: "this is a deferred-payment hostage with the agent's continuation value as the cap." **Standard.**
- **Corollary 1.** Dynamic participation constraints under one-sided limited commitment (Thomas & Worrall 1988, REStud; from memory, unverified). **Standard.** The clause-pattern reading (annual payments survive only with a larger annual abatement or court enforcement) is an application, not theory.
- **Exogenous vs endogenous enforceability.** Xu, Zhao & Petruzzi (2021, MSOM 23(1):170–190); full text read for the model section. Their enforceability $s$ is an exogenous, drug-specific withdrawal rate, and the user fee is an upfront payment unrelated to enforcement. Making $s$ depend on a fiscal design variable is a modest step beyond Xu et al. **Close to standard.**
- **Prop. 2.** "Stronger ex-post enforcement reduces the need for ex-ante control": Henry, Loseto & Ottaviani (2022, MS; abstract-level, via `lit/reports/13_…`). It also combines requirement_game Prop. 5.1 with Prop. 1 above. **Close to standard.** What may be specific: the instrument that delivers ex-post enforceability is the *abatement schedule* (annual, local, revocable), not a legal parameter. **Possibly new as an OR/OM application statement.** Not new theory.
- **Prop. 3.** Forbearance and soft budget constraints (Dewatripont & Maskin 1995, REStud). Enforcers' revenue motive (Garoupa & Klerman 2002, Am. Law Econ. Rev.). Both from memory, unverified. **Standard.**
- **What is left specific to data-center agreements:**
  1. Payments bundled with abatements, so the right statistic is net $D$, not $R$.
  2. Termination leaves the asset operating and taxable (`cedar_google-205`), so termination is a pure fiscal event for the county. In PPP or procurement models, termination ends the service.
  3. Harm obligations mostly sit outside the abatement default; Wallingford (unsigned) is the exception.

  These are design observations that sharpen requirement_game §5. They do not by themselves carry a paper.

## 5. What would change the verdict

- **Future phases as a two-sided hostage.** DeSoto can "refuse to approve any further IRB financing" (`desoto-109`), but must rebate other fees if it does (`desoto-014`). Cedar QTS isolates defaults by phase. With future phases, the bite becomes $D+R_F$ while credibility falls by the expected lost future tax base. Both scale with the remaining phases, so leverage could be non-monotone in project size. *Conjecture.* This is the one direction where a non-standard result might appear, and it is worth one derivation.
- **Evidence that $R_1<P_1$ in a live agreement.** That would contradict Corollary 1, meaning exit is not really at will or payments survive termination. No abatement amounts are in hand (phase-0 note, §6). This is the main empirical check.
- **$\kappa$ correlated with $\Theta$.** Fiscally dependent counties may also face higher political costs of confrontation. Then the tax base re-enters the fiscal channel. The clause data cannot rule this out, and no revocations are observed.
- **Strongest reason this could be wrong.** Revocation for noise requires noise obligations to be defaults under the abatement agreement. Outside Wallingford (unsigned), noise obligations seem to sit in zoning or proffers, where the remedy is regulatory. If so, the relevant channel is Prop. 3, not Prop. 1, and $\lambda$ is governed by legal constraints (vested rights, freeze clauses) that this model does not represent.
