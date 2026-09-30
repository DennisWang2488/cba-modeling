# Literature search: categorized reading notes

Scope: the 15 papers in `lit-search/`, plus two papers from the original notes that were reviewed and set aside. Recaps are at the level of the existing notes; every item was checked against the PDF text. Bibliographic corrections relative to the earlier notes are flagged with "(corr.)".

Per-paper tags used below: *players*, *periods*, *friction* (what makes the problem nontrivial), *result type*, *validation*.

---

## Category A. Contract and incentive design between a principal and one or more agents

What these papers deliver: a characterization of the optimal contract (or a simple near-optimal one) on a stylized model, comparative statics on the contract levers, robustness extensions, and sometimes a case study. This is the core reference set for the CBA paper.

Sub-tags to track: static vs. dynamic; friction (moral hazard, adverse selection, parameter uncertainty, budget uncertainty); whether the paper argues for a *simple* contract form; whether monitoring is modeled.

### A1. Static, argues for a simple contract form

- **Yu and Kong (2020), Operations Research, RM and market analytics area, Robust Contract Designs: Linear Contracts and Moral Hazard.** Explains the prevalence of linear pay schemes by the principal's parameter uncertainty about the output distribution. **Useful for paper structure and result types; also the cleanest template for "robust IC as a convex program".**
    - Players: one principal, one agent (risk-neutral, limited liability; risk-averse in extensions). One period. Friction: hidden binary effort plus principal's ambiguity about output probabilities (ellipsoidal set). Principal maximizes worst-case profit subject to IC holding for every parameter in the set.
    - Results: the optimal robust contract is uniquely affine (no nonlinear contract is robust); commission rate increases with the uncertainty radius; worst-case profit falls linearly in the radius, giving a robustness vs. performance trade-off; with piecewise-linear concave agent utility the contract becomes piecewise linear with progressive rates. Simplicity is exact optimality here, not an approximation.
    - Method: robust max-min; infinitely many IC constraints collapse to one concave constraint via norm duality.
    - Validation: none (purely analytical). Structure: intro, literature, model, analysis (benchmark, robust, risk-averse), robustness checks, conclusion.
    - Note: a 2026 OR technical note (Yang and Xin) reports an error in this paper; check which result before citing.

- **Li, Ashlagi and Lo (2023, online 2022) (corr.: MS 69(12)), Management Science, Simple and Approximately Optimal Contracts for Payment for Ecosystem Services.** When do all-or-nothing conservation payments work, and can a linear per-unit payment do better? **Strong template: a public principal pays a private party for a commitment whose baseline is private; distribution-free simple contracts with constant-factor guarantees.**
    - Players: principal (program designer) and one landowner. One period. Friction: adverse selection on the landowner's baseline conservation (additionality); limited liability. Designer chooses a payment rule over observed conservation.
    - Results: second-best optimum is a menu of affine contracts (three type regions) that requires knowing the type distribution; conditional (all-or-nothing) contracts coincide with the optimum when the value-to-cost ratio is high but can recover 0% of optimal payoff in an intermediate regime; a linear contract with distribution-free price k/2 guarantees at least 1/2 of the optimal payoff for any type distribution; a conditional-linear contract weakly improves on it.
    - Method: closed-form screening (virtual values, ironing) and approximation bounds.
    - Validation: numerical study calibrated to 140 U.S. regions' land-use data; Brazil argued to sit in the regime where linear beats conditional. Structure: intro, model (with optimal contract), conditional contracts, linear contracts, numerical study, extensions, conclusion.
    - CBA mapping: lump-sum milestone payments vs. per-unit-of-benefit payments; the county cannot observe what the developer would have done anyway (local hiring, water recycling). Single agent, no monitoring, no heterogeneity across residents.

