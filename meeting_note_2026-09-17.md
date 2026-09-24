# Advisor Meeting Note — 2026-09-17

## Goals for this meeting

1. Report last week's task: decision variables identified from the real-world document.
2. Confirm the research question after a reframing.
3. Get three decisions that determine next week's work.

Not on the agenda: model details, numerical results, Fallah–Jordan extensions, DDID. Keep those as "held in reserve" if asked.

---

## Agenda

### 1. Decision variables from the real world (10 min)

Source: Lancaster, PA data-center CBA draft (Nov 2025), plus BPC and AAAS guidance, AEP Ohio tariff, Cuyahoga County recommendations. Full inventory in `cba_decision_variable_catalog_2026-09-15.md` (about 50 items).

**Every term a city can write does one of four jobs:**

| Term type | What it does | Lancaster example |
|---|---|---|
| Standard | Sets a limit on an outcome or an action | Noise not above pre-construction baseline; water ≤ 20,000 gal/day; 100% clean electricity |
| Payment in lieu | Prices a shortfall against the standard | 80% clean → $5M, 60% → $10M. Only clean energy has this |
| Verification | Says how the city finds out | One noise test at completion; retest on a complaint the city deems reasonable, capped at once per two years; annual clean-energy report |
| Consequence | Says what happens on failure | 30-day cure, then injunction. No fines. $30M letter of credit is the only money lever |

Plus governance: who decides how fund money is spent. A six-person committee with two developer seats.

**Developer actions split by observability:**

| Action | When | Reversible | City can see it |
|---|---|---|---|
| Sign or walk | Before | Yes | Yes |
| Build (cooling type, enclosures, SCR on generators) | Construction | No | Yes, once |
| Operate (generator test timing, maintenance, water use) | Every period | Yes | No, unless tested |
| Respond to notice (cure, pay, litigate) | After | Yes | Yes |

Visible actions are controlled by a standard alone. Hidden actions need standard plus verification plus consequence.

**Three facts about what the city can actually move:**
- Only clean energy allows paying instead of complying. Noise, water, air do not.
- Only noise and clean energy are verified. Everything else is self-reported or not reported.
- Electricity rates, air permits, sewer capacity, and residents' right to sue are outside the city's control.

### 2. Reframing the question (10 min)

**What happened this week.** After reading Fallah–Jordan (inspections as contract terms), I built an extension: third-party harm, injunction instead of fines, fairness across communities. It became a single-firm enforcement model with fairness attached at the end. That is not where we started.

**Where we started.** BPC, AAAS, and the news are about distribution. Benefits are spread: tax base, community fund, jobs. Harms are concentrated: noise and generator exhaust on adjacent streets, water on the local system, electricity prices on regional ratepayers. A CBA is the instrument that changes who gets what share.

**Proposed research question:**

> How should a city set the terms of a data-center CBA so that the net effect across affected groups is fair, given that the developer accepts only a bounded total burden and responds strategically to the terms?

**Model in four lines.**
- City allocates a limited concession budget across groups and harms.
- Each term has a price. Visible terms cost capital. Hidden-action terms cost capital plus the monitoring needed to make them bind.
- Fallah–Jordan and Harrington price the second kind. They are a subroutine, not the paper.
- Objective: fairness aggregator over group net benefits, with the efficiency version reported alongside. Lancaster is the case.

**Why this fits better.** The question does not depend on any single paper. The data-center specifics (geography of harm versus benefit) are the point. It is allocation with incentives, closer to fairness in OR than to contract theory.

### 3. Decisions needed (15 min)

**Q1. Fairness objective.** CVaR over group net benefits, max-min, Nash-type, or a formulation from your own work? This sets the model class.

**Q2. The developer.** Participation constraint only (accepts or rejects a bounded burden), or explicit bargaining over terms? The draft was negotiated, but one-sided design is cleaner and matches how BPC/AAAS advise cities.

**Q3. Scope.** One city, one agreement, or the multi-jurisdiction angle where cities compete on terms?

### 4. Possible questions from you, and my current answers

- *Is this already done?* Not checked yet for this framing. Prior check (Sept 9) covered inspection games and DDID, not fair allocation of CBA terms. That check is next week's first task.
- *Where is the OR?* An allocation program with a fairness objective, incentive-derived term prices, and a developer participation constraint. Simplest version is an LP that assumes all terms are credible. Adding hidden-action terms makes it non-convex; that is where the method contribution would be.
- *Where does Fallah–Jordan go?* Inside the price of a hidden-action term. Their compliance condition gives the monitoring rate a promise needs.
- *What about the clean-energy menu / noise toy from last week?* Both are finished sub-results. The noise toy found that campus-wide testing lets high-complaint areas protect low-complaint areas. That is one input to term pricing. Held in reserve.
- *Why not DDID?* Monitoring does reveal exposure, which is decision-dependent discovery, but adding it before the allocation structure is settled would bury the question in the method. Possible later extension.
- *What is the developer's reservation level?* Unknown. No number in the draft. Candidate sources: AEP Ohio minimum-demand charges, totals in other signed CBAs. This is the least-grounded parameter.

### 5. Proposed next week, if the question is confirmed

1. Literature check targeted at three "nearest competitors": CBA or exaction design as optimization; OR fairness with a strategic agent's participation constraint; environmental-justice compensation allocation. Plus Been (2010) §III.
2. Exposure table: group × harm/benefit, direction and concentration, with sources.
3. Term-price table: what each term costs the developer and the city to make it bind.
4. First formulation, two groups and two harms, LP version and incentive version.

---

## References

- Lancaster, PA. *Community Benefits Agreement Draft* (Nov 2025). `sources/Lancaster-CBA-Draft.pdf`.
- Bipartisan Policy Center. *Key Considerations for Data Center Development*. https://bipartisanpolicy.org/report/key-considerations-for-data-center-development/
- AAAS EPI Center. Data Centers resources. https://www.aaas.org/programs/epi-center/datacenters
- Fallah, A., Jordan, M. *Contract Design With Safety Inspections*. EC 2024. arXiv 2311.02537.
- Harrington, W. (1988). Enforcement leverage when penalties are restricted. *J. Public Economics* 37.
- Varas, Marinovic, Skrzypacz (2020). Random inspections and periodic reviews. *REStud* 87(6).
- Been, V. (2010). Community benefits agreements: a new local government tool or another variation on the exactions theme? *U. Chicago Law Review* 77.
- Besanko, D. (1987). Performance versus design standards in the regulation of pollution. *J. Public Economics* 34. [U: not yet read]

## Working files

- `cba_decision_variable_catalog_2026-09-15.md` — decision variable inventory
- `continuation_prompt_2026-09-16.md` — next-week execution plan, pending today's answers
- `email_to_advisor_2026-09-16.md` — same three questions in email form
