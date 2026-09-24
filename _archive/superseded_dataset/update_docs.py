from pathlib import Path
h = Path("meeting_note_2026-09-17.html").read_text(encoding="utf-8")
tbl = Path("dataset/_table.html").read_text(encoding="utf-8")
h = h.replace("Status page · 22 September 2026", "Status page · 23 September 2026")
h = h.replace("<span><b>Data</b> 39 documents registered, 4 coded, 232 statements</span>", "<span><b>Data</b> 39 documents registered, 15 coded, 1,519 statements</span>")
h = h.replace('<text x="310" y="78" text-anchor="middle" class="svgt">4 documents coded</text>\n        <text x="310" y="96" text-anchor="middle" class="svgt">232 rows, quotes verified</text>\n        <text x="310" y="114" text-anchor="middle" class="svgm">here now</text>', '<text x="310" y="78" text-anchor="middle" class="svgt">15 documents coded</text>\n        <text x="310" y="96" text-anchor="middle" class="svgt">1,519 rows, quotes verified</text>\n        <text x="310" y="114" text-anchor="middle" class="svgm">done, single coder</text>')
h = h.replace('<text x="100" y="78" text-anchor="middle" class="svgt">16 with full text</text>', '<text x="100" y="78" text-anchor="middle" class="svgt">21 with full text</text>')
h = h.replace("<figcaption>An independent index (FAS, September 2026) found 10 executed CBAs nationally by records request; we have 9 of them. Full text is extracted for 16 documents; 4 scans still need OCR.</figcaption>", "<figcaption>An independent index (FAS, September 2026) found 10 executed CBAs nationally by records request; we have 9 of them. Full text is extracted for 21 documents. A final sweep of June to September 2026 found no new agreement with a public text and no new kind of term, so the corpus is closed at 22 September 2026.</figcaption>")
s = h.find("<h3>What the four coded documents contain</h3>"); e = h.find("<h3>How good is the coding</h3>")
new = f'''<h3>What the fifteen coded documents contain</h3>
  <p>Statements per document by kind of term. Every statement is a verbatim quote checked against the source.</p>
  <div class="tablewrap"><table>
    <thead><tr><th>Document</th><th>Standard</th><th>Payment</th><th>Verification</th><th>Consequence</th><th>Governance &amp; scope</th><th>Total</th></tr></thead>
    <tbody>
{tbl}
    </tbody>
  </table></div>
  <p>Three things stand out. Verification is thin everywhere: 206 of 1,519 statements, and 89 percent of statements name no way of being checked. Development agreements (De Soto, Cedar Rapids, Hermantown) are dominated by fiscal and procedural terms; the documents called "community benefits agreements" (Lancaster, Liberty, Middlesex, Pima) are short and payment-heavy. The St. Louis TIF ordinance turned out to contain no standalone benefits agreement at all, only workforce clauses.</p>
'''
h = h[:s] + new + h[e:]
s = h.find("<h3>How good is the coding</h3>"); e = h.find('<div class="note">', s)
new2 = '''<h3>How good is the coding</h3>
  <div class="tablewrap"><table>
    <thead><tr><th>Check</th><th>Result on 15 documents</th></tr></thead>
    <tbody>
      <tr><td>Quotes found verbatim in the source</td><td>1,519 of 1,519</td></tr>
      <tr><td>Paragraphs accounted for (coded or explicitly skipped)</td><td>all, per document ledgers</td></tr>
      <tr><td>Obligation sentences left uncovered inside coded ranges</td><td>0 to 1 per document, each a recital or boilerplate the coder listed</td></tr>
      <tr><td>Documents split between two coders</td><td>5 long ones (De Soto, Frederick, Lancaster, Cedar Rapids Google, Hermantown), joined afterwards</td></tr>
    </tbody>
  </table></div>
  '''
h = h[:s] + new2 + h[e:]
h = h.replace('<div class="card"><div class="k">Data · 1 week</div><h4>Code the remaining 12 texts</h4><p>Same scheme. OCR the 4 scans. Then the registry is the dataset.</p></div>', '<div class="card"><div class="k">Data · done</div><h4>Corpus coded and closed</h4><p>15 documents, 1,519 statements. Still open: OCR of four scans (Festus, Beaver Dam, DeKalb, Piqua) and one blocked download (Port Washington).</p></div>')
h = h.replace("CBA_pilot_data_2026-09-22.xlsx — registry (39 documents) and coded statements (232)", "CBA_clause_data_2026-09-23.xlsx — registry (39 documents) and coded statements (1,519)")
Path("meeting_note_2026-09-17.html").write_text(h, encoding="utf-8")

