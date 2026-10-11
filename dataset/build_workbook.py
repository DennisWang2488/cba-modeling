"""Build the advisor-facing workbook: README, Registry, Clauses (trimmed), Codebook, Classes."""
import json, argparse
import pandas as pd
from pathlib import Path

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--clauses', type=Path, default=base/'clauses_v1.1.csv')
parser.add_argument('--codebook', type=Path, default=base/'codebook_v1.3.json')
parser.add_argument('--output', type=Path, default=base/'CBA_clause_data.xlsx')
parser.add_argument('--cleaning-summary', type=Path)
args=parser.parse_args()
out=args.output

reg = pd.read_csv(base / "projects_registry_v1.csv")
reg = reg[["project_id", "project", "jurisdiction", "state", "doc_date", "instrument", "status", "tier", "text_available", "clause_coded", "url", "notes"]]
pass

cl = pd.read_csv(args.clauses)
keep = ["stmt_id", "project_id", "page", "locator", "top_level", "payment_subclass", "role_L1", "adaptation_subtype",
        "obligor", "obligor_type", "deontic", "aim", "beneficiary", "payer", "activation_condition", "execution_constraint", "exception",
        "q_status", "q_value", "q_unit", "q_denominator", "q_cap", "t_start_event", "t_deadline", "t_duration", "t_frequency",
        "verification", "enforcer", "remedy", "legal_basis", "control_locus", "model_role", "parent_stmt_id", "alternative_of",
        "cross_reference", "uncertainty_flag", "statement_text"]
keep.remove('statement_text')
keep += [c for c in ['q_value_num','obligor_canon','obligor_label','cross_reference_stmt_id','t_deadline_start','t_deadline_complete','codebook_version','validation_issues'] if c in cl.columns]
keep.append('statement_text')
cl = cl[keep]

cb = json.loads(args.codebook.read_text(encoding="utf-8"))
fields = []
for k, v in cb["fields"].items():
    fields.append({"field": k, "kind": "extracted", "definition": json.dumps(v, ensure_ascii=False) if isinstance(v, dict) else v})
# v1.3: fields assigned after extraction by the rule pass and reviewed overrides, and coding notes
for k, v in cb.get("derived_fields", {}).items():
    for part, text in v.items():
        if isinstance(text, dict):
            for val, d in text.items():
                fields.append({"field": f"{k} = {val}", "kind": "derived (map_pass.py)", "definition": d})
        else:
            fields.append({"field": f"{k}: {part}", "kind": "derived (map_pass.py)", "definition": ", ".join(text) if isinstance(text, list) else text})
for k, v in cb.get("coding_notes", {}).items():
    fields.append({"field": k, "kind": "coding note", "definition": v})
roles = [{"role": k, "definition": v} for k, v in cb["role_definitions"].items()]

classes = pd.DataFrame([
    ["standard", "A quantity, technology, timing or outcome the developer must achieve", "Weitzman 1974; Ostrom 2005 choice rules; Scott & Triantis 2006", "m: the mitigation level (all standards collapsed into one index in the small model)", "R1, R2; nonmonetary R7 alternative paths"],
    ["payment", "A monetary flow the developer may or must pay; subclasses in_lieu (money instead of meeting a standard, electable without breach) and transfer", "Roberts & Spence 1976; Shavell 1980; Goetz & Scott 1977; Ostrom payoff rules", "t_g: cash per resident of group g; p: price on shortfall (in_lieu, not in the small model yet)", "R3, R4, R7 alternative_path involving money"],
    ["verification", "Provisions generating information about compliance", "Becker 1968; Harrington 1988; Cohen 1999; Malik 1993; Ostrom information rules", "detection probability (not in the small model yet)", "R5"],
    ["consequence", "What follows a verified breach: sanctions, security, cure, termination, limits on remedies", "Crawford & Ostrom 1995 'or else'; Edlin & Reichelstein 1996", "security deposit and penalty (not in the small model yet)", "R6, R7 escrow_or_holdback"],
    ["governance_scope", "Who decides, who is covered, definitions, term, forum", "Ostrom 2005 position/boundary/aggregation/scope rules", "control_locus: who can change each number in the next contract", "R8, R9, unlinked R7"],
], columns=["class", "definition", "source", "model_object", "roles_mapped"])

summary = cl.groupby(["project_id", "top_level"]).size().unstack(fill_value=0)
summary["total"] = summary.sum(axis=1)

