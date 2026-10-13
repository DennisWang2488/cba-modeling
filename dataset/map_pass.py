"""Deterministic rule pass: assign top_level, control_locus, model_role from extracted fields.
Applied identically to every document so modeling judgments are not left to per-document extractors.
Usage: python map_pass.py <validated_jsonl> ...   -> writes <file>.mapped.jsonl
Rules v2 (2026-09-23): control_locus answers "who can change this number in the next contract?";
an alternative_path row is a payment only when money is involved, and in_lieu only when it replaces a standard;
reviewed row labels in label_overrides_v1.csv are applied last. Rules remain provisional pending a second coder.
"""
import json, sys, re, csv
from pathlib import Path
from collections import Counter

# Top level = 5 theory-grounded classes (see lit/reports/07_taxonomy_measurement_lit.md):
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


_MONEY = re.compile(r"\$\s?\d|\bpayments?\b|\bpay\b|\bfee\b|\bdollars?\b", re.I)
_OVERRIDES = {}  # stmt_id -> reviewed labels from label_overrides_v1.csv (applied last, see main)


def _involves_money(r):
    q = r.get("quantity") or {}
    return q.get("unit") == "USD" or bool(_MONEY.search(r.get("statement_text") or ""))


def top_level(r):
    role = r["role_L1"]
    if role == "R7_contingent_adaptation":
        st = r.get("adaptation_subtype")
        if st == "alternative_path" and _involves_money(r):
            # rule v2 (2026-09-23): an alternative path is a payment only when money is involved;
            # a nonmonetary alternative inherits the class of the obligation it replaces (below).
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
        # in_lieu = money paid instead of meeting a STANDARD, electable without breach
        base = _BY_ID.get(r.get("alternative_of") or r.get("parent_stmt_id") or "")
        if base is not None and base is not r and top_level(base) == "standard":
            return "in_lieu"
    return "transfer"


# control_locus (rule v2, 2026-09-23): "who can change this number in the next contract?"
#   fixed_external  set by statute, regulation, a state/federal agency, a utility tariff or a third party;
#                   neither contracting party can change it by bargaining.
#   city            the city can reset it without the developer's agreement: its own code/ordinance, or the
#                   agreement leaves the choice to the city's discretion or option.
#   developer       the agreement leaves the choice to the developer (sole discretion, option, election, "X shall determine", permission).
#   negotiated      a number or duty written into the agreement as a bilateral term; changing it needs both sides.
# A 'shall' term binding the developer is negotiated, not city: the city proposes it, but cannot set it alone.
_EXTERNAL = re.compile(r"\b(?:U\.?S\.?C|C\.?F\.?R|EPA|Stat(?:s|utes?)?\b|ILCS|R\.?S\.?Mo|RSMo|K\.?S\.?A|A\.?R\.?S|Iowa Code|Ohio Rev|O\.?R\.?C|"
                       r"Code of Virginia|Va\.? Code|Wis\.|Minn\.|Constitution|Public Service Commission|PSC|Corporation Commission|"
                       r"Utility Commission|PUC|DNR|DEP\b|Department of (?:Natural|Environmental)|tariff|federal|state law|Act\b)", re.I)
_LOCAL = re.compile(r"\b(?:zoning|ordinance|municipal code|city code|county code|village code|unified development|UDO|FSM|"
                    r"comprehensive plan|design standards|City of|County|Village|Township)\b", re.I)
_CITY_WORDS = {"city", "county", "village", "town", "township", "board", "council", "municipality", "commission", "mayor"}
_DEV_WORDS = {"developer", "company", "owner", "owners", "tenant", "petitioner", "applicant", "beale", "cdp", "institute"}
_DISCRETION = re.compile(r"(?:\b(?P<who>[A-Z][\w.&-]*|its|their)(?:'s|’s|s')?\s+(?:sole\s+(?:and\s+absolute\s+)?|absolute\s+|own\s+)?"
                         r"(?:discretion|option|election)\b)|(?:\b(?P<who2>[A-Z][\w.&-]*)\s+(?:may\s+)?elects?\b)"
                         r"|(?:\b(?P<who3>[A-Z][\w.&-]*)\s+(?:will|shall|may)\s+(?:determine|decide|select)\b)"
                         r"|(?:\bdetermined\s+by\s+(?:the\s+)?(?P<who4>[A-Z][\w.&-]*))")
_OBLIGOR_WORDS = {}  # single-word labels -> canon, filled from obligor_map in main()