- **de Zegher, Iancu and Lee (2019) (corr.: M&SOM 21(2), not MS), Manufacturing & Service Operations Management, Designing Contracts and Sourcing Channels to Create Shared Value.** When must a buyer change its sourcing channel, its contract, or both to induce suppliers to adopt a costly practice whose benefit accrues downstream? Setting: Merino wool in Patagonia.
    - Players: one buyer (Stackelberg leader) and N farmers with fixed volumes. One period. Friction: in the commodity channel outputs are blended so individual contributions are unobservable (team moral hazard); in direct sourcing yield is observed but practice is not contracted directly. Outside option is explicit: the farmer always has the commodity contract. Buyer chooses channel and a nonnegative nondecreasing payment on yield.
    - Results: in the commodity channel adoption requires a farmer's share to exceed a threshold (no adoption with a fragmented base); a single "cost elasticity of process yield" ratio determines whether a linear payment on realized yield suffices (elasticity at least 1) or a convex bonus above a threshold is needed (elasticity below 1); a bonus contract creating shared value always exists, a linear premium only under a condition violated in the data.
    - Method: closed-form contract analysis; LP for two-piece linear parameters; stochastic orders.
    - Validation: case study with 63 farms' yield data (2011–2014) and industry cost data; projected 6.9% supply-chain profit gain. Structure: intro, literature, model, commodity channel, direct sourcing, puzzle revisited (estimation), conclusion.
    - CBA mapping: explicit outside option in the participation constraint; a one-parameter condition deciding linear vs. threshold/bonus; "governance and contract must be designed together". No monitoring cost, no third parties.

### A2. Dynamic, with monitoring as a design lever

- **Chen, Sun and Xiao (2020), Operations Research, Operations and supply chains area, Optimal Monitoring Schedule in Dynamic Contracts.** How should a principal jointly schedule payments and costly monitoring over time to keep an agent exerting effort that reduces the rate of adverse events? Setting: outsourced IT support. **Most directly usable paper on the monitoring dimension.**
    - Players: one principal, one agent, both risk-neutral, agent has limited liability. Continuous time, infinite horizon. Friction: dynamic moral hazard; effort is unobservable unless the principal pays a flow monitoring cost. State variable is the agent's promised utility.
    - Results: each unmonitored adverse event must cut promised utility by a fixed amount, so monitoring is mandatory below a threshold; with equal discount rates the optimal contract is a threshold policy (monitor iff promised utility is below the threshold; pay only at an upper bound); with a more patient principal the threshold rises above the IC minimum and the payment cap becomes endogenous; low monitoring cost leads to always-monitor. A simple cyclic "pay until first event, then monitor for a fixed time" schedule is analyzed and can be substantially suboptimal.
    - Method: stochastic optimal control on promised utility; delay differential equations; verification theorem; shooting algorithm.
    - Validation: illustrative numerics only; extensions in appendix (fixed monitoring start-up cost, imperfect monitoring, agent replacement). Structure: intro, model, equal discount rates, different discount rates, computation, simple cyclic schedule, conclusion.
    - CBA mapping: adverse events = CBA violations; limited liability = county cannot claw back beyond bond/escrow; monitoring should be triggered by a running performance statistic, not a fixed calendar. Single agent, no residents.

- **Tian, Astashkina and Duenyas (2025), Management Science, Behavioral economics and decision analysis area, Dynamic Contract Design in the Presence of Double Moral Hazard.** Principal contracts with an agent who can both shirk and divert cash from an unobservable channel; dynamic pricing and monitoring as remedies. Setting: franchise/service locations with online and offline channels. **Useful for result types; the monitoring section is the relevant part.**
    - Players: principal and agent, risk-neutral, common discount rate, agent has limited liability. Continuous time, infinite horizon, Poisson arrivals. Friction: hidden effort and hidden arrivals (two non-separable IC constraints). Designer commits to a payment process and a termination time; extensions add a two-point price control and full/partial monitoring at a flow cost.
    - Results: optimal contract tracks promised utility with a probation phase, termination at zero, and tenure above a threshold; three regimes depending on which moral hazard dominates. Prices are lowered in the observable channel after poor performance. Full monitoring is used only after promised utility hits zero (replaces termination); partial monitoring switches on below a threshold, so monitoring is back-loaded. Dynamic pricing beats monitoring iff monitoring cost exceeds a threshold.
    - Method: continuous-time optimal control with jumps; HJB; verification.
    - Validation: numerical study only (480-case grid; average 8% principal gain from pricing). Structure: intro, literature, baseline model, dynamic pricing, monitoring, comparison.
    - CBA mapping: monitoring contingent on a state summarizing past performance; comparing costly verification against environment-shaping levers (which commitments are self-verifying). Heavy machinery; equity absent.

### A3. Contract-lever analysis without a strategic agent

