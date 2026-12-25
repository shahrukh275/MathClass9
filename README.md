# MathClass9 — SSC 2027 General Mathematics, bilingual teaching decks

This repository contains one NCTB Class 9–10 General Mathematics PowerPoint
deck per chapter in Bangla and English, generated from bilingual chapter data.
**Coverage is now complete against the textbook's body pages.** The audit
records 17 chapters, 34 decks and 4,450 slides (2,225 per language), every
page of all 17 chapter extents read (344/344), `audit_concepts.py` reporting no gate failures, and both
decks of every chapter matching slide-for-slide. Evidence:
[All-Chapters-Complete-2026-12-25.md](Reports/Final-QA/All-Chapters-Complete-2026-12-25.md)
and `Reports/Textbook-Coverage/coverage.csv`. The textbook PDF is not
committed here, and the 2025 reprint for academic year 2026 has not been
confirmed as the official SSC 2027 edition.

---

## Project state and knowledge base

Start with [PROJECT_CONTEXT.md](PROJECT_CONTEXT.md) (architecture, verified
state, technical decisions) and
[MASTER_PROJECT_SPECIFICATION.md](MASTER_PROJECT_SPECIFICATION.md) (the full
requirement set). Everything else that records state:

| Document | What it answers |
|---|---|
| [MASTER_PROGRESS_TRACKER.md](MASTER_PROGRESS_TRACKER.md) / [.csv](MASTER_PROGRESS_TRACKER.csv) | per-chapter and deliverable-wise status |
| [SYLLABUS_PROGRESS.md](SYLLABUS_PROGRESS.md) | counts generated from the chapter JSON |
| [TEXTBOOK_COVERAGE.csv](TEXTBOOK_COVERAGE.csv) | pages read per chapter |
| [QUESTION_BANK_INDEX.md](QUESTION_BANK_INDEX.md) | which bank items are in which chapter, with printed tags |
| [SOURCE_REFERENCES.md](SOURCE_REFERENCES.md) | every source and what was actually done to it |
| [MATHEMATICAL_VERIFICATION_REPORT.md](MATHEMATICAL_VERIFICATION_REPORT.md) | what was recomputed, what was caught, what is still unverified |
| [POWERPOINT_QA_REPORT.md](POWERPOINT_QA_REPORT.md) | gate results, deck inventory, what is NOT tested |
| [UNRESOLVED_ISSUES.md](UNRESOLVED_ISSUES.md) | defects, coverage limits, open gaps |
| [NEXT_EXECUTION_TASKS.md](NEXT_EXECUTION_TASKS.md) | the ordered backlog |
| [GITHUB_CHANGELOG.md](GITHUB_CHANGELOG.md) | recent commits |

Current numbers: 302 concepts · 136 laws · 36 theorems · 147 worked examples ·
233 stored questions of which **51 carry a board tag read from a printed page** ·
344/344 textbook pages · 0 layout overflows · 0 structural problems · 0 broken
links · bn/en parity PASS on all 17 chapters. Animation playback and a rendered
visual pass are **not tested** (no PowerPoint or LibreOffice in the build
container).

---

## Get the decks

