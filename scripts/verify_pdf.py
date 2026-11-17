#!/usr/bin/env python3
"""Check the paper PDF for basic structural and layout invariants."""

from __future__ import annotations

import sys
from pathlib import Path

import pdfplumber


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF = ROOT / "paper" / "袋装竹签面筋脱签机理与防脱结构设计研究.pdf"


def main() -> int:
    pdf_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    if not pdf_path.is_absolute():
        pdf_path = (Path.cwd() / pdf_path).resolve()

    if not pdf_path.is_file():
        print(f"FAIL: PDF not found: {pdf_path}")
        return 1

    with pdfplumber.open(pdf_path) as pdf:
        pages = len(pdf.pages)
        text = "\n".join(page.extract_text() or "" for page in pdf.pages)

    checks = {
        "page_count_is_10": pages == 10,
        "title_present": "袋装竹签面筋脱签机理与防脱结构设计研究" in text,
        "abstract_present": "摘要" in text,
        "conclusion_present": "结论" in text,
        "references_present": "参考文献" in text,
        "figure_captions_present": all(f"图 {n}" in text for n in (1, 2, 3)),
        "table_captions_present": all(f"表 {n}" in text for n in (1, 2, 3)),
        "no_unresolved_references": "??" not in text,
    }

    print(f"PDF: {pdf_path}")
    print(f"Pages: {pages}")
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {name}")

    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