- **Guajardo, Rashidinejad, Romero and Zaman (2026), M&SOM, Operational innovation area, Managing Payment Flexibility in Rent-to-Own Contracts for Off-Grid Energy Products.** How should a rent-to-own firm set repayment frequency and grace period when consumers face income uncertainty and strategically bundle payments? **Useful for paper structure and lever-by-lever structural results; not an agency model.**
    - Players: firm (designer) and a consumer who is a dynamic optimizer, not a strategic agent. Discrete time, infinite horizon with ownership absorbing. Friction: consumer budget uncertainty and liquidity constraints; no information asymmetry.
    - Results: consumer's optimal policy is order-up-to in advance payments; bundling arises from budget uncertainty alone; firm profit and consumer time-to-ownership are perfectly aligned (no profit–access tension); time to ownership is nonmonotone in income uncertainty; monthly is best at low uncertainty, weekly at high, biweekly dominates in between; a moderate uniform grace period captures nearly all profit while raising ownership probability.
    - Method: stochastic DP with closed-form policy characterization; grace-period analysis numerical.
    - Validation: extensive numerical study calibrated to prior field data; five robustness extensions. Structure: intro, literature, model (setup, consumer problem, policy structure, alignment), managing flexibility (frequency, grace period), extensions, conclusion.
    - CBA mapping: the "alignment" theorem (designer's financial objective coincides with a social objective) is a good target result type; the finding that a coarse uniform term loses little versus customization is relevant if one CBA schedule must serve heterogeneous parties.

- **Wang, Fan, Liang, de Vries and Van Wassenhove (2019), POM, Augmenting Fixed Framework Agreements in Humanitarian Logistics with a Bonus Contract.** Can a per-item bonus layered on a fixed framework agreement induce a private supplier to fast-deliver relief items? Setting: Chinese county authorities and local suppliers. **Closest institutional analog (local government contracting a private firm on behalf of residents); simple model, so a design-pattern and structure reference rather than a technical foundation.**
    - Players: local authority (maximizes suffering averted) and one supplier (profit). One period, two delivery speeds, one item, one destination. Friction: the fixed agreement gives no incentive to bear the fast-delivery cost; supplier costs acknowledged as private but not modeled as adverse selection. Authority chooses a per-unit bonus; supplier chooses the fast-delivered fraction.
    - Results: supplier's response is newsvendor-like in the bonus; any bonus in an interval is cost-effective regardless of supplier response because cost and effectiveness are both linear in the response; optimal bonus is the smaller of two thresholds under constrained effectiveness maximization; bonus should be set post-disaster. Equity discussed qualitatively (parity/proportionality/priority), not modeled.
    - Method: closed-form algebra; grid search.
    - Validation: case study with real FFA terms from Ya'an (2013 earthquake), supplier costs, and a survey-estimated deprivation level function; the efficiency-maximizing bonus captures ~90% of the effectiveness gain. Structure: intro, literature, performance measurement model, FFA and bonus contract (incl. equity subsection), case study, conclusions.
    - CBA mapping: non-monetary welfare metric converted to a monetary bonus ceiling via a cost-effectiveness threshold; "a mechanism to check delivery" listed as an implementability condition.

---

## Category B. Optimization-based planning for infrastructure and public services, including equity–efficiency trade-offs

What these papers deliver: a formulation of a real planning problem for a single public decision maker, a tractable solution approach (reformulation, decomposition, approximate DP, greedy), and a real-data case study. Structural results, where present, serve the algorithm or characterize a trade-off (price of fairness) rather than a contract. None has a counterparty with an outside option.

Sub-tags: whether structural policy results are proved; whether equity across groups is modeled and with which measure; deterministic vs. stochastic vs. robust.

- **Adams, Boutilier, Deo and Mintz (2026), Operations Research, Societal impact area, Planning a Community Approach to Diabetes Care in Low- and Middle-Income Countries Using Optimization.** Allocate community health worker visits across patients, anticipating patients' own enroll/drop-out decisions, under a visit capacity. **Best template in the set for the arc model → structural results → relaxation-based algorithm → real-data case; also the only planning paper with an explicit leader–follower participation decision.**
    - Model: finite-horizon DP (60 months); provider chooses visits; patient is a myopic follower who enrolls iff a closed-form benefit is nonnegative (an outside-option style participation constraint). Patient parameters estimated by MLE (MILP, with consistency result). Equity: not modeled; appears only as an ex-post remark that some heuristics spread visits more evenly at a cost in aggregate outcome.
    - Results: single-patient: monotone value function, necessary and sufficient conditions for optimal visits, closed-form minimal-visit policy. Multipatient: Lagrangian relaxation gives a dual index policy with a gap bound independent of population size (asymptotically optimal); Whittle-type index is indexable; practical filter-then-tiebreak heuristics.
    - Validation: real longitudinal data (378 patients, Hyderabad) plus synthetic cohorts and partial-information experiments; 9.4% improvement over best baseline at 40% capacity. Structure: intro, literature, study context, patient model, provider problem (single, multi), numerical experiments, conclusion.

- **Baghersad, Zobel, Farahani and Behara (2025) (corr.: POM 34(4), DEI special issue), Trade-offs Between Equity and Efficiency in Prioritizing Critical Infrastructure Investments: A Case of Stormwater Management Systems.** Choose stormwater projects across neighborhoods under a budget, balancing efficiency, horizontal equity, and vertical equity, under deep uncertainty about sea-level rise (Miami). **Best template in the set for handling unequal exposure across resident groups.**
    - Model: static multiple-choice knapsack; one improvement level per service area. Horizontal equity via α-fair welfare (α→∞ is max-min); vertical equity via SVI-weighted min-max deviation from an ideal service level; combined model HV-FAIR(α,β) nests utilitarian, α-fair, and max-min. Three "price of" metrics: price of fairness, price of efficiency-and-vertical-equity (loss in horizontal equity), and the converse. Deep uncertainty via min-max regret over SLR scenarios without probabilities.
    - Results: greedy algorithm is optimal for the max-min and combined models; α-fair objective is submodular; optimal max regret is non-monotone in budget; in the case, a combined model has ~2% price of fairness with near-zero equity losses; a small vertical-equity weight sharply cuts both the price of fairness and the horizontal-equity loss; regret model preferred when SLR probability exceeds ~13–16%; practical calibration via earmarking (Justice40-style).
    - Validation: real Miami master plan data (78 service areas, SVI, two SLR scenarios; data shared) plus 800 random instances. Structure: intro, background (equity concepts, deep uncertainty), problem context, equity-based models (deterministic; regret), case study, managerial insights, conclusion.
    - CBA mapping: the horizontal/vertical split and the three price metrics could directly define how CBA benefits are distributed across differently exposed neighborhoods. Light theory; no counterparty.

- **He, Ke, Mao, Qi and Zhang (corr.: the PDF in the folder is the SSRN working-paper version with no journal printed; earlier notes list M&SOM 2024), From Curtailed Renewable Energy to Green Hydrogen: Infrastructure Planning for Hydrogen Fuel-Cell Vehicles.** A social planner jointly sites hydrogen refueling stations, plants, and grid upgrades to reach a target adoption level at minimum cost using curtailed hydropower (Sichuan).
    - Model: single-period MIP in exposition (seasonal multi-period in case study); drivers' route/mode choice is a lower-level integer program (bilevel); adoption modeled as a distributionally robust satisficing constraint under mean/covariance ambiguity. Equity: not modeled.
    - Results: exact second-order-cone reformulation of the worst-case adoption equality constraint; lower-level IP replaced by LP-duality optimality conditions with big-M; the whole bilevel problem becomes a MISOCP solved in under five minutes. Case findings on how the siting pattern flips with the adoption target and on the HFV vs. EV frontier.
    - Validation: real data for 21 Sichuan cities and the 500 kV grid. Structure: intro, literature, network design model, case study, conclusion; appendices.
    - CBA mapping: weak; the transferable idea is encoding a private party's participation as a satisficing decision under moment ambiguity with an exact tractable reformulation (a possible robust encoding of the developer's outside option). No structural results, so a weaker structure template than Adams et al.

