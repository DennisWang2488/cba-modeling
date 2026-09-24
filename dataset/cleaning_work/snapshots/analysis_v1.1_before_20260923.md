# Descriptive analysis of cleaned clause dataset

This is a descriptive view of 2,197 coded statements from 19 documents, coded by one coder. Counts and shares describe these documents and coding choices; they are not population estimates or causal evidence. Some source documents are drafts, proposals, or mixed instruments.

## F1. Composition by document type

Standard rows make up 17.7% of CBA coded rows and 12.3% of development-agreement rows in this sample; governance/scope rows are 28.0% and 38.2%, respectively. [Composition](analysis_tables/f1_composition.csv) gives counts, row-normalised shares, and within-instrument shares. The [mapping](analysis_tables/f1_instrument_mapping.csv) records each bin: Frederick's rejected DRRA remains a development agreement by instrument title; St. Louis's term-sheet file also includes permit conditions; Cedar QTS is a resolution approving a restatement. These mixed statuses and document lengths limit direct comparison.

## F2. Verification gap

2,001 of 2,197 rows have `verification = none_stated`. The highest no-verification share among top levels is governance_scope (745/761). [Class](analysis_tables/f2_verification_by_top_level.csv) and [document](analysis_tables/f2_verification_by_document.csv) tables give denominators. [All explicitly checked rows](analysis_tables/f2_verified_rows.csv) retain mechanism, payer, and frequency. A coded absence means this clause does not state a mechanism; it does not establish that no monitoring occurs elsewhere.

## F3. Enforcement spectrum

[One-row-per-document rung presence](analysis_tables/f3_enforcement_rungs_wide.csv) is multi-label; [counts and statement IDs](analysis_tables/f3_enforcement_rungs_by_document.csv) and [row evidence](analysis_tables/f3_consequence_rows.csv) distinguish explicit disclaimers from no remedy stated. A mediation rung means that a step appears, not that all remedies in the document stop at mediation. An escrow or guarantee may secure performance or payment without being a breach sanction. Cure plus termination is credited only when both occur in a row; separate linked clauses may be undercounted.

## F4. Payment triggers and structure

The money table contains 152 stated USD terms, of which 116 are coded as payments; other USD terms are listed [separately](analysis_tables/f4_nonpayment_usd.csv). A [secondary-amount supplement](analysis_tables/f4_secondary_usd_amounts.csv) preserves 15 additional USD values, including alternate campus prices, instalment balances, rates, and illustrations; they are not added to primary amounts. Among payment terms, the most common precedence trigger is other (55 rows). Here `unconditional` means no coded event, not a legal conclusion that payment has no condition. [Trigger by denominator](analysis_tables/f4_payment_trigger_by_denominator.csv) reports counts and numeric minimum/maximum, without adding yearly, event, and total amounts or folding caps into amounts. [Raw values, all matched triggers, and evidence source](analysis_tables/f4_money_terms_with_triggers.csv) and [caps](analysis_tables/f4_payment_caps.csv) support review. Formula and range values remain unparsed.

## F5. In-lieu paths

There are 48 rows coded `in_lieu`, including 2 Lancaster clean-energy alternatives with explicit price-definition links. The 80% alternative (`lancaster-026`) costs $2.5m for LPE or $5m for LPW per building; the 60% alternative (`lancaster-028`) costs $5m or $10m. [All paths](analysis_tables/f5_in_lieu_paths.csv) retain base, price-source ID, and full price quote; [the four campus-specific prices](analysis_tables/f5_priced_standard_alternatives.csv) are separate from the $10m letter of credit securing the fund. Other `in_lieu` rows include nonmonetary exceptions and options; a blank base means no direct source link was coded.

## F6. Who controls what

[Control-locus](analysis_tables/f6_top_level_by_control_locus.csv) and [obligor](analysis_tables/f6_top_level_by_obligor_canon.csv) counts describe coded roles; a `city` tag does not prove unilateral legal control. I reviewed 24 [payment discretion candidates](analysis_tables/f6_payment_discretion_review.csv) against their quotes and found 0 where the developer unilaterally chooses allocation; the [confirmed list](analysis_tables/f6_developer_allocation.csv) is empty. For example, festus-023 assigns sole use discretion to the City, while pima_blue-023 calls for initiatives identified with the County.

## F7. Standards inventory

There are 364 standard rows; 187 fall in keyword subject `other`. [The inventory](analysis_tables/f7_standards_inventory.csv) retains all matched subjects, a primary subject, quantity/unit/denominator, and explicit links to in-lieu, priced in-lieu, or verification rows. [Subject totals](analysis_tables/f7_standards_by_subject.csv) use the primary subject only. Links require a `parent_stmt_id`, `alternative_of`, or `cross_reference_stmt_id` edge; shared documents or quote language alone do not count.

## F8. Conditions and state transitions

319 R7 rows are cross-tabulated by adaptation subtype and a single precedence trigger in [the table](analysis_tables/f8_subtype_by_trigger.csv). [The row inventory](analysis_tables/f8_contingent_rows.csv) retains all matched triggers, so a clause about litigation and a construction pause does not lose either signal. “Other” also includes clauses without one of the six named trigger phrases.

## F9. Codebook validity check

The offline `sentence-transformers/all-MiniLM-L6-v2` snapshot `c9745ed1d9f207416be6d2e6f8de32d1f16199bf` (KMeans k=20, seed=42) grouped all 2197 unchanged quotes. None exceeded the encoder's 256-token limit (longest input: 246 tokens). 18 of 20 clusters have no role above 60%; 0 are dominated by role-fit uncertainty flags. Mixed semantic clusters are prompts for manual review, not proof of miscoding or a missing role. [Cluster distributions](analysis_tables/f9_clusters.csv), [three central full-text statements per cluster](analysis_tables/f9_central_statements.csv), [row assignments](analysis_tables/f9_assignments.csv), and [model metadata](analysis_tables/f9_metadata.json) make the check inspectable.

## Implications for the model

The control and obligor tables distinguish negotiated city-facing terms from developer or tenant implementation choices; reviewed allocation clauses here do not establish a unilateral developer allocation variable. Payment rules depend on heterogeneous event signals and denominators, so the model should keep amount, trigger, and cap separate. Verification should be represented as a stated information mechanism, with consequence as a separate contingent rule. Standards span several subjects and measured units. Lancaster supplies a source-linked discrete clean-energy menu (100% standard; 80% or 60% with campus-specific payment), while the other coded standards do not establish a comparable priced menu and should not automatically be treated as a continuous choice level.
