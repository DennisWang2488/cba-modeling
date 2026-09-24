# Continuation prompt: fair design of data-center community benefit agreements

Paste everything below this line into a new session.

---

## The question

How should a city set the terms of a data-center community benefit agreement (CBA) so that the net effect across affected groups is fair, given that the developer will only accept a bounded total burden and will respond strategically to whatever is written?

This is an allocation problem: a limited concession budget is split across groups and harms, under a fairness objective and a developer participation constraint. It is not an inspection game. Inspection and enforcement models enter only as the cost of making a promise real.

## Context

Working directory: `E:\DDid`. Read these first, in this order:
1. `cba_decision_variable_catalog_2026-09-15.md` — inventory of contract terms, developer actions, affected groups. This is the choice set.
2. `sources/Lancaster-CBA-Draft.txt` §3, §5.2, Art. 8, Art. 9 — the case document.
3. `research_direction_evaluation_2026-09-09.md` sections 1 (Topic B), 4, 5 and the 2026-09-10 revision — prior literature check, do not repeat what it settled.
4. `toy_model/noise_toy_model_note_2026-09-15.md` — a finished sub-result on inspection scope; it becomes an input to the pricing of enforceable terms, not the paper.

Motivation sources: Bipartisan Policy Center, *Key Considerations for Data Center Development*; AAAS EPI Center data-center resources. Both advise local governments on what to ask for. Our paper answers: ask for what, for whom, and how much.

Structure of the problem, fixed for this session:
- **Groups** g: adjacent residential, adjacent park/school, rest of city, regional ratepayers, local workers. Each has an exposure vector to harms (noise, generator emissions, water, electricity price) and a share of benefits (fund spending, jobs, tax base).
- **Terms** the city writes: standards s (per harm, per group where the draft differentiates), fund payments and their allocation across groups, monitoring allocation and scope, payment-in-lieu menus where allowed.
- **Developer**: accepts if total burden ≤ its reservation level; then chooses visible capital and hidden operating effort in response to terms.
- **Price of a term**: a visible term costs its capital cost. A term on a hidden action costs capital plus the monitoring needed to make it bind. The latter comes from an inspection model (Fallah & Jordan 2024, arXiv 2311.02537; Harrington 1988) used as a subroutine.
- **Objective**: a fairness aggregator over group net benefits (CVaR, max-min, or Nash-type). Efficiency version reported alongside.

Out of scope this session: siting, utility tariff design, the clean-energy screening model (parked), decision-dependent information discovery as a framework. Do not extend the model beyond what is listed.

Labeling: [S] source-supported, [M] derived, [C] conjecture, [U] unresolved. Recalled-from-memory citations are [U] until fetched.

## Task

Produce a one-week plan, then execute the deliverables below with subagents. Do not write the paper. Do not add model features not listed above.

## Subagents

Agents 1, 2, 3 run in parallel. Agent 4 starts when all three return. Agent 5 starts after Agent 4.

### Agent 1: absorption-check (general-purpose, read-only, web search)
Find papers that already pose or solve the question. Search: "community benefit agreement optimization", "fair allocation with incentive compatibility", "fair division with participation constraint", "exactions optimal design", "in-lieu fee menu design", "environmental justice regulatory design optimization", "siting compensation multiple communities mechanism", "host community agreement design", "Nash bargaining environmental justice compensation", "distributive justice contract design regulator". Also check OR-fairness surveys for allocation-with-strategic-agent results. Deliver `notes/absorption_check.md`: per paper, one line on what it does, one line on whether it absorbs our question. Rank the three closest and state which part of our question is most at risk.

### Agent 2: harm-benefit-map (general-purpose, read-only, web search)
Build the group × harm/benefit exposure table for a data center, with sources. Rows: the five groups above. Columns: noise, generator emissions, water, electricity price, fund spending, jobs, tax base. Each cell: direction, rough magnitude or "unknown", source (BPC, AAAS, Lancaster draft, AEP Ohio tariff filings, any peer-reviewed estimate). Deliver `notes/harm_benefit_map.md`. Flag cells where exposure is concentrated versus spread; that asymmetry is the reason the problem is a fairness problem. Mark unsourced cells [U].

### Agent 3: term-pricing (general-purpose, read-only)
For each term class in the catalog, state what it costs the developer and what it costs the city to make it bind. Visible terms: capital cost only. Hidden-action terms: capital plus the monitoring rate needed for compliance, taken from the Fallah–Jordan compliance condition (cite the equation) and Harrington. Payment terms: face value times fund multiplier. Deliver `notes/term_prices.md` as a table: term, who bears the cost, cost to developer, cost to city, verifiability, and which groups it protects. This table is the input to the allocation model.

### Agent 4: model-writer (general-purpose, writes files)
Input: outputs of Agents 1–3. Deliver `model/fair_cba_v1.md`, at most three pages:
- Sets: groups g, harms h, terms k. Data: exposure e_{gh}, term effect on harm a_{kh}, term prices from Agent 3, benefit shares b_{gk}.
- Decision: term levels x_k, fund allocation y_g, monitoring allocation m_k.
- Developer constraint: total burden ≤ reservation. Developer response: hidden effort as a function of m_k (from Agent 3).
- Objective: fairness aggregator over group net benefit; efficiency variant.
- State the simplest version that is a tractable program (LP or convex if possible), and the smallest change that makes it not (integer scope choice, non-convex effort response). Say which one the paper should start with.
- List three candidate results, each in one sentence, that this model could deliver and that no paper in Agent 1's list delivers.
Do not calibrate. Do not add stages beyond design → accept → respond.

### Agent 5: numeric-sketch (general-purpose, runs Python)
Input: `model/fair_cba_v1.md`, `notes/harm_benefit_map.md`, `notes/term_prices.md`. Write `toy_model/fair_cba_toy.py` with the five groups and the Lancaster terms at rough parameters. Solve the efficiency version and the fairness version. Deliver `toy_model/fair_cba_output.txt` and `toy_model/fair_cba_note.md`: where the two allocations differ, which group gains under fairness, which term is the swing variable, and whether the draft's actual terms are closer to one or the other. All numbers [C].

## Main agent responsibilities
- After Agents 1–3: five-line verdict on whether the question is open and whether the term-price table is complete enough to build on.
- After Agent 5: write `status_2026-09-XX.md` with the one-sentence claim, what is a model result and what is numerical only, three risks, and one question for the advisor.
- Do not write introduction or literature review.
- If Agent 1 finds the question already solved, stop and report; do not pivot within the session.

## Output checklist
- [ ] notes/absorption_check.md
- [ ] notes/harm_benefit_map.md
- [ ] notes/term_prices.md
- [ ] model/fair_cba_v1.md
- [ ] toy_model/fair_cba_toy.py, fair_cba_output.txt, fair_cba_note.md
- [ ] status_2026-09-XX.md