m = Path("attachments/CBA_research_log_2026-09-22.md").read_text(encoding="utf-8")
m = m.replace("Last updated 22 September 2026.", "Last updated 23 September 2026.")
m = m.replace("We are between steps 2 and 3.", "Step 2 is done for every document we could read; step 3 is next.")
m = m.replace("**Step 1, collect.** 39 documents registered. 12 are agreements with real community terms, 6 are development agreements with some, 6 are tax-only, 5 are government guidance, 10 are leads we have not fully verified. We have the full text of 16; 4 are scans we still need to OCR. An independent index (FAS, September 2026) found 10 executed CBAs nationally; we have 9 of them. We think we have 75 to 85 percent of what is public. What is missing is mostly under NDA.",
"**Step 1, collect.** 39 documents registered. 12 are agreements with real community terms, 6 are development agreements with some, 6 are tax-only, 5 are government guidance, 10 are leads we could not fully verify. We have the full text of 21; 4 are scans we still need to OCR, and one download is blocked by the city's website. An independent index (FAS, September 2026) found 10 executed CBAs nationally; we have 9 of them. A final sweep of June to September 2026 found no new agreement with a public text. We closed the corpus on 22 September; anything later goes in an addendum. What is missing is mostly under NDA.")
m = m.replace("**Step 2, turn agreements into data.** We wrote a coding scheme and tested it on 4 agreements (Pima County AZ, Middlesex Township PA, Chandler AZ, DeForest WI). Each agreement is split into one-obligation statements, each statement is a verbatim quote plus about 30 fields (who, must or may, what, trigger, amount, deadline, how it is checked, what happens on breach, which of five kinds of term it is). Result: 232 statements. A program confirmed every quote exists in the source, and a checklist confirmed every paragraph was either coded or deliberately skipped. The first version missed some obligations; the second version misses none in three of the four documents and one background sentence in the fourth.",
"**Step 2, turn agreements into data.** We wrote a coding scheme, tested it on 4 agreements, fixed it, and then ran it on all 15 readable documents (Lancaster, Liberty, Cedar Rapids Google and QTS, Hermantown, St. Louis, Frederick, Pima County, De Soto, Chandler, Middlesex, DeForest, Warrenton, Loudoun, and the community-benefit sections of the St. Louis TIF ordinance). Each document is split into one-obligation statements; each statement is a verbatim quote plus about 30 fields (who, must or may, what, trigger, amount, deadline, how it is checked, what happens on breach, which of five kinds of term it is). Result: 1,519 statements. A program confirmed every quote exists in the source, and a per-document ledger confirmed every paragraph was either coded or deliberately skipped. Long documents were split between two coders and joined afterwards.")
m = m.replace("On the 232 statements: 37 standards, 52 payments, 14 verification, 36 consequences, 93 governance and scope.", "On the 1,519 statements: 293 standards, 320 payments, 206 verification, 206 consequences, 494 governance and scope.")
m = m.replace("## What we saw in the four agreements\n\nThese are observations on four documents, nothing more.\n\n- Verification is silent in about 80 percent of statements. Most promises have no stated way of being checked.",
"## What we saw in the agreements\n\nThese are observations, not statistics; one coder, no agreement check yet.\n\n- Verification is silent in 89 percent of statements. Most promises have no stated way of being checked.\n- Documents called \"community benefits agreements\" are short and mostly payments; development agreements are long and mostly fiscal and procedural. The St. Louis TIF ordinance contains no benefits agreement at all, only workforce clauses.")
m = m.replace("1. Code the remaining 12 texts with the same scheme; OCR the 4 scans. About a week.\n2.", "1. OCR the 4 scans and retrieve the one blocked file, then code them. Then the dataset is complete for the public universe.\n2.")
m = m.replace("`CBA_pilot_data_2026-09-22.xlsx`: the 39-document registry and the 232 coded statements, with the coding scheme.", "`CBA_clause_data_2026-09-23.xlsx`: the 39-document registry and the 1,519 coded statements, with the coding scheme.")
Path("attachments/CBA_research_log_2026-09-22.md").write_text(m, encoding="utf-8")
print("docs updated")
