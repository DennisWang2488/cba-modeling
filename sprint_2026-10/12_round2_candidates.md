# 12 Round-2 candidates (lead, from the blind reading)

Date: 2026-10-19. Input for Agents 2 and 3, round 2.

**Provenance.** Per `06`, these candidates are derived from `10_blind_reading.md`: an agent with no prior context read Cedar QTS, DeSoto and Frederick from an isolated copy. They are cross-checked against `09_claude_reading.md` (lead, primed) and `01` (ledger). The user did not read the documents. The candidates are therefore agent-derived; Agent 4 must be told.

**Rule (06):** a candidate is "interesting" only if it passes all five hard gates in the sprint brief. This is the last loop. After this round, whatever the result, the sprint goes to Agent 4 and integration.

**Status facts every agent must use.**
- Frederick is a proposal, rejected by the County Executive on 2026-09-14, 13 days after the petition. News reports say the rejection objected in part to the shield from future local laws. The developer has sued [V-web, news; see 06]. FAS's "executed" label predates the rejection.
- Cedar QTS and DeSoto are approved. DeSoto is redacted.
- The sample is small and mostly drafts. Use it for motivation and scenarios, never for prevalence.

---

## R2-1. Pricing the local government's own future change of mind when the developer holds staged options

**Blind reading's research question (10 §3):** "how do these agreements price a local government's own future change of mind when the developer holds a staged option to build? Decision maker: the governing body at signing."

**Motivating clauses** (re-check each at its line):
- **Frederick (rejected):**
  - recital 12 and 9.1C: about $100M "in exchange for the County's commitment to i) refrain from changing the County Zoning Laws" (`frederick_cba_fas.txt:89-98, 1162-1166`);
  - 9.4: a moratorium of more than 90 days in aggregate means "a return of all funding" (`:1214-1215`);
  - 8.2: damages equal to "the reduction in the market value of the Property" (`:1045-1063`);
  - 7.4: vested-rights claims held in reserve (`:1005-1027`).
- **DeSoto (approved):**
  - 5.9: later rules do not apply, but "the Developer may, in its sole discretion" opt in to them (`desoto.txt:393-411`). This is a one-sided option, **new in 10**;
  - 3.2(b): if a future council refuses a bond series, the city must rebate other charges;
  - termination by the developer "at any time" (`:805-806`).
- **Cedar QTS (approved):**
  - phases 3–7 are optional;
  - the developer chooses when the TIF base is fixed and the 20-year clock starts (`cedar_qts_full.txt`, 10 row 8);
  - per-phase cap $6M against an aggregate cap of $18M, so phases 4–7 pay no community money (10 row 12);
  - non-appropriation lets the developer withhold its payment (6.8(d)).

**How this differs from round 1 (D1 / C3).** Round 1 modelled a county selling freezes to a *sequence of parks*, ahead of its own rule. Here the object is *one* deal, in which both sides hold options:
- the government's option is to change rules or not appropriate, and it is priced: refund, market-value damages, rebate offsets;
- the developer's options are to build phases, choose the start of the clock, opt in to new rules, or exit.

The question is how the contract allocates and prices these options, and whether a council at signing should accept the terms.

**Closest prior art to check before anything else:**
- **stabilization clauses** in host-state investment contracts (international investment law and economics);
- regulatory takings and compensation (Blume–Rubinfeld–Shapiro 1984; Kaplow 1986);
- real options under regulatory risk;
- hold-up and incomplete contracts.

[H] This candidate is likely standard unless the two-sided option structure yields something the stabilization-clause literature does not have.

**Known weakness:** Frederick is the only document that prices the government's option explicitly, and it was rejected.

---

## R2-2. Promising what one does not control: who bears the risk of a third party's action

**New in 10, not in the round-1 candidates.** In all three documents the local government guarantees something that depends on an outside body:

- **DeSoto (approved).** The city grants "first priority classification" in a water shortage, behind only residential (indoor), public and health-care users (`desoto.txt:1816-1826`), and must begin repairs "within four (4) hours" of an interruption (`:1836-1837`). Yet "the City's commitment to provide water service beyond Phase I is therefore contingent on DWR approval of water rights" (`:1743-1747`).
- **Frederick (rejected).** "The failure of the State of Maryland to approve the removal ... on or before January 31, 2027 shall constitute a de facto moratorium" (`frederick_cba_fas.txt:392-394`). The county is in breach if the State does not act. In addition, the relinquished potable allocation "reverts to Owner" if the reclaimed system fails (`:887-888`). Contrast: under state low-flow rules, Frederick does not guarantee supply (09 F7).
- **Cedar QTS (approved).** A utility's failure to deliver power counts as an unavoidable delay that excuses the developer (10 row 6).

**Decision.** At signing, the local government decides how much to guarantee about resources and approvals controlled by others: the state water agency, the State legislature, the electric utility. It also decides who bears the risk if they fail, and in what form (priority, response time, breach, excuse).

**Why it might be OR/OM.** This is risk allocation in a supply contract under an uncertain upstream supply, with priority service as one instrument (D4 overlaps). [H] Supply-uncertainty contracting and priority service (Chao–Wilson 1987) are standard. The question is whether the "guarantee what you don't control" structure adds anything.

**Known weaknesses:**
- DeSoto is one approved document, and no shortage has been declared.
- Frederick is rejected.
- The water quantities in DeSoto are redacted.

---

## R2-3. Construction-period harm: KILLED (not used)

`11_construction_harm.md`, verdict KILL. Construction hours are set by general ordinance in Loudoun (§654.02(d)(7)), De Soto (§8-603(c)) and Chandler (§11-10.2), and by state rule in Maryland (COMAR 26.02.03.02). None of the 36 agreements waives or modifies these, so an hour cap is not a contract decision (gate 5). The model reduces to Kelley's (1961) time–cost trade-off plus a Pigouvian term. Round 2 has two candidates.