| Chapter | Bangla | English |
|---------|--------|---------|
| 01 বাস্তব সংখ্যা / Real Numbers | [Chapter-01-Bangla.pptx](PPTX/Bangla/Chapter-01-Bangla.pptx) | [Chapter-01-English.pptx](PPTX/English/Chapter-01-English.pptx) |
| 02 সেট ও ফাংশন / Sets and Functions | [Chapter-02-Bangla.pptx](PPTX/Bangla/Chapter-02-Bangla.pptx) | [Chapter-02-English.pptx](PPTX/English/Chapter-02-English.pptx) |
| 03 বীজগাণিতিক রাশি / Algebraic Expressions | [Chapter-03-Bangla.pptx](PPTX/Bangla/Chapter-03-Bangla.pptx) | [Chapter-03-English.pptx](PPTX/English/Chapter-03-English.pptx) |
| 04 সূচক ও লগারিদম / Exponents and Logarithms | [Chapter-04-Bangla.pptx](PPTX/Bangla/Chapter-04-Bangla.pptx) | [Chapter-04-English.pptx](PPTX/English/Chapter-04-English.pptx) |
| 05 এক চলকবিশিষ্ট সমীকরণ / Equations in One Variable | [Chapter-05-Bangla.pptx](PPTX/Bangla/Chapter-05-Bangla.pptx) | [Chapter-05-English.pptx](PPTX/English/Chapter-05-English.pptx) |
| 06 রেখা, কোণ ও ত্রিভুজ / Lines, Angles and Triangles | [Chapter-06-Bangla.pptx](PPTX/Bangla/Chapter-06-Bangla.pptx) | [Chapter-06-English.pptx](PPTX/English/Chapter-06-English.pptx) |
| 07 ব্যবহারিক জ্যামিতি / Practical Geometry | [Chapter-07-Bangla.pptx](PPTX/Bangla/Chapter-07-Bangla.pptx) | [Chapter-07-English.pptx](PPTX/English/Chapter-07-English.pptx) |
| 08 বৃত্ত / Circle | [Chapter-08-Bangla.pptx](PPTX/Bangla/Chapter-08-Bangla.pptx) | [Chapter-08-English.pptx](PPTX/English/Chapter-08-English.pptx) |
| 09 ত্রিকোণমিতিক অনুপাত / Trigonometric Ratios | [Chapter-09-Bangla.pptx](PPTX/Bangla/Chapter-09-Bangla.pptx) | [Chapter-09-English.pptx](PPTX/English/Chapter-09-English.pptx) |
| 10 দূরত্ব ও উচ্চতা / Distance and Elevation | [Chapter-10-Bangla.pptx](PPTX/Bangla/Chapter-10-Bangla.pptx) | [Chapter-10-English.pptx](PPTX/English/Chapter-10-English.pptx) |
| 11 বীজগাণিতিক অনুপাত ও সমানুপাত / Algebraic Ratio and Proportion | [Chapter-11-Bangla.pptx](PPTX/Bangla/Chapter-11-Bangla.pptx) | [Chapter-11-English.pptx](PPTX/English/Chapter-11-English.pptx) |
| 12 দুই চলকবিশিষ্ট সরল সহসমীকরণ / Simple Simultaneous Equations in Two Variables | [Chapter-12-Bangla.pptx](PPTX/Bangla/Chapter-12-Bangla.pptx) | [Chapter-12-English.pptx](PPTX/English/Chapter-12-English.pptx) |
| 13 সসীম ধারা / Finite Series | [Chapter-13-Bangla.pptx](PPTX/Bangla/Chapter-13-Bangla.pptx) | [Chapter-13-English.pptx](PPTX/English/Chapter-13-English.pptx) |
| 14 অনুপাত, সদৃশতা ও প্রতিসমতা / Ratio, Similarity and Symmetry | [Chapter-14-Bangla.pptx](PPTX/Bangla/Chapter-14-Bangla.pptx) | [Chapter-14-English.pptx](PPTX/English/Chapter-14-English.pptx) |
| 15 ক্ষেত্রফল সম্পর্কিত উপপাদ্য ও সম্পাদ্য / Area Related Theorems and Constructions | [Chapter-15-Bangla.pptx](PPTX/Bangla/Chapter-15-Bangla.pptx) | [Chapter-15-English.pptx](PPTX/English/Chapter-15-English.pptx) |
| 16 পরিমিতি / Mensuration | [Chapter-16-Bangla.pptx](PPTX/Bangla/Chapter-16-Bangla.pptx) | [Chapter-16-English.pptx](PPTX/English/Chapter-16-English.pptx) |
| 17 পরিসংখ্যান / Statistics | [Chapter-17-Bangla.pptx](PPTX/Bangla/Chapter-17-Bangla.pptx) | [Chapter-17-English.pptx](PPTX/English/Chapter-17-English.pptx) |

## Textbook

Bangla edition, official government distribution, verified 2026-12-24:

* **Direct PDF (verified, `200 application/pdf`):**
  https://drive.egovcloud.gov.bd/index.php/s/HwrCrAtDhb9K484/download
* **Google Drive viewer (partially verified):**
  https://drive.google.com/file/d/1IuuYwHXUpTGHOpumKq-x6Th4h2xf1b9s/view
* 362 pages, scanned images, SHA-256
  `6131d29fe293e9ad88d6a78812b24bed2a457efead895aa0e3ba2885cb0595cb`

English edition (390 pages, different pagination):
https://drive.egovcloud.gov.bd/index.php/s/xRY6S1rHN20EoMR/download

Full records, including what failed to resolve: [Resources/Book-Download-Directory.csv](Resources/Book-Download-Directory.csv),
[Link-Verification-Report.md](Resources/Link-Verification-Report.md).

