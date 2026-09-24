# Data-center CBA design: research log

Last updated 23 September 2026. This is the detail behind the email. Read the first two sections; the rest is reference.

## What the project is

A city decides the terms of a data-center community benefits agreement (CBA). We want a model that tells the city which terms to set and at what level. The model has to be built on what real agreements contain, so we are first reading the real agreements and turning their terms into data.

Four steps, in order:

1. Collect every public US data-center agreement from 2024 to 2026.
2. Turn each agreement into a table of statements ("who must do what, when, and what happens if not").
3. Read the city's decision variables off that table.
4. Build the model: a small one we can solve by hand first, then a fuller one, and fairness last.

Steps 2 and 3 are done in draft; the small model of step 4 is written up with proofs.

## What we have done

**Step 1, collect.** 39 documents registered. 12 are agreements with real community terms, 6 are development agreements with some, 6 are tax-only, 5 are government guidance, 10 are leads we could not fully verify. We have the full text of 26, four of them by OCR of scanned copies. An independent index (FAS, September 2026) found 10 executed CBAs nationally; we have 9 of them. A final sweep of June to September 2026 found no new agreement with a public text. We closed the corpus on 22 September; anything later goes in an addendum. What is missing is mostly under NDA.

**Step 2, turn agreements into data.** We wrote a coding scheme, tested it on 4 agreements, fixed it, and then ran it on all 20 readable documents (Lancaster, Liberty, Cedar Rapids Google and QTS, Hermantown, St. Louis, Frederick, Pima County, De Soto, Chandler, Middlesex, DeForest, Warrenton, Loudoun, Festus, Piqua, Beaver Dam, DeKalb, Port Washington, and the community-benefit sections of the St. Louis TIF ordinance). Each document is split into one-obligation statements; each statement is a verbatim quote plus about 30 fields (who, must or may, what, trigger, amount, deadline, how it is checked, what happens on breach, which of five kinds of term it is). Result: 2,450 statements. A cleaning pass then normalised units, party names and amounts, logging every change; no quote was edited. A program confirmed every quote exists in the source, and a per-document ledger confirmed every paragraph was either coded or deliberately skipped. Long documents were split between two coders and joined afterwards.

What we are not claiming: the coding was done by one coder (a language model following the scheme). Until two people code a sample and we report agreement, the counts are observations, not statistics.

**Step 2b, check the categories against the literature.** Every term in these agreements does one of five jobs. We did not invent the list; it comes from three literatures.

| Kind of term | Plain meaning | Where the idea comes from |
|---|---|---|
| Standard | What the developer must achieve (a cap, a technology, a deadline) | Weitzman 1974 on quantity instruments; Ostrom's "choice rules" |
| Payment | Money the developer pays, either as a fund or instead of meeting a standard | Roberts and Spence 1976: a fixed penalty on top of a cap is a price; Shavell 1980 on pre-priced breach |
| Verification | How anyone finds out whether the standard is met | Becker 1968 and Harrington 1988: detection is a separate lever from the penalty |
| Consequence | What happens after a verified breach | Crawford and Ostrom 1995: the "or else" is what makes a rule a rule |
| Governance and scope | Who decides, who is covered, definitions, term | Ostrom's position, boundary and scope rules |

On the 2,450 statements: 444 standards, 473 payments, 316 verification, 344 consequences, 873 governance and scope. (Before 23 September the counts were 429, 518, 313, 340 and 850; the change comes from the in-lieu audit below.)

**Step 2c, two label fixes (23 September).**

