#!/usr/bin/env python3
"""Verify the ClearPort portfolio PDF: pages, size limit, key text present."""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PDF = os.path.join(HERE, "ClearPort-Best-in-Design-2027-Portfolio.pdf")
LIMIT = 10 * 1024 * 1024  # competition limit: one PDF <= 10 MB
REQUIRED = ["ClearPort", "SERVICE BLUEPRINT", "USER JOURNEY", "DESIGN TARGETS",
            "not measured results", "WCAG", "STAKEHOLDERS"]

def main():
    ok = True
    size = os.path.getsize(PDF)
    print(f"file: {PDF}\nsize: {size} bytes ({size/1024:.1f} KB)  limit 10 MB ->",
          "PASS" if size <= LIMIT else "FAIL")
    ok &= size <= LIMIT
    info = subprocess.check_output(["pdfinfo", PDF], text=True)
    pages = int([l for l in info.splitlines() if l.startswith("Pages")][0].split()[1])
    print(f"pages: {pages} ->", "PASS" if pages == 10 else "FAIL")
    ok &= pages == 10
    text = subprocess.check_output(["pdftotext", PDF, "-"], text=True)
    for needle in REQUIRED:
        found = needle in text
        print(f"text contains {needle!r}:", "PASS" if found else "FAIL")
        ok &= found
    for name in ["ANNOTATION.md", "SUBMIT.md"]:
        exists = os.path.exists(os.path.join(HERE, name))
        print(f"{name} exists:", "PASS" if exists else "FAIL")
        ok &= exists
    print("OVERALL:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