Every page reference in this repository is to the **Bangla** edition, where the
map `book page = PDF page − 5` was checked against the printed folios.

---

## What is inside each deck

Each chapter deck is built from `Data/chapters/chNN.json` and follows the same
teaching order, in this order, for every topic:

1. cover → contents → learning outcomes → prerequisites
2. a **signs and symbols** table: the notation the chapter actually uses, with
   its meaning in one line each
2b. topic divider → concept map for the topic
3. concept slides: one slide per textbook concept, each carrying
   `CHnn-CONnnn`, its textbook page, and the textbook wording
3b. a **concept detail** slide directly after it: the same idea explained in
   plain language in two numbered steps, one worked micro-example, one task for
   the student, and a note that says which of the two slides is textbook wording
4. formulas / theorems, with the conditions under which they apply
4b. a **laws and reasoning** block: an "at a glance" table, then one slide per
   law carrying the statement, the formula, the step-by-step reason it is true,
   when it applies, a numeric check and the usual mistake
5. worked textbook examples, step by step
6. common mistakes and misconceptions
7. concept-check questions with answers
8. practice questions → full solution → alternative solution (every one of the
   114 questions carries a second, genuinely different method)
9. summary, references, and a self-documenting system slide

### The concept detail layer

A textbook sentence is a definition, not a lesson. Every one of the 228 concepts
therefore has a second slide from `Data/details/chNN.json`, so each idea is met
twice: first in the textbook's wording, then in teaching language.

| Part | What it holds |
|------|---------------|
| Why and how, step by step | two numbered steps that explain *why* the statement is true, not what it says |
| Example | one short numeric or geometric instance worked out |
| Your turn | one task with its answer, so the student checks understanding immediately |

The slide is labelled as added support: the textbook wording stays on the slide
before it, untouched. `Scripts/validation/audit_concepts.py` fails a chapter when
a detail slide is missing in either language, when `explain`/`example`/`check`
lacks one language, or when the rendered detail slide carries fewer than 200
characters of text.

### The laws and reasoning layer

A formula list is not teaching. Every chapter therefore carries a separate
derivation layer in `Data/laws/chNN.json` — 115 laws in total — and each law
gets its own slide in both editions, laid out in the same six parts:

| Part | What it holds |
|------|---------------|
| What the law says | the rule in one sentence, in the textbook's own terminology |
| Formula | the expression, language-neutral (`A = ½ × b × h`, `aᵐ × aⁿ = aᵐ⁺ⁿ`) |
| Why it is true | the derivation in 3–5 numbered steps, not a restatement |
| When it applies | the conditions, exclusions and degenerate cases |
| Checked with numbers | one numeric substitution that can be verified by hand |
| Watch out | the mistake students actually make |

The reasoning is written for this deck and is labelled as such on the "at a
glance" slide; the page badge on each law slide is the textbook page that states
the result. Nothing in the layer claims to be quoted textbook wording.

Example, chapter 8: `CH08-L003` states *the central angle is twice the inscribed
angle*, proves it by splitting `∠BOC` with the radius through the vertex and
using the isosceles triangle and its exterior angle, then checks 35° → 70° and
warns that the relation is not the other way round.

Navigation is real: every slide carries `« Prev`, `Next »` and `Index`
hyperlinks to specific slides, the header language badge jumps to the same
chapter in the other language, and each question slide has an
**"Open the solution →"** button so students can attempt it first. All three are
internal or cross-file hyperlinks, verified by script — no decorative buttons.

Every slide's footer shows the textbook page it comes from.

## Machine-readable corpus

The decks declare in their document properties that their lexical and symbolic
content is machine-readable, and it is:

| File | What it holds |
|------|---------------|
| `Data/corpus/corpus.jsonl` | one JSON object per text-bearing slide: `slide_id` (`CHnn-LL-Snnn`), chapter, language, deck, slide number, heading, full text, math symbols used |
| `Data/corpus/lexical_index.json` | term → list of slide ids (Bengali digits normalised to ASCII so `২০২৭` and `2027` meet) |
| `Data/corpus/symbolic_index.json` | math symbol (`=`, `√`, `∪`, `∈`, `⟹`, `²`, …) → list of slide ids |
| `Data/corpus/manifest.json` | per-deck SHA-256, slide counts, and the schema of the three files above |
| `Data/traceability.csv` | `chapter, item_id, type, textbook_page, pptx_file, slide_number, language, status` |

