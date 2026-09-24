# Descriptive analysis of cleaned clause dataset

This is a descriptive view of 2,450 coded statements from 20 documents, coded by one coder. Counts and shares describe these documents and coding choices; they are not population estimates or causal evidence. Some source documents are drafts, proposals, or mixed instruments.

## F1. Composition by document type

Standard rows make up 17.7% of CBA coded rows and 14.7% of development-agreement rows in this sample; governance/scope rows are 28.0% and 39.0%, respectively. [Composition](analysis_tables/f1_composition.csv) gives counts, row-normalised shares, and within-instrument shares. The [mapping](analysis_tables/f1_instrument_mapping.csv) records each bin: Frederick's rejected DRRA remains a development agreement by instrument title; St. Louis's term-sheet file also includes permit conditions; Cedar QTS is a resolution approving a restatement. These mixed statuses and document lengths limit direct comparison.

## F2. Verification gap

2,239 of 2,450 rows have `verification = none_stated`. The highest no-verification share among top levels is governance_scope (856/873). [Class](analysis_tables/f2_verification_by_top_level.csv) and [document](analysis_tables/f2_verification_by_document.csv) tables give denominators. [All explicitly checked rows](analysis_tables/f2_verified_rows.csv) retain mechanism, payer, and frequency. A coded absence means this clause does not state a mechanism; it does not establish that no monitoring occurs elsewhere.

## F3. Enforcement spectrum

[One-row-per-document rung presence](analysis_tables/f3_enforcement_rungs_wide.csv) is multi-label; [counts and statement IDs](analysis_tables/f3_enforcement_rungs_by_document.csv) and [row evidence](analysis_tables/f3_consequence_rows.csv) distinguish explicit disclaimers from no remedy stated. A mediation rung means that a step appears, not that all remedies in the document stop at mediation. An escrow or guarantee may secure performance or payment without being a breach sanction. Cure plus termination is credited only when both occur in a row; separate linked clauses may be undercounted.

## F4. Payment triggers and structure

The money table contains 164 stated USD terms, of which 119 are coded as payments; other USD terms are listed [separately](analysis_tables/f4_nonpayment_usd.csv). A [secondary-amount supplement](analysis_tables/f4_secondary_usd_amounts.csv) preserves 15 additional USD values, including alternate campus prices, instalment balances, rates, and illustrations; they are not added to primary amounts. Among payment terms, the most common precedence trigger is other (57 rows). Here `unconditional` means no coded event, not a legal conclusion that payment has no condition. [Trigger by denominator](analysis_tables/f4_payment_trigger_by_denominator.csv) reports counts and numeric minimum/maximum, without adding yearly, event, and total amounts or folding caps into amounts. [Raw values, all matched triggers, and evidence source](analysis_tables/f4_money_terms_with_triggers.csv) and [caps](analysis_tables/f4_payment_caps.csv) support review. Formula and range values remain unparsed.

## F5. In-lieu paths

There are 3 rows coded `in_lieu` after the 23 September audit (was 52; the rule had tagged every alternative path as a payment). 2 are the Lancaster clean-energy alternatives with explicit price-definition links: 80% clean energy (`lancaster-026`) with a Degree 1 payment of $2.5m (LPE) or $5m (LPW), and 60% (`lancaster-028`) with $5m (LPE) or $10m (LPW). Whether the LPE amount is per building or per campus is not settled by the text. The third is `frederick-066`: the Owner pays the County's estimated cost of right-of-way and infrastructure (right-of-way part capped at $2m) instead of building it. The other 49 former rows were relabelled standard, governance, consequence, verification or transfer; each verdict and reason is in `label_overrides_v1.csv`. [All paths](analysis_tables/f5_in_lieu_paths.csv) retain base, price-source ID, and full price quote; [the four campus-specific prices](analysis_tables/f5_priced_standard_alternatives.csv) are separate from the $10m letter of credit securing the fund.

## F6. Who controls what

`control_locus` now answers one question: who can change this number in the next contract? `negotiated` (a bilateral term; 2086 rows), `city` (the city's own code, or a choice the agreement leaves to the city; 103), `developer` (a choice left to the developer; 84), `fixed_external` (statute, regulator, utility or third party; 177). A developer duty written as `shall` is negotiated, not city: the city proposes it but cannot set it alone. See [control-locus](analysis_tables/f6_top_level_by_control_locus.csv) and [obligor](analysis_tables/f6_top_level_by_obligor_canon.csv) counts. **Correction (23 September):** the v1.1 text said no developer allocation discretion exists. That was wrong: the screen looked only at payment rows. Screening governance rows about community money too (43 [candidates](analysis_tables/f6_payment_discretion_review.csv)) finds 3 [rows](analysis_tables/f6_developer_allocation.csv) in Pima County where the developer allocates: pima_blue-019 (distribution decisions at Beale's sole discretion), pima_blue-021 (Beale determines how to distribute the Initial Donation) and pima_blue-028 (Beale selects projects for Subsequent Donations). The opposite case also exists: festus-023, middlesex-015 and frederick-057 leave use or reallocation to the local government.

## F7. Standards inventory

There are 444 standard rows; 233 fall in keyword subject `other`. [The inventory](analysis_tables/f7_standards_inventory.csv) retains all matched subjects, a primary subject, quantity/unit/denominator, and explicit links to in-lieu, priced in-lieu, or verification rows. [Subject totals](analysis_tables/f7_standards_by_subject.csv) use the primary subject only. Links require a `parent_stmt_id`, `alternative_of`, or `cross_reference_stmt_id` edge; shared documents or quote language alone do not count.

## F8. Conditions and state transitions

348 R7 rows are cross-tabulated by adaptation subtype and a single precedence trigger in [the table](analysis_tables/f8_subtype_by_trigger.csv). [The row inventory](analysis_tables/f8_contingent_rows.csv) retains all matched triggers, so a clause about litigation and a construction pause does not lose either signal. “Other” also includes clauses without one of the six named trigger phrases.

## F9. Codebook validity check

The offline `sentence-transformers/all-MiniLM-L6-v2` snapshot `c9745ed1d9f207416be6d2e6f8de32d1f16199bf` (KMeans k=20, seed=42) grouped all 2197 unchanged quotes of the 19 documents coded before Port Washington; its 253 rows are not yet clustered. None exceeded the encoder's 256-token limit (longest input: 246 tokens). 18 of 20 clusters have no role above 60%; 0 are dominated by role-fit uncertainty flags. Mixed semantic clusters are prompts for manual review, not proof of miscoding or a missing role. [Cluster distributions](analysis_tables/f9_clusters.csv), [three central full-text statements per cluster](analysis_tables/f9_central_statements.csv), [row assignments](analysis_tables/f9_assignments.csv), and [model metadata](analysis_tables/f9_metadata.json) make the check inspectable.

## Implications for the model

Most numbers in these agreements are negotiated, so a city "choice" in the model is a proposal the developer must accept. Who allocates community money differs by document: the local government in Festus, Middlesex and Frederick, the developer in Pima County. The model should therefore treat the allocation of transfers as the city's variable only where the agreement gives it to the city. The candidate decision variables and their model symbols are in `decision_variables_v1.csv`. Payment rules depend on heterogeneous event signals and denominators, so the model should keep amount, trigger, and cap separate. Verification should be represented as a stated information mechanism, with consequence as a separate contingent rule. Standards span several subjects and measured units. Lancaster supplies a source-linked discrete clean-energy menu (100% standard; 80% or 60% with campus-specific payment), while the other coded standards do not establish a comparable priced menu and should not automatically be treated as a continuous choice level.
