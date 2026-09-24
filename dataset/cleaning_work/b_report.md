# Task B: obligor normalization

- Distinct original obligor strings mapped: 112.
- Rows: 2197.
- Pre-fix disagreement rate: 31/2197 (1.4%), using the distinct-label map against existing `obligor_type`.
- Proposed `obligor_type` corrections: 18 rows.
- Unresolved: 1 row(s); `frye-027` refers generically to an assignee of whichever Party assigns, so the row-level canonical value is `both` and its ambiguity is retained.
- `obligor_label` preserves the source role wording; `desoto-116` is an exception because its source label says City while the statement text expressly assigns the right to Developer, so the derived label follows the statement.
- County maps to `city` in this corpus because the County labels refer to local governments acting as agreement counterparties (Frederick, Loudoun, and Pima); municipal city, village, and township bodies also map to `city`. Independent utilities, contractors, lienholders, and statutory commissions map to `third_party`, including the local Planning Commission as an independent statutory review body; St. Louis City Water Division is a municipal department. Mixed city/developer labels map to `both`.

`b_patches.json` contains derived columns for all rows and only the type changes needed by the reviewed row mapping. `obligor_map.csv` covers all distinct source labels.
