# Project context

Read this before touching anything. It describes what exists, how it is built,
and where the work stands at commit `HEAD` of `main`.

## 1. What the project is

A bilingual (Bangla / English) PowerPoint teaching system for the whole NCTB
Class 9–10 **General Mathematics** textbook: 17 chapters × 2 languages, with
textbook-wording concept slides, a teaching slide per concept, laws with
reasoning, formulas, theorems and proofs, worked examples, exercise questions
with solutions and alternative methods, board MCQs/CQs with verified tags, and
revision material. The specification is `MASTER_PROJECT_SPECIFICATION.md`.

## 2. Pipeline

```
Data/chapters/chNN.json      concepts, theorems, formulas, examples, questions, summary
Data/laws/chNN.json          laws with reasoning (merged by attach_laws)
Data/details/chNN.json       one teaching slide per concept (merged by attach_details)
Data/symbols/chNN.json       signs-and-symbols table
        │
        ▼  Scripts/generation/build_all.py  (--chapters N[,M])
Scripts/lib/deck.py          theme, write() with script-split runs, tables, figures
Scripts/lib/figures.py       figure primitives from concept["figure"]
Scripts/lib/animation.py     <p:timing> on-click sequences
Scripts/generation/chapter_builder.py   slide assembly, pagination, question blocks
        │
        ▼
PPTX/Bangla/Chapter-NN-Bangla.pptx   PPTX/English/Chapter-NN-English.pptx
        │
        ▼
Data/corpus/*, Data/traceability.csv, Reports/*, MASTER_PROGRESS_TRACKER.*
```

Build one chapter with `python Scripts/generation/build_all.py --chapters 11`;
it also rewrites traceability rows for the chapters it touches (merging, never
wiping the others).

## 3. What the deck of a chapter contains, in order

Cover · navigation · contents · chapter divider · introduction and objectives ·
signs-and-symbols table · prerequisites · concept slides (textbook wording) ·
concept-detail teaching slides · laws ("at a glance" table + one slide per law) ·
formulas · theorems with proofs · worked examples (paginated six steps per
slide) · exercise questions with step solutions, alternative solutions and the
answer · assessment ("check yourself") · mistakes · summary · sources · end.

Question flow is always: question slide → step-by-step solution → alternative
solution (1..n) → back to the main solution. A language switch sits on every
slide, and the two languages are separate files, so sequential navigation can
never leak across editions.

## 4. Validation that exists

| Script | What it proves |
|---|---|
| `Scripts/validation/check_layout.py` | no text overflows its frame, using font metrics |
| `Scripts/validation/validate_decks.py` | overlap, spill, bounds, slide parity bn/en, link targets |
| `Scripts/validation/audit_links.py` | raw OOXML hyperlink r:ids resolve |
| `Scripts/validation/audit_concepts.py` | every concept/formula/theorem/example/question has a page, both languages and a slide with enough text |
| `Scripts/validation/audit_duplicates.py` | one canonical deck per chapter per language |
| `Scripts/validation/audit_text.py` | no foreign-script characters in Bangla strings |
| `Scripts/validation/build_coverage.py` | rewrites `coverage.csv` from the JSON |
| `Scripts/validation/build_progress.py` | rewrites `SYLLABUS_PROGRESS.md` |
| `Scripts/validation/build_docs.py` | rewrites the trackers, `TEXTBOOK_COVERAGE.csv`, `GITHUB_CHANGELOG.md` |
| `Tests/test_math.py` | 16 symbolic checks of deck mathematics |

Run order after any data change:
`build_all.py` → `check_layout.py` → `validate_decks.py` → `build_corpus.py` →
`audit_concepts.py` → `audit_duplicates.py` → `audit_links.py` →
`audit_text.py` → `build_coverage.py` → `build_progress.py` → `build_docs.py`.

## 5. Verified state at this checkpoint

- 17/17 chapters page-complete, 344/344 textbook pages recorded as read.
- 302 concepts, 136 laws, 36 theorems, 147 worked examples, 240 stored
  questions of which **55 carry a board tag read from a printed page**.
- 34 decks, bn/en parity PASS on all 17 chapters.
- 0 layout overflows, 0 structural problems, 0 QA gate failures, 0 broken links
  (14,856 internal + 4,506 external), 0 foreign-script hits, 16/16 math tests.

Board-attributed counts per chapter: 1:1, 2:2, 3:2, 4:2, 7:11, 8:6, 9:11, 11:4, 12:1, 13:2, 16:13 (school-paper items for 5 and 6 are `model_question`, not board);
chapters 1, 4, 5, 6, 10, 12, 13, 14, 15, 17 have none — the Udvash bank has no
question section for them.

## 6. Technical decisions worth remembering

- **Fonts by script.** `deck.write()` splits every string into Bengali
  (Nirmala UI / Noto Sans Bengali), Latin (Calibri) and math (Cambria Math)
  runs, and turns `² ³ ¹` style characters into real superscript runs. Never
  type Unicode superscript letters (`ᵐ ⁿ`) or `x̄`.
- **Glyph whitelist.** `• × « » → ∴ ⇒ ≠ ≤ ≥ √ π θ ∠ △ ²` are safe; `♦ ⁻ ⁴⁄ 〜`
  are not. `audit_text.py` catches stray CJK/Devanagari punctuation.
- **Question card** is 11.6 × 2.32 in at 18 pt: about 235 characters fit, so a
  three-statement MCQ stem is fine and `check_layout.py` is the arbiter.
- **Pagination parity.** Example steps paginate six per slide; Bangla and
  English step lists must have equal length or the slide counts diverge and
  `validate_decks.py` fails parity.
- **`alt` needs `answer`.** The builder backfills `alt["answer"]` for questions
  but the law/detail blocks do not — always set both.
- **Board attribution schema.** `source.type = "board"` plus `ref` (short printed
  tag), `board` (full board-year list), `year` (a string when exactly one year
  is printed, else `null`), `book_page`, `pdf_page`, `verified: true`.
- **Rejected items stay rejected.** Chapter-8 ids skip `CH08-Q0009` on purpose;
  do not fill the gap.

## 7. Environment

`pymupdf`, `Pillow`, `python-pptx`, `sympy` are **not** guaranteed to survive
between sessions — reinstall before a long run. LibreOffice is **absent**, so
no rendered visual pass is possible here; layout is verified with font metrics
and `render_preview.py` only. Always state that rather than implying a render
check.

## 8. GitHub discipline

Branch `main` only, no pull requests, no force-push. Each batch: update data →
build → gates → regenerate trackers → update the knowledge-base documents that
changed → one commit → push → verify `origin/main` shows the commit.
