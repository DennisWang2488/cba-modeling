Subject: CBA project update: all 20 documents coded, three findings, some questions

Hi Professor,

A follow up since my last email.

I coded all the remaining documents. All 20 with usable full text are now done: 2,450 individual commitments, each a verbatim quote with about 30 fields. I also wrote up the small base model with proofs (no fairness yet).

Three immediate findings:

1. Verification is silent in 91% of written commitments. Pima County's $15 million donation, for example, has no stated way of being checked.
2. "Pay instead of comply" clauses barely exist: 4 out of 2,450 (Lancaster's clean-energy menu is one). Payments are almost all separate transfers triggered by construction milestones, never by measured harm.
3. Most numbers are negotiated, not set by the city alone. In Pima the developer decides how the community money is split.

Some questions I would like your view on, with my current thinking on each:

1. Finding 2 suggests a two-stage structure: terms set now, payments released as phases complete, a security deposit as recourse. I would start with two-stage stochastic, then a robust version, since cities rarely know the distribution and the robust version may explain why real contracts use simple per-phase rules.
2. Given finding 3, should the model optimize only the terms the city sets alone, or treat the whole agreement as the city's proposal? I lean towards the whole agreement with a developer participation constraint; optimizing only the city's own terms seems too small a problem.
3. A second person coding about 150 commitments (roughly a day and a half) would let the dataset stand on its own. Is that worth doing this fall, or after the model is written? My plan is to write the model first and look for a coder in parallel, since the two do not conflict.

And some smaller points:

4. Five kinds of term or the original four? The fifth (governance and scope) is a third of all commitments, and finding 3 lives there, so I would keep it.
5. How should missing verification enter the model: as an exogenous risk of non-compliance, or as information the city can buy (more novel but harder)? I would start exogenous and revisit in the robust version.
6. Is 20 coded documents enough? They include 8 of the 10 agreements FAS compared; only three are titled CBAs, and none of those copies is confirmed signed. For the model I think yes; the rest are under NDA.
7. Should the dataset be a contribution on its own? I think as a separate, second paper, not inside the OR paper.

Attached in zip:

1. CBA_research_log_2026-09-22.md, updated log.
2. CBA_clause_data_2026-09-23.xlsx, the registry and the 2,450 coded commitments, with the coding scheme.
3. CBA_status_page_2026-09-22.html, updated status page.
4. stylized_model_v1.md, the base model note.

Best,
Dennis
