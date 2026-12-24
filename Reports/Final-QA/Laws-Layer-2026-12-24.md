# Laws and reasoning layer — 24 December 2026

**Scope.** This report covers the derivation layer added on top of the existing
concept inventory: `Data/laws/ch01.json` … `ch17.json`, the slide type that
renders it, and the gate that checks it. It does not re-audit textbook page
coverage, which is unchanged (212 / 344 pages, 9 chapters complete).

## What was added

| Item | Count |
|---|---:|
| Chapters with a law layer | 17 |
| Laws | 115 |
| Law slides (both editions) | 230 |
| "At a glance" summary slides | 35 |
| Traceability rows for laws | 115 × 2 = 230 |
| Slides per deck before → after | e.g. ch04 71 → 82, ch16 101 → 114 |
| Total indexed slides | 1,688 → 2,378 |

Every law is a bilingual record with seven fields:

```json
{
  "id": "CH08-L003", "page": 158, "topic": "CH08-T02",
  "title":      {"bn": "…", "en": "…"},
  "statement":  {"bn": "…", "en": "…"},
  "expr":       "∠BOC = ২∠BAC",
  "why":        {"bn": ["step", "step", "step"], "en": ["…"]},
  "condition":  {"bn": "…", "en": "…"},
  "example":    {"bn": "…", "en": "…"},
  "pitfall":    {"bn": "…", "en": "…"}
}
```

`why` is the part that was missing from the decks: a numbered derivation, not a
paraphrase. Where the textbook itself proves the result (indices, logarithms,
circle theorems, Pythagoras) the steps follow the textbook's argument; where the
textbook states a formula without a proof (Heron, regular polygon, grouped
median) the steps are written for this deck and are labelled as such.

## Distribution by chapter

| Ch | Topic area | Laws |
|---|---|---:|
| 01 | Real numbers | 6 |
| 02 | Sets and functions | 5 |
| 03 | Algebraic expressions | 6 |
| 04 | Exponents and logarithms | 9 |
| 05 | Equations in one variable | 6 |
| 06 | Lines, angles and triangles | 5 |
| 07 | Practical geometry | 6 |
| 08 | Circle | 8 |
| 09 | Trigonometric ratios | 6 |
| 10 | Distance and elevation | 4 |
| 11 | Ratio and proportion | 8 |
| 12 | Simultaneous equations | 6 |
| 13 | Finite series | 9 |
| 14 | Ratio, similarity, symmetry | 5 |
| 15 | Area theorems and constructions | 7 |
| 16 | Mensuration | 11 |
| 17 | Statistics | 8 |
| | **total** | **115** |

## Verification actually run

| Check | Command | Result |
|---|---|---|
| Text fit (font metrics) | `check_layout.py` | 0 overflowing frames across 34 decks |
| Overlap, spill, bounds, parity, link targets | `validate_decks.py` | 0 problems, 17/17 parity PASS |
| Law traceability and real explanation text | `audit_concepts.py` | traceability PASS 17/17 |
| Duplicate decks | `audit_duplicates.py` | 0 duplicates, 0 naming problems |
| Hyperlinks | `audit_links.py` | 7,488 internal / 2,378 external, 0 broken |
| Foreign script (Devanagari / CJK / stray Latin-script words) | `audit_text.py` | 0 hits over 34 files |
| Corpus re-export from the PPTX files | `build_corpus.py` | 2,378 slides, 5,788 terms |

Page-coverage completeness still fails for eight chapters (1, 2, 3, 6, 9, 11, 12,
14) because not every page of those chapters has been read from the scanned
textbook. That is reported, not hidden.

## Deliberate limits

* No law cites a textbook page that has not been read. Each law's `page` is the
  page of the formula or concept record it derives from.
* No new question, board name, year or mark was invented.
* Law formulas are language-neutral (`A`, `P`, `S`, `V`, `d`, `mean`, `median`,
  `mode`) so the same expression is correct in both editions.
* A visual render was **not** re-run: LibreOffice is not installed in this
  environment. Layout was checked with the font-metric engine and the
  approximate preview renderer only.