- **Jenkins, Mahdavi Pajouh, Kirshen and Eftekhar (2024), POM 33(1), Which Is More Rewarding in Managing Sea-Level Rise and Hurricane Storm Surge Flooding: Mitigation or Response?** Should a coastal city invest over decades in land elevation versus do nothing, under uncertain sea-level rise and storm surge (Boston).
    - Model: multistage stochastic MIP with recourse over five decadal periods; grid-level elevation decisions under a per-period budget; flood propagation over an at-risk network; known transition probabilities for sea-level states. Equity: not modeled (future work).
    - Results: decision version is NP-complete (knapsack reduction); optimal mitigation cuts total cost up to 92% versus do-nothing; some grids are never cost-effective to protect; discount rate is the most sensitive parameter; early spending reduces later needs.
    - Validation: open-source Boston data plus 50 random networks; solved per sample path and per scenario with Gurobi. Structure: intro, literature, model/complexity/solution, case study, discussion.
    - CBA mapping: weak; single public decision maker with no counterparty. Mostly formulation plus computation, so not a structure template either. Candidate for the "set aside" list unless the flood-risk context is needed.

---

## Category C. Behavioral and experimental studies of contract choice

What these papers deliver: a stylized model that generates a contract menu, then a lab experiment (or a theory-plus-experiment pair) that tests which contracts people choose and how they perform. Directly relevant to the planned human-subject component.

