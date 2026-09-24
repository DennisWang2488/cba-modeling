# Data-center CBA design: research log

Last updated 24 September 2026. This is the detail behind the email. Read the first two sections; the rest is reference.

## What the project is

A city decides the terms of a data-center community benefits agreement (CBA). We want a model that tells the city which terms to set and at what level. The model has to be built on what real agreements contain, so we are first reading the real agreements and turning their terms into data.

Four steps, in order:

1. Collect every public US data-center agreement from 2024 to 2026.
2. Turn each agreement into a table of statements ("who must do what, when, and what happens if not").
3. Read the city's decision variables off that table.
4. Build the model: a small one we can solve by hand first, then a fuller one, and fairness last.

Steps 2 and 3 are done in draft; the small model of step 4 is written up with proofs.

## What we have done

**Step 1, collect.** 39 documents registered by the search (the registry now has 40 rows: the 2017 St. Louis ordinance, coded since the pilot, got its own row on 24 September). 12 are agreements with real community terms, 6 are development agreements with some, 6 are tax-only, 5 are government guidance, 10 are leads we could not fully verify. We have usable full text for 21, four of them by OCR of scanned copies (two more scans are not OCRed, one file is a planning report, one download was refused). FAS ("Before Breaking Ground", September 2026) compared 10 agreements it treats as CBAs by content, not title; it says only Lancaster is explicitly named a CBA, and for St. Louis and Warrenton it used a term sheet and a cost-benefit plan. We hold 8 of the 10. We lack Marysville; El Paso's agreement (Meta's Chapter 380 agreement) is public but was signed in December 2023, before our window, so it was excluded at screening. For Cedar Rapids QTS we coded only the approval resolution, not the full agreement FAS used. A final sweep of June to September 2026 found no new agreement with a public text. We closed the corpus on 22 September; anything later goes in an addendum. What is missing is mostly under NDA.

**Step 2, turn agreements into data.** We wrote a coding scheme, tested it on 4 agreements, fixed it, and then ran it on all 20 readable documents (Lancaster, Liberty, Cedar Rapids Google and QTS, Hermantown, St. Louis, Frederick, Pima County, De Soto, Chandler, Middlesex, DeForest, Warrenton, Loudoun, Festus, Piqua, Beaver Dam, DeKalb, Port Washington, and a 2017 St. Louis TIF ordinance, coded for its workforce, non-discrimination and bond-disclosure clauses only; it is outside the 2024 to 2026 window and kept for now, flagged in the registry). Each document is split into one-obligation statements; each statement is a verbatim quote plus about 30 fields (who, must or may, what, trigger, amount, deadline, how it is checked, what happens on breach, which of five kinds of term it is). Result: 2,450 statements. A cleaning pass then normalised units, party names and amounts, logging every change; no quote was edited. A program confirmed every quote exists in the source, and a per-document ledger confirmed every paragraph was either coded or deliberately skipped. Long documents were split between two runs of the same coder and joined afterwards; this is not double coding.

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

**Step 2d, human decisions (24 September).** A person settled three open labels.

- *St. Louis local renewable certificates* (stlouis-011, stlouis-131): buying certificates is another way to meet the renewable standard, not a payment. New rule in the codebook: certificates are never coded as a payment.
- *Frederick's $10M cash option* (frederick-041): if the recreation agreement fails, the owner may pay the County $10M instead of building $10M of improvements. This is now "in lieu" and linked to the building commitment (frederick-040). There are now 4 in-lieu statements.
- *Warrenton's jobs target* (warrenton-008): label unchanged, flagged as depending on bond documents we do not have.

We also fixed two known rule errors by hand, without changing the rules: a Cedar Rapids maintenance clause (cedar_google-021) is negotiated, not a developer choice; a Piqua clause about the electricity supplier (piqua-062) is no longer counted under "who splits the community money". The codebook is now v1.3 and writes down the control rule, the in-lieu rule and the certificate rule. Current counts: 2,087 negotiated, 103 city, 83 developer, 177 fixed; payments are 469 transfers and 4 in lieu. A person is now checking 30 control labels by hand.

**Step 2e, fact check of our own claims (24 September).** An independent check of the study guide against the data and the FAS report found and fixed these points, which also appeared in earlier materials:

- *FAS coverage.* The earlier line "we have 9 of the 10 executed CBAs" was wrong: we hold 8, and not all are signed. Of the 20 coded documents only three are titled CBAs (Lancaster, Liberty, Middlesex); with Pima's community-benefit MOA and the St. Louis term sheet, none of these five copies is confirmed signed. The registry now has a column `fas_indexed`.
- *The 20th document.* The 26 statements coded as `stlouis_ord` come from a 2017 TIF ordinance, not from the 2026 St. Louis plan. The registry now lists it as its own row.
- *Harm-triggered payments.* None of the 119 stated dollar amounts is triggered by measured harm, but DeForest's withdrawn draft has harm-triggered duties without a stated amount: repair any well contaminated by the project, and buy nearby homes materially affected by noise or water contamination at 110 percent or more of assessed value.
- *Pima remedies.* Pima bars consequential, punitive and similar damages and specific performance, and bars all money remedies for its renewable-energy section; it does not bar direct damages, and the winning party recovers legal fees.