readme = pd.DataFrame({"": [
    "CBA clause dataset, 23 September 2026. Work in progress; single-coder (LLM) coding with programmatic quote verification, no human double-coding yet. Do not read counts as clause frequencies.",
    "",
    "Sheets:",
    "Registry: 40 documents found by the search (US, 2024-01 to 2026-09; the Pima land-sale Acquisition Agreement was added on 11 Oct 2026 because it holds the binding Project Blue jobs terms), plus two rows outside the window kept because they are coded: a 2017 St. Louis TIF ordinance (since the pilot) and a 2021 unsigned Wallingford CT host-fee agreement (added 11 Oct 2026); column fas_indexed maps rows to the 10 agreements compared by FAS (Sept 2026). tier A = primary agreement with substantive community terms; B = development agreement with partial terms; C = fiscal-only; G = guidance; ? = news only; pipeline = in negotiation.",
    "Clauses: 2,197 atomic statements from 19 documents (18 agreements plus the community-benefit sections of the St. Louis TIF ordinance; 4 of them from OCR text), codebook v1.1. Every statement_text is a verbatim quote verified against the source by program.",
    "Summary: statements per document by top-level class.",
    "Classes: the five top-level classes, their definitions, literature sources and model objects.",
    "DecisionVariables: 24 candidate city decision variables read off the clauses, with documents, ranges, control, linked verification/consequence rows and model symbol (dataset/decision_variables_v1.csv).",
    "Codebook_fields / Codebook_roles: field definitions (extracted fields, then the derived fields control_locus and payment_subclass with the in_lieu rule, then coding notes such as the REC rule) and the nine functional roles.",
    "",
    "Column notes for Clauses: top_level, payment_subclass, control_locus and model_role are assigned by a deterministic rule pass, not by the extractor. q_status 'absent' means the document states no amount; it never means zero. deontic follows the wording literally (shall / shall_not / reasonable_efforts / may / none).",
]})

readme.iloc[4,0] = f"Clauses: {len(cl):,} atomic statements from {cl.project_id.nunique()} documents; codebook {cb['version']}. Original statement_text preserved. Programmatic source-span validation uses normalized text, not independent human verification. Document types include drafts, a term-sheet/permit bundle, an approval resolution and ordinance sections."
if args.cleaning_summary:
    summary_info=json.loads(args.cleaning_summary.read_text(encoding='utf-8'))
    counts=summary_info['field_changes']
    paragraph=(f"Cleaning v1.1: A/C corrected {counts.get('quantity.unit',0)} units, {counts.get('quantity.denominator',0)} denominators and {counts.get('time.frequency',0)} frequencies; "
               f"B corrected {counts.get('obligor_type',0)} obligor types and added canonical roles/labels; "
               f"D added {counts.get('cross_reference_stmt_id',0)} cross-reference links, flagged seven shared quotes and corrected one page. "
               f"All {cl.project_id.nunique()} documents passed the v1.2 structural and normalized source-span checks. No rows deleted or quoted text edited. "
               "Unresolved semantic items are retained in uncertainty_flag and CLEANING_REPORT_v1.1.md. Numeric percentages retain printed magnitude (75% -> 75). "
               "23 September 2026: control_locus rewritten as 'who can change this number in the next contract?' (negotiated / city / developer / fixed_external); in_lieu audited: 3 of the former 52 rows are money instead of a standard, the other 49 relabelled (label_overrides_v1.csv); three alternative_of links corrected. Every change is in changelog_v1.1.csv (agent 20260923_rebuild). Rules remain provisional pending a second coder. See analysis_v1.1.md for descriptive tables.")
    readme.loc[len(readme)] = [paragraph]
    readme.loc[len(readme)] = [
        "24 September 2026 (codebook v1.3, agent 20260924_human): three human decisions applied. St. Louis local RECs (stlouis-011, stlouis-131) are a non-monetary alternative, not a payment (REC rule). "
        "Frederick's $10M cash option (frederick-041) replaces an in-kind commitment and is now in_lieu, linked to frederick-040 (4 in_lieu rows in total). Warrenton's jobs clause (warrenton-008) is unchanged but flagged: it depends on bond documents not in the corpus. "
        "Two known misfires fixed as overrides: cedar_google-021 control_locus developer -> negotiated; piqua-062 removed from DV13. The codebook now defines control_locus, the in_lieu rule and the REC rule. "
        "A human spot check of 30 control_locus labels is in progress."]
out.parent.mkdir(parents=True,exist_ok=True)

with pd.ExcelWriter(out, engine="openpyxl") as xw:
    readme.to_excel(xw, sheet_name="README", index=False, header=False)
    summary.to_excel(xw, sheet_name="Summary")
    reg.to_excel(xw, sheet_name="Registry", index=False)
    cl.to_excel(xw, sheet_name="Clauses", index=False)
    classes.to_excel(xw, sheet_name="Classes", index=False)
    pd.DataFrame(fields).to_excel(xw, sheet_name="Codebook_fields", index=False)
    pd.DataFrame(roles).to_excel(xw, sheet_name="Codebook_roles", index=False)
    dv_path = base / "decision_variables_v1.csv"
    if dv_path.exists():
        pd.read_csv(dv_path, keep_default_na=False).to_excel(xw, sheet_name="DecisionVariables", index=False)
    for name, ws in xw.sheets.items():
        ws.freeze_panes = "A2" if name not in ("README",) else None
        for col in ws.columns:
            width = min(60, max(10, max(len(str(c.value)) if c.value is not None else 0 for c in col[:200]) + 2))
            ws.column_dimensions[col[0].column_letter].width = width
        if name == 'README':
            from openpyxl.styles import Alignment
            ws.column_dimensions['A'].width = 120
            for row in ws:
                for cell in row:
                    cell.alignment=Alignment(wrap_text=True,vertical='top')
                    if cell.value:
                        ws.row_dimensions[cell.row].height=15 * max(1,(len(str(cell.value))+109)//110)
print(out, len(reg), "registry rows,", len(cl), "clause rows")
print(summary)