- **Kagan, Leider and Lovejoy (2020) (corr.: 2020, not 2019), Management Science, Equity Contracts and Incentive Design in Start-Up Teams.** Does the form of the equity split and the timing of contracting raise founder effort and venture value? **Directly usable template for a CBA-choice experiment.**
    - Stylized model: two symmetric partners, two stages; each splits an effort endowment between the venture and a certain private outside option; contributions are noisy public signals of private effort; venture value is multiplicative across stages. Four archetypes: equal split, threshold vesting, differential vesting, proportional. Equilibrium predicts full effort in stage 1 under every contract.
    - Design: archetypes generated bottom-up in a free-form paper pilot, then rigidified into a four-item menu. Treatments: imposed equal, imposed proportional (to separate incentive from selection), up-front choice, opt-out, delayed choice (after stage 1), and claim (contributions unobservable). 354 students, 2,462 team-round observations; post-experiment measures of risk aversion, social value orientation, betrayal aversion.
    - Findings: with up-front choice, effort is far higher under every non-equal contract (proportional +28–37 pp); more than 70% of the equal/proportional gap is selection rather than incentive strength; three behavioral types emerge (low contributors prefer equal and show high betrayal aversion; conditional contributors prefer vesting; high contributors prefer proportional); delayed contracting cuts the gap by ~60%; non-contractible contributions compress it by ~70% but lower pooled effort.
    - Structure: intro, literature, stylized model, contract performance, behavioral types, alternative regimes, conclusion.
    - CBA mapping: pilot-then-menu generation; pairing endogenous-choice with imposed treatments; measuring betrayal aversion, since fear of counterparty non-performance (not payoff) drives preference for the "safe" flat contract, a plausible analog to residents preferring fixed up-front payments over performance-contingent benefits.

- **Zhang, Donohue and Cui (2016), Management Science, Contract Preferences and Performance for the Loss-Averse Supplier: Buyback vs. Revenue Sharing.** Since buyback and revenue-sharing are theoretically equivalent, does a loss-averse supplier prefer one and set parameters differently, with profit consequences?
    - Model: supplier designs, retailer is an automated profit maximizer with a reservation profit; single period; uncertain demand. Friction is behavioral (loss aversion applied to changes in current wealth), not informational; the two contracts differ in the sequence of sure vs. uncertain gains and losses.
    - Results: a loss-averse supplier prefers buyback below a critical-ratio threshold and revenue sharing above it; loss aversion lowers both buyback parameters and raises the revenue-sharing wholesale price; for sufficiently loss-averse suppliers revenue sharing yields strictly higher expected profit.
    - Validation: two lab studies at Minnesota (choice between equivalent contracts, n≈193 with replication; parameter setting, n=96), loss aversion elicited per subject; vignette survey as robustness. Structure: intro, literature, model, study 1 (theory, design, results, robustness), study 2 (same), discussion.
    - CBA mapping: weak to moderate; the transferable idea is that payoff-equivalent framings (up-front fund with clawbacks vs. back-loaded benefit sharing) are not equivalent to loss-averse parties, and the direction of preference depends on an environment parameter. Otherwise no mapping.

---

## Category D. Surveys and domain-context references

Supply modeling inputs and gap statements, not result templates.