The corpus is exported from the **generated PPTX files**, not from the source
JSON, so it cannot drift from what is shipped. Rebuild with:

```bash
python Scripts/generation/build_corpus.py
```

---

## How it is built

```bash
python Scripts/generation/build_all.py            # all chapters, both languages
python Scripts/generation/build_all.py --chapters 3
python Scripts/generation/build_corpus.py          # corpus + indexes
python Scripts/validation/check_layout.py          # glyph-metric text fit
python Scripts/validation/validate_decks.py        # overlap / spill / parity / links
python Scripts/validation/render_preview.py PPTX/Bangla/Chapter-01-Bangla.pptx 1,2,6
```

| Path | Role |
|------|------|
| `Data/chapters/chNN.json` | the single source of truth for a chapter, in both languages |
| `Data/laws/chNN.json` | the derivation layer: laws with statement, formula, reasoning, conditions, numeric check and pitfall |
| `Scripts/lib/theme.py` | colours, geometry, fonts |
| `Scripts/lib/deck.py` | slide primitives, two-pass navigation, hyperlink resolution |
| `Scripts/generation/chapter_builder.py` | chapter JSON → slide sequence |
| `Scripts/validation/check_layout.py` | measures wrapped text with the bundled fonts and reports any frame that needs more room than it has |
| `Scripts/validation/validate_decks.py` | card overlap, text spilling out of cards, out-of-bounds shapes, missing link targets, language parity |
| `Scripts/validation/render_preview.py` | approximate PNG previews for eyeballing a deck without an office suite |

Generation is idempotent: one canonical file per chapter per language, rewritten
in place. There are no `final-2`, `copy` or `updated` variants anywhere.

### Why the content database is bilingual

Every string is a `{"bn": …, "en": …}` pair in one file, and the builder emits
both decks from that one record. This provides structural parity, not an
independent review of translation accuracy. The current corpus manifest records
equal slide counts in both languages for all 17 chapters.

### Fonts and how a run picks one

Every run is split by script and by glyph coverage, because no single font in
this project has all the glyphs and PowerPoint's silent substitution is not
something to rely on:

| Run content | Font | Why |
|-------------|------|-----|
| Bengali script, in either edition | Nirmala UI | the Bangla body face; an English deck still carries Bengali runs (the `বাংলা` switch badge, Bengali terms inside a formula) |
| Latin letters, digits, ordinary punctuation in a Bangla deck | Calibri | keeps `x`, `12` and `(` visually separate from Bengali |
| Mathematical notation (`∅ ∈ ∉ ∪ ∩ ⊂ ⊆ ∴ → √ ≠ ≤ ≥ ± ✓ ⟹ ⟺`) | Cambria Math | the Bangla face has no glyph for U+2205, U+222A, U+27F9 and friends |
| Everything in an English deck | Calibri (Cambria Math for the notation above) | |

Superscripts are **real superscript runs** (`baseline="30000"`, 72% size), not
Unicode superscript characters. A preview render showed `aᵐ × aⁿ` collapsing
into empty boxes because U+1D50 and U+207F are missing from the Bangla face; the
decks now store `a` + superscript `m`, which renders identically everywhere and
is also better typography.

Bengali digits are used in Bangla decks (`পৃষ্ঠা ২`, `২০২৭`), Latin digits in
English decks.

Validation fonts: `Assets/Fonts/NotoSansBengali.ttf` and
`Assets/Fonts/Carlito-Regular.ttf`, both metric-compatible with the faces the
decks name.

---

## What is and is not done

Honest status, as of the last commit.

### Done

* The earlier project audit records the official textbook as acquired, identified,
  hashed and page-mapped (362 pp); the PDF is not committed here.
* 17-chapter structure read from the contents pages: `Data/textbook_meta.json`.
* All 17 chapters built in both editions: 72 topics, 228 concepts, 122 formulas,
  28 theorems, 94 worked examples and 114 questions — every question with a full
  default solution and, where a second method exists, an alternative solution
  (57 alternatives); these are recorded items, not evidence that all textbook
  material is covered.
* 115 laws with full reasoning across the 17 chapters (`Data/laws/chNN.json`),
  each rendered as its own slide in both decks, plus one "at a glance" table per
  chapter. This is the derivation layer: statement → formula → why it is true →
  when it applies → numeric check → the mistake students make.
* 34 canonical decks and 2,982 slides are recorded in the current corpus
  manifest. `check_layout.py`, `validate_decks.py`, `audit_links.py` and
  `audit_text.py` all pass on this set.
