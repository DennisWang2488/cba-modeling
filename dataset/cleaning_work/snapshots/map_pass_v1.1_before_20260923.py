"""Deterministic rule pass: assign top_level, control_locus, model_role from extracted fields.
Applied identically to every document so modeling judgments are not left to per-document extractors.
Usage: python map_pass.py <validated_jsonl> ...   -> writes <file>.mapped.jsonl
Rules are provisional (v1.1) and must be re-derived once the literature grounding of the top level is settled.
"""
import json, sys, re, csv
from pathlib import Path
from collections import Counter

# Top level = 5 theory-grounded classes (see reports/07_taxonomy_measurement_lit.md):
# standard (Weitzman quantity instrument / Ostrom choice rule), payment (Roberts-Spence price layer, transfers),
# verification (Becker/Harrington detection; Ostrom information rule), consequence (Crawford-Ostrom "or else"),
# governance_scope (Ostrom position/boundary/aggregation/scope rules). Conditions are FIELDS, so an R7 row that
# only modifies another obligation inherits that obligation's class via parent_stmt_id.
TOP = {
    "R1_physical_mitigation": "standard",
    "R2_performance_limit": "standard",
    "R3_community_investment": "payment",
    "R4_fiscal_cost_sharing": "payment",
    "R5_information_verification": "verification",
    "R6_security_remedy": "consequence",
    "R7_contingent_adaptation": None,  # resolved below
    "R8_governance": "governance_scope",
    "R9_definitions_scope": "governance_scope",
}
_BY_ID = {}


def top_level(r):
    role = r["role_L1"]
    if role == "R7_contingent_adaptation":
        st = r.get("adaptation_subtype")
        if st == "alternative_path":
            return "payment"
        if st == "escrow_or_holdback":
            return "consequence"
        par = _BY_ID.get(r.get("parent_stmt_id") or r.get("alternative_of") or "")
        if par is not None and par is not r:
            return top_level(par)
        return "governance_scope"
    return TOP[role]


def payment_subclass(r):
    if top_level(r) != "payment":
        return None
    if r.get("adaptation_subtype") == "alternative_path" or r.get("alternative_of"):
        return "in_lieu"
    return "transfer"


def control_locus(r):
    if r.get("legal_basis"):
        return "fixed_legal"
    ot = r.get("obligor_type")
    tl = top_level(r)
    if tl == "governance_scope":
        return "joint"
    if ot == "city":
        return "city"
    if ot in ("developer", "tenant"):
        # a negotiated term binding the developer: the level is set in the agreement -> city designs, developer accepts
        return "joint" if r.get("deontic") in ("may", "none") else "city"
    return "joint"


def model_role(r):
    tl = top_level(r)
    q = (r.get("quantity") or {}).get("status")
    if tl == "standard":
        return "potential_design_variable" if q in ("stated", "ambiguous", "cross_ref") else "fixed_case_parameter"
    if tl == "payment":
        return "potential_design_variable" if q in ("stated", "ambiguous", "cross_ref") else "fixed_case_parameter"
    if tl == "verification":
        return "information_structure"
    if tl == "consequence":
        return "contingent_rule"
    if r["role_L1"] == "R7_contingent_adaptation":
        return "state_transition"
    return "out_of_scope"


def main(paths):
    map_path = Path(__file__).resolve().parent / 'obligor_map.csv'
    obligor_map = {}
    if map_path.exists():
        with map_path.open(encoding='utf-8-sig', newline='') as stream:
            obligor_map = {r['obligor']: r for r in csv.DictReader(stream)}
    for p in paths:
        rows = [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]
        _BY_ID.clear()
        _BY_ID.update({r["stmt_id"]: r for r in rows})
        for r in rows:
            party = obligor_map.get(r.get('obligor'), {})
            # Context-reviewed row values take precedence over a global label map.
            r['obligor_canon'] = r.get('obligor_canon') or party.get('obligor_canon') or r.get('obligor_type')
            r['obligor_label'] = r.get('obligor_label') or party.get('obligor_label') or r.get('obligor')
            r["top_level"] = top_level(r)
            r["payment_subclass"] = payment_subclass(r)
            r["control_locus"] = control_locus(r)
            r["model_role"] = model_role(r)
        out = Path(str(p).replace(".validated.jsonl", ".mapped.jsonl"))
        out.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
        print(p, "->", out.name, dict(Counter(r["top_level"] for r in rows)))


if __name__ == "__main__":
    main(sys.argv[1:])
