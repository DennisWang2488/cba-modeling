"""Usage: python pdf_to_text.py <in.pdf> <out.txt>  -> pages separated by =====PAGE N===== markers (same format as pdftext/*.txt)."""
import sys
from pypdf import PdfReader
r = PdfReader(sys.argv[1]); out = []
for i, p in enumerate(r.pages, 1):
    t = p.extract_text() or ""
    out.append(f"=====PAGE {i}=====\n{t}\n")
open(sys.argv[2], "w", encoding="utf-8").write("".join(out))
n = sum(len(x) for x in out); print(sys.argv[2], len(r.pages), "pages", n, "chars", "(LIKELY SCAN)" if n < 200*len(r.pages) else "")
