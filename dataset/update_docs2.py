from pathlib import Path
h = Path("meeting_note_2026-09-17.html").read_text(encoding="utf-8")
tbl = Path("dataset/_table.html").read_text(encoding="utf-8")
h = h.replace("39 documents registered, 15 coded, 1,519 statements", "39 documents registered, 19 coded, 2,197 statements")
h = h.replace(">15 documents coded<", ">19 documents coded<").replace(">1,519 rows, quotes verified<", ">2,197 rows, quotes verified<")
h = h.replace(">21 with full text<", ">25 with full text<")
h = h.replace("Full text is extracted for 21 documents.", "Full text is extracted for 25 documents, four of them by OCR.")
s = h.find("<h3>What the fifteen coded documents contain</h3>"); e = h.find("<h3>How good is the coding</h3>")
new = f'''<h3>What the nineteen coded documents contain</h3>
  <p>Statements per document by kind of term. Every statement is a verbatim quote checked against the source (for the four scanned documents, against the OCR text).</p>
  <div class="tablewrap"><table>
    <thead><tr><th>Document</th><th>Standard</th><th>Payment</th><th>Verification</th><th>Consequence</th><th>Governance &amp; scope</th><th>Total</th></tr></thead>
    <tbody>
{tbl}
    </tbody>
  </table></div>
  <p>Three things stand out. Verification is thin everywhere: 293 of 2,197 statements, and 91 percent of statements name no way of being checked. Development agreements (De Soto, Cedar Rapids, Hermantown, Piqua, Beaver Dam) are dominated by fiscal and procedural terms; the documents called "community benefits agreements" (Lancaster, Liberty, Middlesex, Pima) are short and payment-heavy. Piqua and Beaver Dam contain no community investment at all; the St. Louis TIF ordinance contains no standalone benefits agreement, only workforce clauses.</p>
'''
h = h[:s] + new + h[e:]
h = h.replace("<th>Result on 15 documents</th>", "<th>Result on 19 documents</th>").replace("<td>1,519 of 1,519</td>", "<td>2,197 of 2,197</td>")
h = h.replace("<td>5 long ones (De Soto, Frederick, Lancaster, Cedar Rapids Google, Hermantown), joined afterwards</td>", "<td>7 long ones (De Soto, Frederick, Lancaster, Cedar Rapids Google, Hermantown, Beaver Dam, DeKalb), joined afterwards</td>")
h = h.replace('<h4>Corpus coded and closed</h4><p>15 documents, 1,519 statements. Still open: OCR of four scans (Festus, Beaver Dam, DeKalb, Piqua) and one blocked download (Port Washington).</p>', '<h4>Corpus coded and closed</h4><p>19 documents, 2,197 statements, including the four scans after OCR. Still open: one blocked download (Port Washington) and one agenda-packet scan (Fort Meade).</p>')
h = h.replace("registry (39 documents) and coded statements (1,519)", "registry (39 documents) and coded statements (2,197)")
Path("meeting_note_2026-09-17.html").write_text(h, encoding="utf-8")

m = Path("attachments/CBA_research_log_2026-09-22.md").read_text(encoding="utf-8")
m = m.replace("We have the full text of 21; 4 are scans we still need to OCR, and one download is blocked by the city's website.", "We have the full text of 25, four of them by OCR of scanned copies; one download is blocked by the city's website.")
m = m.replace("then ran it on all 15 readable documents (Lancaster, Liberty, Cedar Rapids Google and QTS, Hermantown, St. Louis, Frederick, Pima County, De Soto, Chandler, Middlesex, DeForest, Warrenton, Loudoun, and the community-benefit sections of the St. Louis TIF ordinance).", "then ran it on all 19 readable documents (Lancaster, Liberty, Cedar Rapids Google and QTS, Hermantown, St. Louis, Frederick, Pima County, De Soto, Chandler, Middlesex, DeForest, Warrenton, Loudoun, Festus, Piqua, Beaver Dam, DeKalb, and the community-benefit sections of the St. Louis TIF ordinance).")
m = m.replace("Result: 1,519 statements.", "Result: 2,197 statements.")
m = m.replace("On the 1,519 statements: 293 standards, 320 payments, 206 verification, 206 consequences, 494 governance and scope.", "On the 2,197 statements: 364 standards, 468 payments, 293 verification, 311 consequences, 761 governance and scope.")
m = m.replace("- Verification is silent in 89 percent of statements.", "- Verification is silent in 91 percent of statements.")
m = m.replace("The St. Louis TIF ordinance contains no benefits agreement at all, only workforce clauses.", "Piqua and Beaver Dam contain no community investment at all; the St. Louis TIF ordinance contains no benefits agreement, only workforce clauses.")
m = m.replace("1. OCR the 4 scans and retrieve the one blocked file, then code them. Then the dataset is complete for the public universe.", "1. Retrieve the one blocked file (Port Washington) and code it. The dataset is otherwise complete for the public universe.")
m = m.replace("the 1,519 coded statements", "the 2,197 coded statements")
Path("attachments/CBA_research_log_2026-09-22.md").write_text(m, encoding="utf-8")
print("docs updated")
