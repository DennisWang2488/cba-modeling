# Memo: a descriptive paper from the clause dataset（2026-11-04）

One page. Attachments: `intro_draft_v0.tex`, `table1_scope_and_enforcement.md`, `section4_jurisdiction_proposition_v0.tex`. The alpha-extension notes (v0.1–v0.4) become an appendix.

## The question I propose we answer

Why did community benefits agreements stop producing consent for data centers in 2026, and what in the agreements' text shows it?

## The claim

Two gaps are visible in the 24 coded agreements and are consistent with the 2026 refusals.

1. **Compensation is scoped to the host jurisdiction; the largest cost is regional.** 0 of 24 agreements name a compensation beneficiary outside the host jurisdiction. Three 2026 studies (Georgia Tech county DiD; Dallas Fed wholesale model; Yale host/non-host incidence) find data-center electricity costs diffuse across the utility territory or market region; one (EPRI, state-level IV) finds historical average prices fell and cannot identify spillovers. In the only agreement with a ratepayer-protection clause (DeForest), the protection was for the host village and the agreement was withdrawn.
2. **Commitments are enforceable only by the parties.** 15 of 24 exclude residents as third-party beneficiaries; 19 of 24 contain an obligation with no remedy or a disclaimer; 10 of 24 contain a rule freeze. Law-review work confirms no court has decided whether residents can enforce a CBA; the data-center agreements write the exclusion more bluntly than the general CBA literature describes (Festus: "may only be enforced by City and Developer").

Three 2026 cases order the refusals by offer size: Harrington ($1M, unanimous denial), Frederick ($110M, endorsed then rejected, moratorium, lawsuit, executive re-elected with ~64%), Hazle Township ($165M incl. $10,000 per household, offered after a unanimous rejection and a zoning pause; residents called it a bribe).

## What the model adds

Half a page. County as principal, two groups. Under a jurisdiction constraint ($x_2=v_2=0$) the out-of-county group's surplus is $-H_2$ at every solution, independent of weights, trust, enforcement or budget: the spatial gap is about who is in the set, not how the set is divided. For the in-county group, when residents cannot enforce, $q=\alpha$ and the least-cost adaptive package has face value $H/(v\alpha)$: headline figures rise as trust falls at constant credited protection. The bound $x+\lambda b\ge H/v$ is the design condition. Everything here is standard; the contribution is the pairing with the corpus and the timing.

## What it is not

Not causal. The agreements are promises, mostly drafts; we have no delivery data. The sample is small. We do not claim the gaps caused the moratoria; we claim they are in the text, consistent across instruments and states, and are the terms a jurisdiction weighs against retained discretion.

## Target

Energy Policy (first), JPAM or Energy Research & Social Science (second). Not MS/OR.

## The decision I need

Is this direction acceptable, or do you want the alpha extension kept as the main line with the corpus as motivation? If the former, the next two weeks are: Section 2 (data and coding, from `dataset/CLEANING_REPORT_v1.1.md`), Section 3 (Table 1 plus the freeze-template table from the October sprint), and a first full draft.
