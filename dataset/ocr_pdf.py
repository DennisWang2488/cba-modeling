#!/usr/bin/env python
"""OCR a scanned PDF into page-marked text.

Usage: python ocr_pdf.py <in.pdf> <out.txt>

Renders each page with PyMuPDF at ~200 dpi, runs RapidOCR (onnxruntime),
joins recognized text lines top-to-bottom, and writes output with pages
separated by lines of the form "=====PAGE N=====" (matching pdftext/*.txt).
"""
import sys
import time

import fitz  # PyMuPDF
from rapidocr_onnxruntime import RapidOCR

def main():
    if len(sys.argv) != 3:
        print("usage: ocr_pdf.py <in.pdf> <out.txt>", file=sys.stderr)
        sys.exit(1)

    in_path, out_path = sys.argv[1], sys.argv[2]
    ocr = RapidOCR()
    doc = fitz.open(in_path)

    zoom = 200 / 72.0
    mat = fitz.Matrix(zoom, zoom)

    out_lines = []
    for i, page in enumerate(doc):
        page_num = i + 1
        t0 = time.time()
        pix = page.get_pixmap(matrix=mat)
        img_bytes = pix.tobytes("png")
        result, _ = ocr(img_bytes)
        if result:
            # result: list of [box, text, score]; sort top-to-bottom, left-to-right
            def top_y(box):
                return sum(p[1] for p in box) / len(box)
            def left_x(box):
                return sum(p[0] for p in box) / len(box)

            # cluster into rows by y-coordinate, then sort within row by x
            items = sorted(result, key=lambda r: top_y(r[0]))
            rows = []
            cur_row = []
            cur_y = None
            row_thresh = pix.height * 0.01  # ~1% of page height
            for item in items:
                y = top_y(item[0])
                if cur_y is None or abs(y - cur_y) <= row_thresh:
                    cur_row.append(item)
                    cur_y = y if cur_y is None else (cur_y + y) / 2
                else:
                    rows.append(cur_row)
                    cur_row = [item]
                    cur_y = y
            if cur_row:
                rows.append(cur_row)

            page_text_lines = []
            for row in rows:
                row_sorted = sorted(row, key=lambda r: left_x(r[0]))
                page_text_lines.append(" ".join(r[1] for r in row_sorted))
            page_text = "\n".join(page_text_lines)
        else:
            page_text = ""

        out_lines.append(f"=====PAGE {page_num}=====")
        out_lines.append(page_text)
        print(f"page {page_num}/{len(doc)} done in {time.time()-t0:.1f}s, {len(page_text)} chars", file=sys.stderr)

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(out_lines) + "\n")

    print(f"wrote {out_path}", file=sys.stderr)


if __name__ == "__main__":
    main()
