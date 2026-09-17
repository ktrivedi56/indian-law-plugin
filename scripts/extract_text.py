#!/usr/bin/env python3
"""One-time extraction of source PDFs to plain text for grep-based lookup."""
import sys
from pathlib import Path
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "sources"
TEXT_OUT = ROOT / "data" / "text"


def extract(pdf_path: Path, out_path: Path):
    reader = PdfReader(str(pdf_path))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        for i, page in enumerate(reader.pages, start=1):
            f.write(f"\n\n===== PAGE {i} ({pdf_path.name}) =====\n\n")
            f.write(page.extract_text() or "")
    print(f"{pdf_path.name}: {len(reader.pages)} pages -> {out_path}")


def main():
    pdfs = sorted(SOURCES.rglob("*.pdf"))
    if not pdfs:
        print("No PDFs found under sources/", file=sys.stderr)
        sys.exit(1)
    for pdf in pdfs:
        rel = pdf.relative_to(SOURCES)
        out = TEXT_OUT / rel.with_suffix(".txt")
        extract(pdf, out)


if __name__ == "__main__":
    main()
