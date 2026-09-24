from pathlib import Path
import pandas as pd
cl = pd.read_csv("dataset/clauses_v1.1.csv")
t = cl.groupby("project_id")["top_level"].value_counts().unstack(fill_value=0); t["total"] = t.sum(axis=1); t = t.sort_values("total", ascending=False)
names = {"cedar_google": "Cedar Rapids IA, Google DA", "desoto": "De Soto KS, DA", "hermantown": "Hermantown MN, DA", "frederick": "Frederick MD, DRRA (rejected)", "lancaster": "Lancaster PA, CBA draft", "loudoun_crossmill": "Loudoun VA, proffers", "deforest": "DeForest WI, draft (withdrawn)", "stlouis": "St. Louis MO, term sheet + permit", "frye": "Chandler AZ, DA", "pima_blue": "Pima County AZ, MOA", "liberty": "Liberty MO, CBA", "middlesex": "Middlesex PA, CBA", "stlouis_ord": "St. Louis MO, TIF ordinance (CB sections)", "warrenton": "Warrenton MO, Ch.100 plan", "cedar_qts": "Cedar Rapids IA, QTS resolution", "piqua": "Piqua OH, DA (OCR)", "beaverdam": "Beaver Dam WI, TIF DA (OCR)", "dekalb_vector": "DeKalb IL, annexation DA (OCR)", "festus": "Festus MO, infrastructure agreement (OCR)", "port_washington": "Port Washington WI, Vantage DA"}
rows = "".join(f"<tr><td>{names.get(i, i)}</td><td>{r.standard}</td><td>{r.payment}</td><td>{r.verification}</td><td>{r.consequence}</td><td>{r.governance_scope}</td><td>{r.total}</td></tr>\n" for i, r in t.iterrows())
tot = t.sum(); rows += f"<tr><td><b>All 20</b></td><td>{tot.standard}</td><td>{tot.payment}</td><td>{tot.verification}</td><td>{tot.consequence}</td><td>{tot.governance_scope}</td><td>{tot.total}</td></tr>"
none_share = round((cl.verification == "none_stated").mean() * 100)
h = Path("meeting_note_2026-09-17.html").read_text(encoding="utf-8")
h = h.replace("39 documents registered, 19 coded, 2,197 statements", "39 documents registered, 20 coded, 2,450 statements")
h = h.replace(">19 documents coded<", ">20 documents coded<").replace(">2,197 rows, quotes verified<", ">2,450 rows, quotes verified<").replace(">25 with full text<", ">26 with full text<")
h = h.replace("Full text is extracted for 25 documents, four of them by OCR.", "Full text is extracted for 26 documents, four of them by OCR.")
s = h.find("<h3>What the nineteen coded documents contain</h3>"); e = h.find("<h3>How good is the coding</h3>")
new = f'''<h3>What the twenty coded documents contain</h3>
  <p>Statements per document by kind of term, after the v1.1 cleaning pass (codebook v1.2). Every statement is a verbatim quote checked against the source (for the four scanned documents, against the OCR text).</p>
  <div class="tablewrap"><table>
    <thead><tr><th>Document</th><th>Standard</th><th>Payment</th><th>Verification</th><th>Consequence</th><th>Governance &amp; scope</th><th>Total</th></tr></thead>
    <tbody>
{rows}
    </tbody>
  </table></div>
  <p>Three things stand out. Verification is thin everywhere: {int(tot.verification)} of {int(tot.total)} statements, and {none_share} percent of statements name no way of being checked. Development agreements (De Soto, Cedar Rapids, Hermantown, Piqua, Beaver Dam, Port Washington) are dominated by fiscal and procedural terms; the documents called "community benefits agreements" (Lancaster, Liberty, Middlesex, Pima) are short and payment-heavy. Piqua, Beaver Dam and Port Washington contain no community investment at all; the St. Louis TIF ordinance contains no standalone benefits agreement, only workforce clauses.</p>
'''
h = h[:s] + new + h[e:]
h = h.replace("<th>Result on 19 documents</th>", "<th>Result on 20 documents</th>").replace("<td>2,197 of 2,197</td>", "<td>2,450 of 2,450</td>")
h = h.replace("<td>7 long ones (De Soto, Frederick, Lancaster, Cedar Rapids Google, Hermantown, Beaver Dam, DeKalb), joined afterwards</td>", "<td>8 long ones (De Soto, Frederick, Lancaster, Cedar Rapids Google, Hermantown, Beaver Dam, DeKalb, Port Washington), joined afterwards</td>")
h = h.replace("<h4>Corpus coded and closed</h4><p>19 documents, 2,197 statements, including the four scans after OCR. Still open: one blocked download (Port Washington) and one agenda-packet scan (Fort Meade).</p>", "<h4>Corpus coded and closed</h4><p>20 documents, 2,450 statements, including the four scans after OCR and Port Washington after a manual download. A cleaning pass (v1.1) normalised units, obligors and quantities with a full change log. Still open: Fort Meade, where only a scanned agenda packet exists.</p>")
h = h.replace("registry (39 documents) and coded statements (2,197)", "registry (39 documents) and coded statements (2,450, cleaned v1.1)")
Path("meeting_note_2026-09-17.html").write_text(h, encoding="utf-8")
m = Path("attachments/CBA_research_log_2026-09-22.md").read_text(encoding="utf-8")
m = m.replace("We have the full text of 25, four of them by OCR of scanned copies; one download is blocked by the city's website.", "We have the full text of 26, four of them by OCR of scanned copies.")
m = m.replace("then ran it on all 19 readable documents (Lancaster, Liberty, Cedar Rapids Google and QTS, Hermantown, St. Louis, Frederick, Pima County, De Soto, Chandler, Middlesex, DeForest, Warrenton, Loudoun, Festus, Piqua, Beaver Dam, DeKalb, and the community-benefit sections of the St. Louis TIF ordinance).", "then ran it on all 20 readable documents (Lancaster, Liberty, Cedar Rapids Google and QTS, Hermantown, St. Louis, Frederick, Pima County, De Soto, Chandler, Middlesex, DeForest, Warrenton, Loudoun, Festus, Piqua, Beaver Dam, DeKalb, Port Washington, and the community-benefit sections of the St. Louis TIF ordinance).")
m = m.replace("Result: 2,197 statements.", "Result: 2,450 statements. A cleaning pass then normalised units, party names and amounts, logging every change; no quote was edited.")
m = m.replace(f"On the 2,197 statements: 364 standards, 468 payments, 293 verification, 311 consequences, 761 governance and scope.", f"On the 2,450 statements: {int(tot.standard)} standards, {int(tot.payment)} payments, {int(tot.verification)} verification, {int(tot.consequence)} consequences, {int(tot.governance_scope)} governance and scope.")
m = m.replace("- Verification is silent in 91 percent of statements.", f"- Verification is silent in {none_share} percent of statements.")
m = m.replace("Piqua and Beaver Dam contain no community investment at all;", "Piqua, Beaver Dam and Port Washington contain no community investment at all;")
m = m.replace("1. Retrieve the one blocked file (Port Washington) and code it. The dataset is otherwise complete for the public universe.", "1. The dataset is complete for the public universe as of 22 September 2026; only Fort Meade (scanned agenda packet, agreement not separately published) is missing.")
m = m.replace("the 2,197 coded statements", "the 2,450 coded statements")
Path("attachments/CBA_research_log_2026-09-22.md").write_text(m, encoding="utf-8")
print("docs updated", int(tot.total), none_share)
