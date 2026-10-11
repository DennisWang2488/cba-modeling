"""Validate extraction JSONL against codebook v1.2 and the source text.
Usage: python validate.py <project_id> <source_txt> <extract_jsonl> [ledger_json]
Writes <extract_jsonl>.report.json and <extract_jsonl>.validated.jsonl. Also computes a recall proxy:
obligation-like sentences in the source not covered by any row's span.
"""
import json, re, sys
from pathlib import Path
from collections import Counter

ROLES = {"R1_physical_mitigation", "R2_performance_limit", "R3_community_investment", "R4_fiscal_cost_sharing",
         "R5_information_verification", "R6_security_remedy", "R7_contingent_adaptation", "R8_governance", "R9_definitions_scope"}
DEONTIC = {"shall", "shall_not", "reasonable_efforts", "may", "none"}
OBLIGOR_TYPE = {"developer", "city", "tenant", "third_party", "both", "none"}
QSTATUS = {"stated", "absent", "ambiguous", "cross_ref"}
QUNIT = {"USD", "gallons/day", "dB", "dB (LEQ)", "percent", "jobs", "acres", "days", "years", "months", "hours", "MW", "MGD", "feet", "count", "square feet", "sqft", "ratio", "plans", "trees", "copy", "buildings", "year", "properties", "trips", "gpm", "minutes", "factor", "multiplier", "miles", "poles", "racks", "mills", "inches", "other"}
QDENOMINATOR = {"total", "per_year", "per_phase", "per_building", "per_sqft", "per_MW", "per_event", "per_campus", "per_tenant", "other"}
TFREQUENCY = {"annual", "monthly", "quarterly", "per_phase", "one_time", "per_event"}
VERIF = {"self_report", "third_party", "city_inspection", "plan_approval", "none_stated"}
REQUIRED = ["stmt_id", "project_id", "page", "locator", "statement_text", "ig_type", "obligor", "obligor_type", "deontic", "aim",
            "activation_condition", "quantity", "time", "verification", "remedy", "role_L1"]
BOILER = re.compile(r"notice|governing law|counterpart|severab|entire agreement|waiver|headings|recital|whereas|construed|venue|jurisdiction", re.I)


def norm(s: str) -> str:
    s = s.replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'")
    s = s.replace("–", "-").replace("—", "-").replace(" ", " ")
    s = re.sub(r"=====PAGE \d+=====", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def squash(s: str) -> str:
    return re.sub(r"[^a-z0-9$%]", "", s)


def main(project_id, src_path, jsonl_path, ledger_path=None):
    raw = Path(src_path).read_text(encoding="utf-8", errors="ignore")
    src = norm(raw)
    src_sq = squash(src)
    rows, bad_json = [], 0
    for line in Path(jsonl_path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            bad_json += 1
    issues = []
    ids = Counter(r.get("stmt_id") for r in rows)
    cov = [0] * len(src_sq)
    for r in rows:
        probs = []
        for f in REQUIRED:
            if f not in r or r[f] in (None, ""):
                probs.append(f"missing:{f}")
        if r.get("project_id") != project_id:
            probs.append("project_id_mismatch")
        if ids[r.get("stmt_id")] > 1:
            probs.append("duplicate_stmt_id")
        if r.get("role_L1") not in ROLES:
            probs.append("bad_role")
        if r.get("deontic") not in DEONTIC:
            probs.append("bad_deontic")
        if r.get("obligor_type") not in OBLIGOR_TYPE:
            probs.append("bad_obligor_type")
        if r.get("verification") not in VERIF:
            probs.append("bad_verification")
        q = r.get("quantity") or {}
        if q.get("status") not in QSTATUS:
            probs.append("bad_quantity_status")
        if q.get("unit") is not None and q.get("unit") not in QUNIT:
            probs.append("bad_quantity_unit")
        if q.get("denominator") is not None and q.get("denominator") not in QDENOMINATOR:
            probs.append("bad_quantity_denominator")
        if (r.get("time") or {}).get("frequency") is not None and (r.get("time") or {}).get("frequency") not in TFREQUENCY:
            probs.append("bad_time_frequency")
        if q.get("status") == "stated" and q.get("value") in (None, ""):
            probs.append("stated_without_value")
        if q.get("status") == "stated" and not q.get("denominator"):
            probs.append("stated_without_denominator")
        if r.get("role_L1") == "R7_contingent_adaptation" and not r.get("adaptation_subtype"):
            probs.append("R7_without_subtype")
        st = r.get("statement_text") or ""
        if st:
            n = squash(norm(st))
            i = src_sq.find(n)
            if i < 0:
                probs.append("SPAN_NOT_FOUND")
            else:
                for k in range(i, i + len(n)):
                    cov[k] = 1
            if len(st) > 1200:
                probs.append("span_too_long")
        r["_issues"] = probs
        if probs:
            issues.append({"stmt_id": r.get("stmt_id"), "issues": probs})

    # recall proxy: obligation-like sentences not covered
    sents = re.split(r"(?<=[.;])\s+", src)
    pos = 0
    missed = []
    for s in sents:
        i = src.find(s, pos)
        if i < 0:
            continue
        pos = i + len(s)
        if len(s) > 40 and re.search(r"\b(shall|must|will|agrees? to|may not)\b", s) and not BOILER.search(s):
            sq = squash(s)
            j = src_sq.find(sq)
            if j >= 0 and sum(cov[j:j + len(sq)]) < 0.3 * len(sq):
                missed.append(s[:200])
    ledger_ok = None
    if ledger_path and Path(ledger_path).exists():
        led = json.loads(Path(ledger_path).read_text(encoding="utf-8"))
        listed = {s["locator"] for s in led.get("sections", [])} | {s["locator"] for s in led.get("skipped", [])}
        used = {r.get("locator") for r in rows}
        ledger_ok = {"sections_listed": len(listed), "row_locators_not_in_ledger": sorted(used - listed)[:20]}
    report = {
        "project_id": project_id, "rows": len(rows), "bad_json_lines": bad_json,
        "rows_with_issues": len(issues), "span_not_found": sum(1 for r in rows if "SPAN_NOT_FOUND" in r["_issues"]),
        "coverage_of_source_chars": round(sum(cov) / max(1, len(src_sq)), 3),
        "uncovered_obligation_sentences": len(missed), "uncovered_examples": missed[:15],
        "roles": dict(Counter(r.get("role_L1") for r in rows)),
        "deontic": dict(Counter(r.get("deontic") for r in rows)),
        "obligor_type": dict(Counter(r.get("obligor_type") for r in rows)),
        "verification": dict(Counter(r.get("verification") for r in rows)),
        "quantity_status": dict(Counter((r.get("quantity") or {}).get("status") for r in rows)),
        "ledger": ledger_ok,
        "issues": issues,
    }
    Path(str(jsonl_path) + ".report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    Path(str(jsonl_path) + ".validated.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("issues", "uncovered_examples")}, indent=2))
    if missed:
        print("UNCOVERED (first 15):")
        for m in missed[:15]:
            print("  -", m)
    return report


if __name__ == "__main__":
    main(*sys.argv[1:5])