def _who_to_party(word, r):
    w = (word or "").strip().lower()
    if w in ("its", "their", "", "the"):
        oc = r.get("obligor_canon") or r.get("obligor_type")
        return {"city": "city", "developer": "developer", "tenant": "developer"}.get(oc)
    if w in _CITY_WORDS:
        return "city"
    if w in _DEV_WORDS:
        return "developer"
    return {"city": "city", "developer": "developer", "tenant": "developer"}.get(_OBLIGOR_WORDS.get(w))


def control_locus(r):
    return control_locus_rule(r)[0]


def control_locus_rule(r):
    """(control_locus, the rule that fired). The rule string is written to the mapped JSONL for spot checks."""
    lb = (r.get("legal_basis") or "").strip()
    if lb and not re.fullmatch(r"(?:Section|§|Article|Exhibit)?[\s\d.()A-Za-z-]*of (?:the|this) Agreement", lb, re.I):
        m = _EXTERNAL.search(lb)
        if m:
            return "fixed_external", f"legal_basis names external law/agency: '{m.group(0)}'"
        m = _LOCAL.search(lb)
        if m:
            return "city", f"legal_basis names local code: '{m.group(0)}'"
        return "fixed_external", "legal_basis outside this agreement (no local-code keyword)"
    oc = r.get("obligor_canon") or r.get("obligor_type")
    if oc == "third_party":
        return "fixed_external", "obligor is a third party"
    text = " ".join(str(r.get(k) or "") for k in ("statement_text", "aim", "execution_constraint"))
    for m in _DISCRETION.finditer(text):
        who = m.group("who") or m.group("who2") or m.group("who3") or m.group("who4")
        if who.lower() in ("its", "their"):
            # resolve the pronoun to the nearest party named just before it, else to the obligor
            named = re.findall(r"\b([A-Z][a-z]+)\b", text[max(0, m.start() - 80):m.start()])
            named = [w for w in named if w.lower() in _CITY_WORDS | _DEV_WORDS or w.lower() in _OBLIGOR_WORDS]
            who = named[-1] if named else who
        party = _who_to_party(who, r)
        if not party:
            continue
        own = {"city": "city", "developer": "developer", "tenant": "developer"}.get(oc)
        if (r.get("quantity") or {}).get("status") == "stated" and party != own:
            # a stated amount binding one side while the other side decides its use: the amount itself is bilateral
            return "negotiated", f"discretion phrase '{m.group(0)}' ({party}) but stated amount binds the other side"
        return party, f"discretion phrase '{m.group(0)}' -> {party}"
    if r.get("deontic") == "may" and not re.search(r"\b(?:consent|approv\w*|agree\w*)\b", text, re.I):
        party = {"city": "city", "developer": "developer", "tenant": "developer"}.get(oc)
        if party:
            return party, f"deontic 'may' for obligor {oc}, no consent/approval wording"
    return "negotiated", "default: bilateral term in the agreement (no external basis, no discretion phrase)"


def model_role(r):
    tl = r.get("top_level") or top_level(r)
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
    ov_path = Path(__file__).resolve().parent / 'label_overrides_v1.csv'
    if ov_path.exists():
        with ov_path.open(encoding='utf-8-sig', newline='') as stream:
            _OVERRIDES.update({r['stmt_id']: r for r in csv.DictReader(stream)})
    _OBLIGOR_WORDS.update({k.lower(): v['obligor_canon'] for k, v in obligor_map.items() if re.fullmatch(r"[A-Za-z]+", k)})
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
            r["control_locus"], r["control_locus_rule"] = control_locus_rule(r)
            r["model_role"] = model_role(r)
        for r in rows:
            # human-reviewed labels win over the rules; model_role is recomputed from the reviewed class
            ov = _OVERRIDES.get(r["stmt_id"])
            if ov:
                if ov.get("top_level"):
                    r["top_level"] = ov["top_level"]
                    r["payment_subclass"] = ov["payment_subclass"] or None
                if ov.get("control_locus"):
                    # reviewed control_locus (single-row misfire); the rule is left as is
                    r["control_locus"] = ov["control_locus"]
                    r["control_locus_rule"] = f"override (label_overrides_v1.csv): {ov.get('reason', '')}"
                r["model_role"] = model_role(r)
        out = Path(str(p).replace(".validated.jsonl", ".mapped.jsonl"))
        out.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
        print(p, "->", out.name, dict(Counter(r["top_level"] for r in rows)))


if __name__ == "__main__":
    main(sys.argv[1:])