- *Who controls each number.* We rewrote the rule. It now asks one question: who can change this number in the next contract? Answers: negotiated (both sides must agree), city (its own code, or a choice the agreement leaves to the city), developer (a choice left to the developer), or fixed by law, a regulator or a utility. Result: 2,086 negotiated, 103 city, 84 developer, 177 fixed. The old rule tagged any developer duty as "city", which overstated the city's control.
- *Paying instead of meeting a standard.* The old rule tagged 52 statements as "in lieu". We read each one. Only 3 are money paid instead of meeting a standard: Lancaster's 80% and 60% clean-energy options, and a Frederick clause where the owner pays the County's estimated right-of-way and public infrastructure cost instead of building it. The other 49 were alternative routes with no money (for example, De Soto's option to use an existing water system) or payments that replace another payment. None of the 12 De Soto statements was a real in-lieu payment. Three links between statements were also wrong and are fixed.
- *Lancaster's menu.* The short version "100% clean, or 80% plus $5M, or 60% plus $10M" is right for the LPW campus only. For LPE the amounts are $2.5M and $5M. Whether the LPE amount is per building or per campus is not settled by the text. Details: `lancaster_menu_reconciliation_2026-09-23.md`.

Every change is logged in the change log; no quote was edited; the quote check still passes on all 20 documents.

**Step 3, the city's choices (done in draft).** From the statements we listed 24 candidate decision variables: six kinds of standard (water, noise, cooling, clean energy, generators, buffers), community payments, who splits the money, in-lieu prices, jobs, project size, tax breaks, fees, payment triggers, security, reports, inspections, cure periods, penalties, termination, term and assignment. For each we record the documents, typical values, who controls it, the linked verification and consequence statements, and its symbol in the model. The six standards become the model's one mitigation level; community payments become its transfers; everything else is marked "not in the small model yet". The list comes from keyword rules over the coded statements, so treat the counts as a map, not a measurement.

**Step 4, the small model (written up, no fairness).** A city picks one mitigation level and a set of cash transfers under a total budget. The result is the textbook one: the mitigation level should be set where its marginal cost equals the total marginal benefit across residents, and the transfers just move money around without changing that level. The note (`stylized_model_v1.md`) states ten assumptions, proves both results, and maps each of the 24 variables to a model symbol. We also checked an earlier note on what happens when each group is guaranteed not to lose; that stays set aside.

## What we saw in the agreements

These are observations, not statistics; one coder, no agreement check yet.

- Verification is silent in 91 percent of statements. Most promises have no stated way of being checked.
- Documents called "community benefits agreements" are short and mostly payments; development agreements are long and mostly fiscal and procedural. Piqua, Beaver Dam and Port Washington contain no community investment at all; the St. Louis TIF ordinance contains no benefits agreement, only workforce clauses.
- Consequences range widely. Pima County's agreement says no damages and no court enforcement. Middlesex Township's gives a ten-day cure period and makes the developer pay legal fees.
- Payments are triggered by construction milestones (a building or phase finished), never by measured harm. So the second version of the model should have payments that depend on completed phases and a security deposit, not on a harm signal.
- In Pima County the developer, not the county, decides how the community money is spent. So "how the money is split" is not always the city's decision. In Festus, Middlesex and Frederick it is the local government's. (An earlier draft of our analysis said no agreement gives the developer this choice; that was wrong.)
- Most numbers in these agreements are negotiated. A "city choice" in the model is really a proposal the developer has to accept.
- Paying instead of meeting a standard is rare: 3 statements in 20 documents.

## What we will do next

1. The dataset is complete for the public universe as of 22 September 2026; only Fort Meade (scanned agenda packet, agreement not separately published) is missing.
2. Find a second human coder, code a sample of about 150 statements independently, report agreement. This decides whether the dataset can stand on its own.
3. A person should check the few labels a rule or a single reader cannot settle: Frederick's $10M cash option (coded as a payment, could be read as in lieu), St. Louis's local renewable certificates (coded as a non-money alternative), Warrenton's jobs target (missing it triggers extra tax payments under bond documents we do not have), and whether Lancaster's LPE price is per building or per campus.
4. Next model step: add one piece of uncertainty (completed phases and a security deposit), and only then fairness.

## Questions

1. Are five kinds of term the right top level, or should we keep the original four?
2. Is "small model first, fairness last" the right order for the paper?
3. Should the dataset be a contribution on its own (that needs the second coder this fall), or only the evidence behind the model?

## Files

- `CBA_clause_data_2026-09-23.xlsx`: the 39-document registry, the 2,450 coded statements, the coding scheme, and the 24 candidate decision variables (sheet `DecisionVariables`).
- `CBA_status_page_2026-09-22.html`: status page with the pipeline, the data charts, the city's choices mapped to the model, and the small model written out.
- `stylized_model_v1.md`: the small model as a short formal note (setup, assumptions, two results with proofs, map from each decision variable to a model symbol).
