"""Regenerate Reports/Textbook-Coverage/coverage.csv from Data/chapters/*.json.

The CSV used to be edited by hand, so its counts drifted away from the chapter
data. Every value here is derived from the JSON records.
"""
import csv
import glob
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "Reports", "Textbook-Coverage", "coverage.csv")
HEADER = ["chapter", "title_bn", "title_en", "book_pages", "pages_total",
          "pages_inspected", "inspected_list", "topics", "concepts", "formulas",
          "laws", "theorems", "examples", "questions", "alternative_solutions",
          "concept_details", "symbols", "status"]


def main():
    rows = []
    for path in sorted(glob.glob(os.path.join(ROOT, "Data", "chapters", "ch*.json"))):
        ch = json.load(open(path, encoding="utf-8"))
        laws_path = os.path.join(ROOT, "Data", "laws", f"ch{ch['chapter']:02d}.json")
        laws = json.load(open(laws_path, encoding="utf-8"))["laws"] if os.path.exists(laws_path) else []
        details_path = os.path.join(ROOT, "Data", "details", f"ch{ch['chapter']:02d}.json")
        details = (json.load(open(details_path, encoding="utf-8"))["details"]
                   if os.path.exists(details_path) else [])
        sym_path = os.path.join(ROOT, "Data", "symbols", f"ch{ch['chapter']:02d}.json")
        syms = (json.load(open(sym_path, encoding="utf-8"))["symbols"]
                if os.path.exists(sym_path) else [])
        lo, hi = ch["book_pages"]
        inspected = sorted(set(ch["pages_inspected"]))
        total = hi - lo + 1
        missing = [p for p in range(lo, hi + 1) if p not in inspected]
        rows.append([
            ch["chapter"], ch["title"]["bn"], ch["title"]["en"], f"{lo}-{hi}", total,
            len(inspected), " ".join(str(p) for p in inspected), len(ch["topics"]),
            len(ch["concepts"]), len(ch.get("formulas", [])), len(laws), len(ch.get("theorems", [])),
            len(ch.get("examples", [])), len(ch["questions"]),
            sum(len(q.get("alt", [])) for q in ch["questions"]), len(details), len(syms),
            "COMPLETE" if not missing else "PARTIAL",
        ])
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        w.writerows(rows)
    done = sum(1 for r in rows if r[-1] == "COMPLETE")
    print(f"coverage.csv: {len(rows)} chapters, {done} complete")
    print(f"pages read: {sum(r[5] for r in rows)} / {sum(r[4] for r in rows)}")
    print(f"laws with reasoning: {sum(r[10] for r in rows)}")
    print(f"concept detail slides: {sum(r[-3] for r in rows)}")
    print(f"symbols listed: {sum(r[-2] for r in rows)}")


if __name__ == "__main__":
    main()
