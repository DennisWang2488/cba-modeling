"""Merge validated JSONL extracts into clauses_v0.csv (flat) and print cross-document stats."""
import csv, json, glob, argparse
from pathlib import Path
from collections import Counter, defaultdict

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--extract-dir', type=Path, default=base / 'extract_v1.1')
parser.add_argument('--output', type=Path, default=base / 'clauses_v1.1.csv')
parser.add_argument('--codebook-version', default='v1.4')
args = parser.parse_args()
files = sorted(args.extract_dir.glob('*.jsonl.mapped.jsonl'))
rows = []
for f in files:
    for line in Path(f).read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))

flat_fields = ["stmt_id", "project_id", "parent_stmt_id", "alternative_of", "page", "locator", "ig_type", "obligor", "deontic",
               "aim", "object_direct", "beneficiary", "payer", "activation_condition", "execution_constraint", "exception",
               "q_status", "q_value", "q_unit", "q_denominator", "q_cap",
               "t_start_event", "t_deadline", "t_duration", "t_frequency",
               "verification", "enforcer", "remedy", "legal_basis", "obligor_type", "role_L1", "adaptation_subtype", "top_level", "payment_subclass", "control_locus", "model_role", "codebook_version",
               "cross_reference", "uncertainty_flag", "validation_issues", "statement_text"]
flat_fields += ['obligor_canon', 'obligor_label', 'q_value_num', 'cross_reference_stmt_id', 't_deadline_start', 't_deadline_complete']
out = args.output
with out.open("w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=flat_fields)
    w.writeheader()
    for r in rows:
        q = r.get("quantity") or {}
        t = r.get("time") or {}
        w.writerow({
            **{k: r.get(k) for k in flat_fields if not k.startswith(("q_", "t_")) and k != "validation_issues"},
            "q_status": q.get("status"), "q_value": q.get("value"), "q_unit": q.get("unit"), "q_denominator": q.get("denominator"), "q_cap": q.get("cap"),
            "t_start_event": t.get("start_event"), "t_deadline": t.get("deadline"), "t_duration": t.get("duration"), "t_frequency": t.get("frequency"),
            "validation_issues": ";".join(r.get("_issues", [])),
            "codebook_version": args.codebook_version,
            "q_value_num": r.get('q_value_num'),
            "t_deadline_start": t.get('deadline_start'),
            "t_deadline_complete": t.get('deadline_complete'),
        })

by_proj = defaultdict(Counter)
for r in rows:
    by_proj[r["project_id"]][r.get("role_L1")] += 1
roles = ["R1_physical_mitigation", "R2_performance_limit", "R3_community_investment", "R4_fiscal_cost_sharing",
         "R5_information_verification", "R6_security_remedy", "R7_contingent_adaptation", "R8_governance", "R9_definitions_scope"]
print(f"rows={len(rows)} files={len(files)} -> {out}")
print("project," + ",".join(r[:2] for r in roles) + ",total,span_fail,issues")
for p, c in by_proj.items():
    pr = [r for r in rows if r["project_id"] == p]
    sf = sum(1 for r in pr if "SPAN_NOT_FOUND" in r.get("_issues", []))
    iss = sum(1 for r in pr if r.get("_issues"))
    print(p + "," + ",".join(str(c[r]) for r in roles) + f",{len(pr)},{sf},{iss}")
print("\ncontrol_locus:", dict(Counter(r.get("control_locus") for r in rows)))
print("model_role:", dict(Counter(r.get("model_role") for r in rows)))
print("deontic:", dict(Counter(r.get("deontic") for r in rows)))
print("verification:", dict(Counter(r.get("verification") for r in rows)))
print("R7 subtypes:", dict(Counter(r.get("adaptation_subtype") for r in rows if r.get("role_L1") == "R7_contingent_adaptation")))
