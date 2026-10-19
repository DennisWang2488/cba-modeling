# Brief shared by the add-on derivation sessions (2026-10-18)

## Why

The advisor asked: what can be added to the stylized model in `model/advisor_model_v0.tex` Sections 3–4 (two-stage noise benchmark; Section 4 adds hidden implementation effort $e$ with cost $k_je^2/2$), and what results does each add-on actually give — are they novel? Earlier add-ons (gate, weak enforcement, fund, compensation, community benefit term) were derived in `model/requirement_game_v0.tex` and `model/ext_drafts/A,B,C`. The add-ons below have only been named, never derived. Each session derives exactly one.

## Rules

1. **Baseline.** Start from `advisor_model_v0.tex` Section 3 (full compliance) or Section 4 (hidden effort), whichever is the smallest base that makes the add-on meaningful. Say which. Use its notation ($X$, $a_j$, $c_j$, $d_j$, $\gamma$, $\beta$, $v$, $\pi$, $A_j$, $k_j$, $e$). Read `requirement_game_v0.tex` Section 1 for $b=v-\pi$ and $\Delta_s,\Delta_p$, and reuse them if helpful.
2. **One change.** Add exactly one component relative to the baseline. State it in one sentence at the top.
3. **Clause motivation.** Search `dataset/clauses_v1.1.csv` (and `notes/clause_tables/` if useful) for clauses that motivate the component. Cite row IDs, quote briefly, and give each document's status (in force / draft / unsigned / rejected / withdrawn; see `README.md` and `dataset/projects_registry_v1.csv`). If no clause exists, label the component **hypothetical** and say so up front. Do not infer prevalence: the sample is small and mostly drafts.
4. **Derive.** At least one proposition with proof, plus comparative statics. Verify every closed form and every numerical example with a short Python script kept in your session scratchpad; copy outputs into the write-up. If the add-on calls for a dynamic program, solve the smallest version (2–3 periods, 2 states) analytically or numerically.
5. **Status labels** on every result: *derived*, *numerical*, *conjecture*; and *standard* / *close to standard* / *possibly new*.
6. **Novelty section (mandatory, blunt).** For each result, name the nearest known result and paper (prefer OR/OM: MS, OR, MSOM, POM; econ is fine when it is the true source). Mark each citation "full text read", "abstract-level" or "from memory, unverified". Check `lit/` and `lit/reports/` first. Do not invent citations. Then answer: would a referee say "this is X applied to noise"? What, if anything, is left that is specific to data-center agreements?
7. **Kill criterion.** If the only result is a standard one in new clothing, say so in the first paragraph and stop; a clean negative verdict is a valid deliverable.
8. **Output.** One file only: `model/addons/<your number>_<slug>.md`, in English, math in LaTeX (`$...$`). Structure: 0 Bottom line (≤8 sentences) · 1 Setup change and clause motivation · 2 Results · 3 Numerical example · 4 Novelty verdict · 5 What would change the verdict. Separate what the files say from what you infer ("[inference]").
9. Touch no other file in the repo. Do not commit, do not switch branches.