- **Ferris and Philpott (2025), INFORMS Journal on Optimization, Optimizing Green Energy Systems.** A catalog of optimization and equilibrium formulations across scales and timescales for the energy transition.
    - Sections: 2 examples (household planning; aggregators/microgrids incl. prosumer–aggregator two-part contracts; distribution architecture; forecasting; operations; emissions trading; storage; transmission incl. principal–agent models; land/resource trade-offs; engineering models incl. bilevel EV-charging siting); 3 risk (short-term instruments; long-term risked equilibrium; resilient design; capacity markets incl. interconnection queues); appendices on complementarity/bilevel/MPEC and the principal–agent problem with a participation constraint.
    - Relevant passages: aggregators "handle construction delays and local and municipal permitting" (2.2); data centers as demand growth and behind-the-meter capacity expansion backed by data-center demand (2.4, 3.4); interconnection queues (3.4). No formal model of a party reneging on a commitment; social/political factors explicitly out of scope; nothing on host communities or benefit-sharing.
    - Note: the earlier suggestion that Section 3 covers commitment-adherence uncertainty is only partly borne out; Section 3 covers financial risk instruments and capacity commitments, not counterparty performance risk.

- **Parker, Tan and Kazan (2019), POM, Electric Power Industry: Operational and Public Policy Challenges and Opportunities.** Structured review of ~500 OR/MS papers (1998–2018) on the power industry, clustered by managerial issue with open-question tables.
    - Sections: markets (capacity markets, missing money, interruptible contracts, tariffs, net metering); renewable integration (siting of wind/solar farms, support schemes, commitments by intermittent producers); risk management; climate policy; storage; hydropower (multi-stakeholder incentives); transportation electrification (aggregator contracts, leader–follower subsidy design); natural gas (firm vs. interruptible pipeline contracts).
    - Relevant passages: forward commitments with breach penalties (Kim and Powell 2011, in 3.6); policy-maker-as-leader subsidy models (Cohen et al. 2015, in 3.8); open question on reconciling stakeholders in hydropower incentives (3.7). No mention of data centers, large-load customers, community opposition, or benefit agreements.
    - Use: a citable gap statement (host-community siting conflict and large loads absent from the mapped frontier as of 2018) plus precedent formulations for regulator–developer incentive design.

---

## Reviewed and set aside

- **McGahan and Pongeluppe (2023), Management Science, There Is No Planet B: Aligning Stakeholder Interests to Preserve the Amazon Rainforest.** Empirical; not directly relevant. (Not in the folder.)
- **McLennan-Smith et al. (2021), Operations Research, A Mathematical Model of Humanitarian Aid Agencies in Attritional Conflict Environments.** Simulation/system dynamics in a warfare setting; not directly relevant. (Not in the folder.)
- Candidate for this list from the folder: **Jenkins et al. (2024)** (see Category B), unless the flood-risk context is needed.

---

## Cross-cutting observations

1. **Stylization range accepted at target journals.** Every Category A paper has one principal and one agent (de Zegher has N agents but with a symmetric structure). Periods: one (Yu–Kong, Li, de Zegher, Wang, Zhang), or infinite-horizon continuous time (Chen, Tian), or infinite-horizon discrete DP (Guajardo). No paper in the set has two-to-four discrete stages, which is the natural CBA structure (design, build, operate). Kagan et al. is the only two-stage model and it is a lab game.
2. **Where monitoring appears.** Only Chen et al. and Tian et al. model monitoring, both as a flow cost in continuous time, both with the result that monitoring is triggered by poor past performance rather than scheduled. A discrete-stage version of this result would be new relative to this set.
3. **Where the outside option appears.** Explicitly in de Zegher (commodity contract), Adams (patient enrollment benefit), Kagan (private task), Tian (quit option, extension); implicitly as an IR constraint elsewhere. No paper has the principal's counterparty choosing among competing principals (developer choosing among counties).
4. **Where equity across groups appears.** Only Baghersad et al. model it formally. Wang et al. discuss it qualitatively; Adams et al. observe it ex post. So the equity component of the CBA paper would draw on Baghersad's measures and on the fairness-in-OR literature outside this set.
5. **Simple vs. optimal.** Yu–Kong (simplicity is exactly optimal under robustness), Li et al. (simple contracts with a 1/2 guarantee), de Zegher (linear vs. bonus decided by one ratio), Guajardo (uniform term loses little), Wang (single bonus rather than renegotiation). This is a well-established result type at MS/OR/M&SOM and a natural target for the CBA model: a fixed-plus-contingent structure that is approximately optimal without the county knowing the developer's type distribution.
6. **Validation patterns.** Real-data case study: Li, de Zegher, Wang, Adams, Baghersad, He, Jenkins. Numerical study only: Tian, Guajardo, Chen. None: Yu–Kong. Lab experiment: Kagan, Zhang. A CBA paper with a calibrated numerical study plus a human-subject component would sit between Wang/Li (case) and Kagan (experiment).