**Step 3, the city's choices (done in draft).** From the statements we listed 24 candidate decision variables: six kinds of standard (water, noise, cooling, clean energy, generators, buffers), community payments, who splits the money, in-lieu prices, jobs, project size, tax breaks, fees, payment triggers, security, reports, inspections, cure periods, penalties, termination, term and assignment. For each we record the documents, typical values, who controls it, the linked verification and consequence statements, and its symbol in the model. The six standards become the model's one mitigation level; community payments become its transfers; everything else is marked "not in the small model yet". The list comes from keyword rules over the coded statements, so treat the counts as a map, not a measurement.

**Step 4, the small model (written up, no fairness).** A city picks one mitigation level and a set of cash transfers under a total budget. The result is the textbook one: the mitigation level should be set where its marginal cost equals the total marginal benefit across residents, and the transfers just move money around without changing that level. The note (`stylized_model_v1.md`) states ten assumptions, proves both results, and maps each of the 24 variables to a model symbol. We also checked an earlier note on what happens when each group is guaranteed not to lose; that stays set aside.

## What we saw in the agreements

These are observations, not statistics; one coder, no agreement check yet.

- Verification is silent in 91 percent of statements (95 percent of standards and payments). Most promises have no stated way of being checked.
- Documents called "community benefits agreements" are short and mostly payments; development agreements are long and mostly fiscal and procedural. Piqua, Beaver Dam and Port Washington contain no community investment at all; the 2017 St. Louis TIF ordinance contributes only workforce and related clauses.
- Consequences range widely. Pima County's agreement bars indirect and punitive damages and specific performance, and all money remedies for its renewable-energy section. Middlesex Township's gives a ten-day cure period and makes the developer pay legal fees.
- Where a payment has a trigger, it is usually a construction milestone (a building or phase finished, occupancy, financing); 11 of the 119 stated dollar amounts have such a trigger, 50 have none. None of the 119 is triggered by measured harm; the only harm-triggered duties are in DeForest's withdrawn draft and state no amount. Phase-triggered payment is the clearest structure in the data, so the second version of the model uses completed phases and a security deposit.
- In Pima County the developer, not the county, decides how the community money is spent. So "how the money is split" is not always the city's decision. In Festus, Middlesex, Frederick and Cedar Rapids (Google) it is the local government's. (An earlier draft of our analysis said no agreement gives the developer this choice; that was wrong.)
- Most numbers in these agreements are negotiated. A "city choice" in the model is really a proposal the developer has to accept.
- Paying instead of meeting a standard is rare: 4 statements in 20 documents.

## What we will do next

1. Known gaps in the public universe as of 22 September 2026: Fort Meade (scanned agenda packet only), Marysville (in FAS's comparison; text not found), El Paso's December 2023 agreement (in FAS's comparison; public but outside the window, not fetched), and the full Cedar Rapids QTS agreement (held as a scan, not coded).
2. Find a second human coder, code a sample of about 150 statements independently, report agreement. This decides whether the dataset can stand on its own.
3. Finish the hand check of 30 control labels (started 24 September); with six rows per non-default label this can only catch a rule that is badly wrong, not certify 80 percent accuracy. Still open: whether Lancaster's LPE price is per building or per campus. (Frederick, St. Louis and Warrenton were settled on 24 September.)
4. Next model step: add one piece of uncertainty (completed phases and a security deposit), and only then fairness.

## Questions

1. Modelling tradition: two-stage stochastic first, robust second, or start robust?
2. What is "the city's choice": only the terms the city sets alone, or the whole agreement as the city's proposal? This decides whether the model is an optimisation or closer to a screening rule.
3. Should the dataset be a contribution on its own? That needs a second coder (about 150 statements, a day and a half) and a decision on venue: measurement or policy journal, or appendix of the OR paper.
4. Five kinds of term or the original four? Governance and scope is a third of all statements, and the finding about who controls the money lives there.
5. Missing verification in the model: exogenous non-compliance risk, or information the city can buy (decision-dependent information; more novel, harder)?
6. Is 20 coded documents enough? They include 8 of the 10 agreements FAS compared; only three are titled CBAs, and none of those copies is confirmed signed. Anything more is under NDA as of 22 September.
7. Timing: find the second coder this fall, or write the model first?

## Files

- `CBA_clause_data_2026-09-23.xlsx`: the 39-document registry, the 2,450 coded statements, the coding scheme, and the 24 candidate decision variables (sheet `DecisionVariables`).
- `CBA_status_page_2026-09-22.html`: status page with the pipeline, the data charts, the city's choices mapped to the model, and the small model written out.
- `stylized_model_v1.md`: the small model as a short formal note (setup, assumptions, two results with proofs, map from each decision variable to a model symbol).