* Corpus, lexical index, symbolic index, per-deck hashes.
* Per-item traceability: 1,418 rows in `Data/traceability.csv` — concepts,
  formulas, laws, theorems, examples and questions, each mapped to a slide in
  both decks.
* Concept completeness audit (`Scripts/validation/audit_concepts.py`) that fails
  a chapter when an item — concept, formula, law, theorem, example or question —
  lacks a page, a bilingual text, a slide in either deck, or real explanation
  text on that slide.
* Symbolic verification: `python Tests/test_math.py` reports 16/16 checks
  passing on the current data.
* Historical LibreOffice render evidence is retained in
  `Reports/Final-QA/Render-Check.md`; it predates the current 1,688-slide set and
  is not a fresh render pass for these decks.
* Geometric figure engine (`Scripts/lib/figures.py`): native PowerPoint shapes for
  triangles, circles, chords, labelled points, right-angle markers and angle arcs,
  specified in normalised coordinates inside the content JSON.

### Rendering

The decks were rendered for the first time on this revision (LibreOffice Impress →
PDF → inspected page images). That caught four defects the file-level validators
could not see: the language-switch button's label was painted in the theme's link
colour and was unreadable on teal; solution-step panels were fixed-height and left
half empty; the "view alternative solution" button floated away from the answer it
belongs to; and the formula slide repeated its section name in both the kicker and
the title. All four are fixed.

### Not done yet

* **Textbook coverage is complete as recorded, not as rendered.** Every page of
  every chapter extent is listed in `pages_inspected` and the coverage gate
  passes; but no PDF render of the finished decks was produced in this checkout
  (LibreOffice is unavailable), so page-level layout is verified by the
  font-metric engine and the OOXML validators only.
* **Animations have not been played back.** On-click build behaviour is emitted
  by the builder; there is no automated animation test in this repository.
* **Six board questions are now attributed, the rest are not.** The Udvash SSC
  2026 question bank was downloaded, read and indexed
  (`QUESTION_BANK_INDEX.md`); twelve questions now carry the board tag and year exactly as
  that book prints them, with the book and PDF page recorded (chapters 3, 11 and
  17). The other 173 are textbook-exercise, model or board-pattern items and must
  not be presented as past board questions.
* Chapter cross-checking against the English edition (390 pp, different
  pagination) has not been done.

### Deliberate design decisions worth flagging

* **Recurring decimals are written in expanded form** (`0.4747…`, `2.13535…`),
  not with the textbook's overdot, after a preview render showed the combining
  dot U+0307 collapsing and turning `0.4̇7̇` into `0.47`. The notation itself is
  still taught, in words, on the concept slide that introduces it.
* **No emoji, no decorative glyphs.** Bullets and buttons use `•`, `×`, `«`,
  `»`, `→`, which every target font has. An earlier version used emoji arrows
  and they degraded into boxes.
* **Concepts are never presented as NCTB wording unless they are.** Each concept
  slide reproduces the textbook's own definitions and rules; supplementary
  explanations are marked as such in the content file.

---

## Reports

* [Reports/Textbook-Coverage/coverage.csv](Reports/Textbook-Coverage/coverage.csv) — pages inspected vs chapter extent, per chapter
* [Reports/Final-QA/Status-after-Ch08-Ch16-Ch17.md](Reports/Final-QA/Status-after-Ch08-Ch16-Ch17.md) — current measured status and remaining gaps
* [Reports/Final-QA/Current-Status-2026-12-24.md](Reports/Final-QA/Current-Status-2026-12-24.md) — earlier snapshot from the same day, before chapters 8, 16 and 17 were rebuilt
* [Resources/Source-Register.csv](Resources/Source-Register.csv) — every source URL with its measured HTTP status, refreshed by `Scripts/validation/check_sources.py`
* [Reports/Final-QA/QA-Report.md](Reports/Final-QA/QA-Report.md) — historical validation notes; older sections are superseded by the current status report
* [Resources/Link-Verification-Report.md](Resources/Link-Verification-Report.md) — link status with the actual HTTP results

## Licence and attribution

Mathematics content follows the NCTB Class 9–10 General Mathematics textbook,
published by the National Curriculum and Textbook Board, Bangladesh, and
distributed free of charge. The textbook PDFs are **not** redistributed here;
only official source links, page counts and hashes are recorded. Slide
composition, generator code and English translation are this repository's own
work.