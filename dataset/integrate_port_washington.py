"""Bring port_washington (coded after the v1.1 cleaning pass) into extract_v1.1 with the same derived fields."""
import csv, json, re
from pathlib import Path

base = Path(__file__).resolve().parent
src = base / "extract" / "port_washington.jsonl"
dst = base / "extract_v1.1" / "port_washington.jsonl"
omap = {r["obligor"]: (r["obligor_canon"], r["obligor_label"]) for r in csv.DictReader((base / "cleaning_work" / "obligor_map.csv").open(encoding="utf-8-sig"))}
rows = [json.loads(l) for l in src.read_text(encoding="utf-8").splitlines() if l.strip()]
by_loc = {}
for r in rows:
    by_loc.setdefault(r.get("locator"), r["stmt_id"])
changes = []
def num(v):
    if v is None: return None
    s = str(v).strip().replace("$", "").replace(",", "").rstrip("%").strip()
    return float(s) if re.fullmatch(r"-?\d+(\.\d+)?", s) else None
for r in rows:
    q = r.get("quantity") or {}; t = r.get("time") or {}
    # enum drift: years/months forced into days under v1.1
    flag = (r.get("uncertainty_flag") or "").lower(); txt = (r.get("statement_text") or "").lower()
    if q.get("unit") == "days" and ("year" in flag or "years" in txt and "day" not in txt):
        changes.append((r["stmt_id"], "quantity.unit", "days", "years", "v1.2 enum: years")); q["unit"] = "years"
    canon, label = omap.get(r.get("obligor"), (None, None))
    if canon is None:
        canon = r.get("obligor_type") if r.get("obligor_type") in ("developer", "city", "tenant", "third_party", "both", "none") else "both"
        label = r.get("obligor")
        changes.append((r["stmt_id"], "obligor_canon", None, canon, "unmapped obligor string, fell back to obligor_type"))
    r["obligor_canon"] = canon; r["obligor_label"] = label
    r["q_value_num"] = num(q.get("value")) if q.get("status") == "stated" else None
    cr = r.get("cross_reference"); r["cross_reference_stmt_id"] = None
    if cr:
        for tok in re.split(r"[,;]\s*", str(cr)):
            tok = tok.strip().replace("Section ", "").replace("§", "").strip()
            if tok in by_loc and by_loc[tok] != r["stmt_id"]:
                r["cross_reference_stmt_id"] = by_loc[tok]; break
    r["codebook_version"] = "v1.2"
dst.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
(base / "extract_v1.1" / "port_washington.ledger.json").write_text((base / "extract" / "port_washington.ledger.json").read_text(encoding="utf-8"), encoding="utf-8")
with (base / "changelog_v1.1.csv").open("a", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    for c in changes:
        w.writerow([c[0], c[1], c[2], c[3], c[4], "integrate_port_washington"])
print("rows", len(rows), "changes", len(changes), "xref resolved", sum(1 for r in rows if r["cross_reference_stmt_id"]))
