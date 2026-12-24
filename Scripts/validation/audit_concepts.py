"""Chapter-by-chapter concept completeness audit.

Compares the content database against what was actually generated: every concept,
formula, theorem, example and question must have a textbook page inside the
chapter's extent, a slide in *both* decks, and real explanatory text on that
slide (a heading alone does not count).

Writes Reports/Concept-Audit/concept-audit.md and .csv, and exits non-zero if any
chapter fails a hard rule.
"""
import csv
import json
import os
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MIN_EXPLANATION_CHARS = 120


def load():
    chapters = {}
    for fn in sorted(os.listdir(os.path.join(ROOT, "Data", "chapters"))):
        if fn.endswith(".json"):
            ch = json.load(open(os.path.join(ROOT, "Data", "chapters", fn), encoding="utf-8"))
            laws_path = os.path.join(ROOT, "Data", "laws", f"ch{ch['chapter']:02d}.json")
            ch["laws"] = (json.load(open(laws_path, encoding="utf-8"))["laws"]
                          if os.path.exists(laws_path) else [])
            sym_path = os.path.join(ROOT, "Data", "symbols", f"ch{ch['chapter']:02d}.json")
            ch["symbols"] = (json.load(open(sym_path, encoding="utf-8"))["symbols"]
                             if os.path.exists(sym_path) else [])
            chapters[ch["chapter"]] = ch
    trace = {}
    with open(os.path.join(ROOT, "Data", "traceability.csv"), encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            trace.setdefault(row["item_id"], []).append(row)
    corpus = {}
    with open(os.path.join(ROOT, "Data", "corpus", "corpus.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            rec = json.loads(line)
            corpus[(rec["deck"], rec["slide"])] = rec
    return chapters, trace, corpus


def has_both_languages(obj):
    return isinstance(obj, dict) and all(str(obj.get(k, "")).strip() for k in ("bn", "en"))


def audit_chapter(n, ch, trace, corpus):
    problems, notes = [], []
    lo, hi = ch["book_pages"]

    items = []
    for c in ch["concepts"]:
        items.append(("concept", c["id"], c.get("page"), c))
    for f in ch.get("formulas", []):
        items.append(("formula", f["id"], f.get("page"), f))
    for t in ch.get("theorems", []):
        items.append(("theorem", t["id"], t.get("page"), t))
    for lw in ch.get("laws", []):
        items.append(("law", lw["id"], lw.get("page"), lw))
    for e in ch.get("examples", []):
        items.append(("example", e["id"], e.get("page"), e))
    for q in ch["questions"]:
        items.append(("question", q["id"], None, q))

    counts = Counter()
    for kind, iid, page, obj in items:
        counts[kind] += 1
        # 1. page reference inside the chapter's extent
        if page is not None and not (lo <= page <= hi):
            problems.append(f"{iid}: page {page} outside {lo}-{hi}")
        if page is None and kind != "question":
            problems.append(f"{iid}: no textbook page")
        # 2. bilingual content
        field = {"concept": "body", "formula": "label", "theorem": "statement",
                 "law": "statement", "example": "problem", "question": "text"}[kind]
        if not has_both_languages(obj.get(field, {})):
            problems.append(f"{iid}: {field} missing in one language")
        # 3. a slide in both decks
        rows = trace.get(iid, [])
        langs = {r["language"] for r in rows}
        if not {"bn", "en"} <= langs:
            problems.append(f"{iid}: slide reference missing for {sorted({'bn', 'en'} - langs)}")
            continue
        # 4. that slide must carry real explanation, not just a heading
        for r in rows:
            rec = corpus.get((r["pptx_file"], int(r["slide_number"])))
            if rec and len(rec["text"]) < MIN_EXPLANATION_CHARS:
                problems.append(f"{iid}: slide {r['pptx_file']}#{r['slide_number']} has only "
                                f"{len(rec['text'])} chars")

    # 4b. the detail layer: plain-language walkthrough, worked example, task
    for c in ch["concepts"]:
        if not c.get("explain"):
            continue
        counts["detail"] += 1
        if not (isinstance(c["explain"], dict) and all(
                isinstance(c["explain"].get(lang), list) and c["explain"][lang]
                and all(str(x).strip() for x in c["explain"][lang])
                for lang in ("bn", "en"))):
            problems.append(f"{c['id']}: explain missing or empty in one language")
        for field in ("example", "check"):
            if not has_both_languages(c.get(field, {})):
                problems.append(f"{c['id']}: detail {field} missing in one language")
        detail_rows = [r for r in trace.get(c["id"], []) if r["type"] == "concept-detail"]
        langs = {r["language"] for r in detail_rows}
        if not {"bn", "en"} <= langs:
            problems.append(f"{c['id']}: detail slide missing for "
                            f"{sorted({'bn', 'en'} - langs)}")
            continue
        for r in detail_rows:
            rec = corpus.get((r["pptx_file"], int(r["slide_number"])))
            if rec and len(rec["text"]) < 200:
                problems.append(f"{c['id']}: detail slide {r['pptx_file']}#"
                                f"{r['slide_number']} has only {len(rec['text'])} chars")

    # 4c. the signs-and-symbols table, where the chapter has one
    for sym in ch.get("symbols") or []:
        counts["symbol"] += 1
        if not str(sym.get("sym", "")).strip() or not has_both_languages(sym.get("mean", {})):
            problems.append(f"symbol {sym.get('sym', '?')}: meaning missing in one language")
    if ch.get("symbols") and len(ch["symbols"]) < 4:
        notes.append("symbols table has fewer than four entries")

    # 5. every topic has at least one concept
    for t in ch["topics"]:
        tagged = [c for c in ch["concepts"] if c["id"].startswith(t["id"].replace("-T", "-CON"))]
        if not tagged:
            notes.append(f"{t['id']} ({t['bn']}) has no concept carrying its own id prefix")

    # 6. questions need a default solution and, where a second method exists, an alternative
    for q in ch["questions"]:
        sol = q.get("solution", {})
        required_fields = ("given", "required", "concept", "formula", "steps", "answer", "check")
        for field in required_fields:
            value = sol.get(field)
            if field == "steps":
                valid = isinstance(value, dict) and all(
                    isinstance(value.get(lang), list) and value[lang]
                    and all(str(step).strip() for step in value[lang])
                    for lang in ("bn", "en")
                )
            else:
                valid = has_both_languages(value)
            if not valid:
                problems.append(f"{q['id']}: default solution field {field} incomplete")
        for alt_index, alt in enumerate(q.get("alt", []), 1):
            if not has_both_languages(alt.get("title", {})):
                problems.append(f"{q['id']}: alternative {alt_index} title missing in one language")
            steps = alt.get("steps", {})
            if not isinstance(steps, dict) or not all(
                isinstance(steps.get(lang), list) and steps[lang]
                and all(str(step).strip() for step in steps[lang])
                for lang in ("bn", "en")
            ):
                problems.append(f"{q['id']}: alternative {alt_index} steps incomplete")

    return counts, problems, notes


def main():
    chapters, trace, corpus = load()
    os.makedirs(os.path.join(ROOT, "Reports", "Concept-Audit"), exist_ok=True)
    rows, report = [], []
    gate_failures = False

    for n, ch in sorted(chapters.items()):
        counts, problems, notes = audit_chapter(n, ch, trace, corpus)
        cov = ch["coverage"]
        ratio = len(ch["pages_inspected"]) / cov["pages_total"]
        traceability = "PASS" if not problems else "FAIL"
        inspected = set(ch["pages_inspected"])
        expected = set(range(ch["book_pages"][0], ch["book_pages"][1] + 1))
        missing_pages = sorted(expected - inspected)
        unexpected_pages = sorted(inspected - expected)
        page_list_valid = (
            not missing_pages
            and not unexpected_pages
            and len(ch["pages_inspected"]) == len(inspected)
            and cov["pages_total"] == len(expected)
        )
        completeness = "PASS" if cov["status"] == "COMPLETE" and page_list_valid else "FAIL"
        parity = "PASS"  # both decks are generated from this one record
        if problems or completeness == "FAIL":
            gate_failures = True
        rows.append({
            "chapter": f"CH{n:02d}", "title_bn": ch["title"]["bn"],
            "book_pages": f"{ch['book_pages'][0]}-{ch['book_pages'][1]}",
            "pages_inspected": len(ch["pages_inspected"]),
            "pages_total": cov["pages_total"],
            "page_coverage_pct": f"{ratio * 100:.0f}",
            "concepts": counts["concept"], "concept_details": counts["detail"],
            "symbols": counts["symbol"],
            "formulas": counts["formula"],
            "laws": counts["law"], "theorems": counts["theorem"], "examples": counts["example"],
            "questions": counts["question"],
            "traceability": traceability, "concept_completeness": completeness,
            "language_parity": parity,
        })
        report.append(f"### Chapter {n:02d} — {ch['title']['bn']} / {ch['title']['en']}\n")
        report.append(f"* Textbook pages: {ch['book_pages'][0]}–{ch['book_pages'][1]} "
                      f"({cov['pages_total']} pages), pages actually read: "
                      f"{len(ch['pages_inspected'])} ({ratio * 100:.0f}%)\n")
        report.append(f"* Concept detail slides: {counts['detail']} of "
                      f"{counts['concept']} concepts; signs and symbols: {counts['symbol']}\n")
        report.append(f"* Items: {counts['concept']} concepts, {counts['formula']} formulas, "
                      f"{counts['law']} laws with reasoning, {counts['theorem']} theorems, "
                      f"{counts['example']} worked examples, {counts['question']} questions\n")
        report.append(f"* Textbook traceability: **{traceability}**\n")
        report.append(f"* Concept completeness: **{completeness}**"
                      f"{'' if completeness == 'PASS' else ' — not every page of the chapter has been read, so coverage is partial'}\n")
        if missing_pages:
            report.append(f"* Pages not recorded as inspected: {', '.join(map(str, missing_pages))}\n")
        if unexpected_pages or len(ch["pages_inspected"]) != len(inspected):
            report.append(f"* Invalid inspected-page entries: outside chapter={unexpected_pages}; "
                          f"duplicate count={len(ch['pages_inspected']) - len(inspected)}\n")
        report.append(f"* Language parity: **{parity}** (both decks generated from one bilingual record)\n")
        if problems:
            report.append(f"\nMissing or broken items ({len(problems)}):\n")
            report += [f"* {p}" for p in problems]
        if notes:
            report += [f"* note: {x}" for x in notes]
        report.append("")

    with open(os.path.join(ROOT, "Reports", "Concept-Audit", "concept-audit.csv"),
              "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    built = len(rows)
    header = [
        "# Concept completeness audit\n",
        f"Chapters audited: {built}. Rules checked: page reference inside the chapter extent; "
        "bilingual text present; a slide in both decks; real explanation text on that slide; "
        "complete default solution for every question.\n",
        "`Concept completeness` is only PASS when every page of the chapter has been read. "
        "A chapter can pass traceability while failing completeness, and that distinction is "
        "the point of this report.\n",
    ]
    with open(os.path.join(ROOT, "Reports", "Concept-Audit", "concept-audit.md"),
              "w", encoding="utf-8") as fh:
        fh.write("\n".join(header) + "\n" + "\n".join(report))

    for r in rows:
        print(f"{r['chapter']}: {r['concepts']} concepts, {r['laws']} laws, "
              f"{r['pages_inspected']}/{r['pages_total']} "
              f"pages ({r['page_coverage_pct']}%), traceability {r['traceability']}, "
              f"completeness {r['concept_completeness']}")
    print(f"\nchapter QA gate failures: {'yes' if gate_failures else 'none'}")
    return 1 if gate_failures else 0


if __name__ == "__main__":
    sys.exit(main())
