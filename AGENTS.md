# Repository notes for future sessions

## What this is
Bilingual (Bangla/English) slide decks for the NCTB Class 9-10 General
Mathematics textbook, generated from `Data/chapters/chNN.json` by
`Scripts/generation/build_all.py`. The repository has decks for all 17 chapters
in both languages. **All 17 chapters now record complete page coverage**
(344/344 body pages, `audit_concepts.py` reports no gate failures as of
2026-12-25). Coverage is still only as good as the pages that were actually
read: the page list in each `Data/chapters/chNN.json` is the evidence, so check
`pages_inspected` before repeating the claim.

## The one hard constraint you cannot engineer around
The referenced textbook PDFs are **scanned images with no text layer** (Bangla
362 pp, English 390 pp). The PDFs are not included in the repository. Every
concept must be read from rendered page images when the textbook files are
available:

```bash
python -c "
import pymupdf; d=pymupdf.open('.tmp/nctb_bn.pdf')
d[110].get_pixmap(dpi=132).save('.tmp/pages/p111.png')"
```

Then view the PNG. `book page = pdf page − 5` (Bangla edition; verified pp. 1-8).
Never write a textbook page reference you have not looked at.

## Per-chapter workflow
1. Render and read the pages you are going to teach (typically 3-8 pages for a
   first pass; record every page you read in `pages_inspected`).
2. Write `Data/chapters/chNN.json` — see ch03/ch05 for the shape. Every string is
   `{"bn": ..., "en": ...}`. Every concept needs `id`, `kind`, `page`, `title`,
   `body` reproducing the textbook's own wording.
3. `python Scripts/generation/build_all.py --chapters N`
4. `python Scripts/validation/check_layout.py && python Scripts/validation/validate_decks.py`
5. `python Scripts/generation/build_corpus.py` (corpus is exported from the PPTX,
   so it must run after every build)
6. Update `Reports/Textbook-Coverage/coverage.csv` and the QA report counts.

## Rules that matter
* Never invent a board question, board name, year, mark or page number. If a
  question is not from the textbook, mark it `board_pattern` with
  `verified: false` and no attribution.
* Never claim a deck is complete when `coverage.status` is `PARTIAL`. The deck
  itself names its own gap on the exercise slide — keep doing that.
* No emoji or exotic glyphs in slide text: they render as boxes. Use `•  ×  «  »
  →` only.
* Text runs are split by script and glyph coverage in `deck.write()`
  (Bengali → Nirmala UI, Latin → Calibri, math notation → Cambria Math,
  superscripts → real `baseline` runs). Do not re-introduce Unicode superscript
  characters such as `ᵐ ⁿ ⁰`.

## Validation that exists
`check_layout.py` (font-metric text fit), `validate_decks.py` (overlap, spill,
bounds, parity, link targets), `audit_links.py` (raw OOXML hyperlinks),
`audit_duplicates.py` (one canonical deck per chapter per language),
`render_preview.py` (approximate PNGs; it ignores vertical anchors and cannot
draw superscripts, so do not "fix" a deck based on it alone).

## Known environment limits
Rendering was recorded in the historical `Reports/Final-QA/Render-Check.md`;
rerun it in the current environment before claiming a fresh render pass. The
required Python packages may not be installed in a new checkout.
Use Python's `zipfile` module for archive inspection if `unzip` is unavailable.


## Notes added after chapters 11–13 and 17

* **Formula slides paginate by four.** A chapter with eight formulas used to
  squash every card; `chapter_builder.py` now splits them into groups of four and
  titles the later slides "(চলবে) / (continued)".
* **Traceability covers every item type.** `build_all.py` writes rows for
  concepts, formulas, theorems, examples and questions, and *merges* with the
  existing CSV so `--chapters N` never wipes the other chapters.
* **`Scripts/validation/audit_concepts.py`** is the gate that matters: it fails a
  chapter when an item has no page in the chapter extent, one language missing, no
  slide in either deck, or under 120 characters of text on that slide. Run it after
  every build. It reports `completeness` separately from `traceability` so a
  half-read chapter can never be called finished.
* **`Tests/test_math.py`** checks the deck mathematics symbolically with SymPy
  (identities, solutions, series sums). SymPy symbols are declared `positive=True`
  by default there — use fresh unconstrained symbols when a solution can be
  negative, or `solve` silently returns an empty list.
* **Coverage was still partial when this note was written.** As of 2026-12-25
  all 17 chapters record every page of their extent; see
  `Reports/Final-QA/All-Chapters-Complete-2026-12-25.md`.


## Rendering and figures

* LibreOffice was used for an earlier render report, but do not assume it is
  installed in a new checkout; check `soffice` before rerunning render validation.
* `python Scripts/validation/render_check.py` renders every deck, compares page
  count to slide count, and flags text outside the page or colliding blocks. Run it
  after any layout change — it catches what `check_layout.py` cannot.
* Bengali must be installed for the renderer: `fc-cache` after copying
  `Assets/Fonts/NotoSansBengali.ttf` into `~/.fonts`, or the PDF shows boxes.
* Hyperlinks on a *run* get repainted in the theme's link colour by the renderer,
  which turned the white "English" button label navy. Attach external links to the
  **shape** (`shape.click_action.hyperlink.address`) instead.
* Figure specs live in the content JSON as `concept["figure"] = {"prims": [...],
  "caption": {"bn": ..., "en": ...}}` and are drawn by `Scripts/lib/figures.py`.
  Coordinates are normalised to the figure box. `circle.r` is a fraction of the
  *shorter* side, so put circle geometry in a square box. `build_freeform` needs
  `scale=1.0` when the coordinates are already EMU.

## Adding a chapter (checklist that works)

1. `pymupdf.open('.tmp/nctb_bn.pdf')`, page N is at index `N + 5 - 1` (5 front-matter
   pages), render at 120 dpi, and read the page image before writing anything.
2. Build the JSON with `.tmp/ch06_parts.py`-style scripts: **very long `cat` heredocs
   silently fail in this environment** — write the record through `file_editor` in
   chunks of a few concepts, or a builder script that appends to a dict.
3. Theorem schema: `number`/`title`, `statement`, `given`, `proof` (per-language
   list), `corollaries`, `figure`. Concept and theorem figures both use
   `{"prims": [...], "caption": {...}}`.
4. Rebuild only what changed: `python Scripts/generation/build_all.py --chapters 6`.


## Notes added after the chapter 8, 16 and 17 wave

* **The PDFs do download here.** `drive.egovcloud.gov.bd` resolves in this
  sandbox (Bangla 106 MB / 362 pp, English 75 MB / 390 pp, both scans). Earlier
  notes that called the download blocked were wrong for this environment.
* **Two reports are now generated, not hand-edited.**
  `Scripts/validation/build_coverage.py` rewrites `coverage.csv` from the chapter
  JSON (topic/concept/formula/theorem/example/question/alt counts, COMPLETE only
  when every page of the extent is recorded), and
  `Scripts/validation/check_sources.py` range-requests every URL in
  `Resources/Source-Register.csv` and rewrites its status columns. Run both
  before committing a data change; a hand-edited count drifts within one session.
* **Chapter 17 page offset.** Chapter 17 starts at book page 326, i.e. PDF index
  330 in the Bangla file: `index = book_page + 4` in `pymupdf`, while
  `book page = pdf page − 5` as printed. Rendering two pages per image with
  `python /tmp/render.py bn.pdf out.png 326,327` keeps the read count honest
  without twenty separate views.
* **`chapter_builder` needs `answer` on every `alt` entry.** An alternative
  solution without an `answer` key raises `KeyError` at build time; the assembler
  now backfills `alt["answer"] = solution["answer"]`.
* **Slide parity follows example step counts.** `build_chapter` paginates example
  steps six to a slide, so a Bangla example with 7 steps and an English one with
  6 produce 72 vs 71 slides and `validate_decks.py` fails parity. Keep the two
  step lists the same length.
* **Avoid `x̄` and `ᵢ` (combining macron, subscript i).** They are not in the
  Latin font's coverage; write "mean = (Σfx) ⁄ n" in words instead. `Σ`, `²`,
  `₁`, `₂` are already used across the data and render.
* **Complete chapters when this note was written:** 8, 10, 15, 16, 17. The
  remaining twelve were finished later; the gate now passes (2026-12-25).

## Notes added after the chapter 4 wave

* **Check every textbook example against arithmetic before copying it.** The
  chapter 4 example `(5⁴ × 8 × 16) ⁄ (25 × 125)` prints 20, but the denominator
  is 5⁵, so the value is 2⁷ ⁄ 5 = 25.6. The example was dropped from the deck
  and a verified one used instead — never propagate a printed answer you have
  not recomputed.
* **`paginate(..., 620)` decides slide parity.** A Bengali body over 620
  characters splits into two slides while its shorter English twin stays on one,
  and `validate_decks.py` then fails parity. Check with
  `paginate(body['bn'],620)` vs `paginate(body['en'],620)` right after writing a
  chapter, before spending time on a build.
* **`audit_text.py` catches CJK punctuation.** A `。` (U+3002) typed into a
  Bengali sentence is invisible in review but fails the audit; Bengali needs
  `।`.
* **`file_editor` is the safe way to write a chapter.** A single very large tool
  call can come back as malformed JSON; write the chapter in two files
  (`chNN_a.py` concepts/formulas, `chNN_b.py` examples/questions/summary) and
  assemble from the second.
* **Complete chapters when this note was written:** 4, 5, 7, 8, 10, 13, 15, 16,
  17 (212/344 pages). All 344 pages are recorded as of 2026-12-25.
* **The chapter-5 deck has no quadratic formula**, because the book does not
  derive one in pp. 93-110: it solves quadratics by factorising, by substitution
  and by checking roots. Do not add a formula the textbook never states.

## Notes added after the laws-and-reasoning wave

* **The derivation layer lives in `Data/laws/chNN.json`**, not in the chapter
  JSON. `build_all.py` merges it into `ch["laws"]`; `audit_concepts.py` and
  `build_coverage.py` read it from disk. 115 laws across 17 chapters.
* Law schema: `id` (`CHnn-Lnnn`), `page`, `topic`, `title`, `statement`, `expr`,
  `why` (list of steps, per language), `condition`, `example`, `pitfall`. All
  text fields are `{"bn": ..., "en": ...}`; `why` is a list of strings per
  language and the two lists must have the same length.
* `law_block()` in `chapter_builder.py` emits one "at a glance" table per six
  laws plus one slide per law. The layout is fixed (statement 1.12-1.97, formula
  2.05-2.97, why 3.05-5.90 left, condition and example right, pitfall
  5.98-6.95), so a law costs exactly one slide in each language and parity holds
  automatically.
* Keep `expr` language-neutral (`A`, `P`, `S`, `V`, `d`, `mean`, `median`,
  `mode`) because the same string is shown in both editions.
* Text budgets that keep the layout clean: statement <= ~130 chars, `why` <= 5
  steps totalling <= ~330 chars, condition <= ~150, example <= ~160, pitfall
  <= ~150.
* **Do not write the fraction slash U+2044 expecting the Bangla font to draw
  it.** Noto Sans Bengali has neither U+2044 nor U+2260. `deck.write()` sends
  Bengali to Nirmala UI and math notation to Cambria Math, and Bengali runs now
  go to the Bangla face even in English decks (the language badge). Use `/` in
  new prose to be safe.
* `audit_text.py` now scans `Data/laws/*.json` as well. It caught three stray
  non-Bengali words typed into Bengali sentences; run it after writing any
  chapter or law file.
* **Write law files with `file_editor`, not a heredoc.** One heredoc-produced
  JSON came out with `why` as a string instead of a list and failed at load time
  with a confusing column number.
* Validation gate after every law edit: `build_all.py`, `check_layout.py`,
  `validate_decks.py`, `build_corpus.py`, `audit_concepts.py`,
  `build_coverage.py`, `audit_duplicates.py`, `audit_links.py`, `audit_text.py`.
* LibreOffice is **not** installed in this checkout, so the render check could
  not be re-run; layout was verified with the font-metric engine and
  `render_preview.py` only. Say so rather than implying a fresh render pass.

## Notes added after the concept-detail wave

* **A concept needs two slides, not one.** `Data/details/chNN.json` holds one
  record per concept (`explain`, `example`, `check`), merged into
  `ch["concepts"]` by `attach_details()` in `build_all.py`. 228 records, so every
  concept now has a textbook-wording slide and a teaching slide.
* Detail schema: `id` (= the concept id), `explain` (`{"bn": [step, step],
  "en": [step, step]}`, equal lengths), `example`, `check` (`{"bn","en"}`,
  answers inside the `check` text). Optional `uses` is no longer rendered —
  `detail_block()` draws four fixed blocks only.
* `detail_block()` layout is fixed (steps card 0.6-8.15 × 1.30-5.55, example
  8.35-12.75 × 1.62-3.52, task 3.65-5.55, note at 5.72). Do not put a card under
  the page badge (badge centre y = 1.29) or `validate_decks.py` reports
  "text spills out of card" for the badge.
* Trace rows for detail slides use `type = "concept-detail"` and the concept id,
  so `audit_concepts.py` can pair them. The gate fails when a detail slide is
  missing in a language or carries < 200 characters.
* **Hand-written JSON: watch the array close.** Writing `"...text."}` where
  `"...text."]}` belongs is the most common error in these files and the parser
  reports it at the *next* line. Load every new file with `json.load` before
  building.

## Notes added after the basics-depth pass

* **Every question now has an alternative method** (114/114). When adding one,
  `alt` needs `title`, `steps` (equal length in bn/en) and `answer` — the builder
  does *not* backfill `answer` and raises `KeyError: 'answer'` without it.
  Backfill with `a['answer'] = dict(q['solution']['answer'])`.
* **`Data/symbols/chNN.json`** holds the signs-and-symbols table (6 entries per
  chapter, 102 total), merged by `attach_symbols()` and drawn as a table slide
  right after prerequisites. Only list notation that the chapter data already
  contains, so each meaning stays checkable.
* `deck.table()` takes an optional `align=[...]` list so one column can be
  centred (the symbol column is; the preview renderer ignores it).
* `⊥ ∥ ∼ ⇒` are now in `MATH_ONLY` with `½ ¼ ⅓ ⅔ ∠ △ ≅ Σ θ π`.



## Notes added after the final coverage wave (2026-12-25)

* **All 17 chapters are complete.** `build_coverage.py` prints
  `coverage.csv: 17 chapters, 17 complete` and `audit_concepts.py` prints
  `chapter QA gate failures: none`. Re-run both before repeating either claim.
* **Reading budget is the real cost.** A chapter needed 8-13 rendered page
  images. Render two pages per image with `/tmp/render.py` and delete the PNGs
  afterwards; `book page = pdf page − 5`.
* **Non-Bengali characters sneak into hand-written Bangla.** In this wave a CJK
  full stop `。` landed in five chapter-9 strings and a Devanagari cluster in a
  chapter-3 heading. `audit_text.py` catches both, but only after a build — check
  the report file `Reports/Final-QA/Text-Script-Audit.md`, not just the console
  line, because it is the report that names the JSON path.
* **Verify every example you copy, then verify the numbering.**
  Chapter 12 pages 232-234 print example labels that do not run in order
  (a cross-multiplication example and the system `6x − y = 1`, `3x + 2y = 13`
  do not pair up with the printed answer `(4, 3)`; the correct solution is
  `(1, 5)`). The example was replaced with ones whose answers recompute
  (substitution `2x + y = 8`, `3x − 2y = 5` → `(3, 2)`; the symbolic
  `ax − by = ab`, `bx − ay = ab` → `(ab/(a+b), −ab/(a+b))`).
* **Chapter 3 exercise answers worth remembering** (recomputed): `a² + b² = 25`,
  `ab = 12` → `a − b = ±1`; `x³ − y³ = 208`, `x − y = 4` → `xy = 12`;
  `2x³ − 4x² + 3x − 1 = (x − 1)(2x² − 2x + 1)`.

## Notes added after the question-bank wave (2026-12-25)

* **The Udvash Drive PDF downloads here.** `1OSt7_sJxijUwMqjJPtZp1kdyhCLrXfwm`
  answers with a virus-scan page; POST/GET
  `https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t&uuid=<uuid>`
  with the printed `uuid` returns the 206,876,932-byte file. It is a CamScanner
  scan (284 pages, no text layer), so every page must be rendered.
* **Its own page numbers, not NCTB pages.** Book page = PDF page − 6
  (verified: book 30 at PDF 51, book 67 at PDF 73). The সূচিপত্র on PDF pages 5–6
  is the map; `QUESTION_BANK_INDEX.md` holds the chapter table.
* **Read board tags at ≥160 dpi and crop.** At 95 dpi a `+` reads as `−` and a
  `x² + x + 1` denominator reads as `x⁴ + x² + 1`. One MCQ (135) was dropped
  because its printed denominator could not be resolved; its answer only works
  if the denominator is x² + x + 1.
* **Board questions carry `source.type = "board"`** plus `board`, `year`,
  `book_page`, `pdf_page`; `chapter_builder.py` renders the chip as
  "বোর্ড প্রশ্ন / board question" for that type. The reference line has a hard
  6.4 in × 0.3 in budget — a five-board tag list overflowed it, so the short tag
  goes in `ref` and the full list in `source.board`.
* **The book is the SSC 2026 short syllabus**: 1, 2, 3, 4, 8, 10, 11, 16, 17
  only. Chapters 5, 6, 7, 9, 12, 13, 14, 15 have no question section there, so
  they cannot be enriched from this source at all.

## Notes added after the practical-geometry and circle wave (2026-12-25)

* **The Udvash book numbers chapters by the short syllabus, not by NCTB.** Its
  `অধ্যায়-০৪ ব্যবহারিক জ্যামিতি` is NCTB **7**, its `অধ্যায়-১০ ত্রিকোণমিতিক অনুপাত`
  is NCTB **9**, its mensuration chapter is NCTB **16**. Always map by topic; only
  1, 2, 3, 8, 11, 17 coincide.
* **Defective printed items exist in that bank.** Found so far: p. 27 MCQ 25 (key
  impossible), p. 67 MCQ 135 (unreadable denominator), p. 111 MCQ 1 (chord 30 with
  r = 17 forces ∠POQ ≈ 123.8°, yet the key says 120°). They are listed in
  `QUESTION_BANK_INDEX.md` and none of them entered a deck.
* **`SYLLABUS_PROGRESS.md` is generated**, by
  `python Scripts/validation/build_progress.py`; it counts from the JSON, so never
  hand-edit it.
* **The environment loses packages between sessions.** `pymupdf`, `Pillow`,
  `sympy` and `python-pptx` all had to be reinstalled with `pip install` before
  any render or build would run.

## Notes added after the animation wave (2026-12-25)

* **Animation is shape-level, not paragraph-level.** `Deck.step_rows()` writes
  one line per text frame and `Deck.click(slide, *shapes)` records a click
  group; `deck.timing_xml()` emits `presetID="1"` entrance effects. Paragraph-
  range animation (`p:txEl`/`p:pRg` plus `p:bldLst`) is valid OOXML but is far
  easier to get subtly wrong; do not switch to it without a playback test.
* **A card and its text must land on the same click**, or the reader gets an
  empty box first. Use `Deck.card_group()` (returns every shape `card()` just
  added, bar included) and pass all of them to a single `click()`.
* **Draw the card before the rows, resize it after.** `step_rows()` needs to
  measure to know the height, so draw a provisional card, then set
  `part.height = Inches(h)`. Drawing the card afterwards covers the text,
  because a filled shape is painted over earlier shapes.
* **`check_layout.py` is the metric that matters.** `deck.measured_lines()` uses
  the same fonts and the same `LINE_FACTOR = 1.22`, so a row height computed
  there passes the layout gate without guessing. Anything that estimates line
  counts from character length (`len(st) // 88`) will produce both overflow and
  stranded empty rows.
* **`Scripts/validation/audit_animations.py` is the animation gate.** It checks
  unique `p:cTn` ids, that every `p:spTgt/@spid` matches a `p:cNvPr/@id` on the
  slide, and that every entrance is a `clickEffect`. Note that a shape's id lives
  on `p:cNvPr`, not on `p:sp` — reading `sp.get('id')` silently yields `None`.
* **Current animation totals:** 1,007 slides per language carry a click chain,
  6,862 click groups, 9,754 reveal targets, 0 audit problems.
* **Two new slides per deck:** an examiner trap / mark-protection alert built
  from `mistakes` + law `pitfall`s, and a question-analysis slide built from
  `questions[].source.type` and `marks`. Both are data-driven; neither invents a
  board label, and the analysis slide explicitly says when a chapter has no
  verified board item.
* **Still no playback test.** PowerPoint and LibreOffice are absent, so the
  animation tree is verified structurally only. Say that rather than claiming a
  played-through check.

## Notes added after the board-question and glyph pass (2026-12-25)

* **The Newton Publications supplement is the full-syllabus bank.**
  `https://newtonpublications.com/ebook/ssc_supplement/common/Mathematics.pdf`
  answers `HTTP/2 200`, `application/pdf`, 6,363,347 bytes, 158 pages. It is
  paper-wise (one board paper per page) rather than chapter-wise, which is the
  opposite of the Udvash book, and that is why it can supply board questions for
  NCTB chapters the SSC 2026 short syllabus drops.
* **Its text layer is legacy Bijoy (`WvDb‡jvW` = ডাউনলোড).** Do not try to read
  questions from `get_text()`; render the page at 190 dpi and read the image.
  The printed `উত্তরমালা` strip on the same page needs 300-400 dpi.
* **Every paper page carries its own answer key**, so a board item can be checked
  twice: against the printed key and by recomputation. Take an item only when the
  two agree. On pages 7-8, fifteen answers were recomputed and all fifteen
  matched, which is why those two pages are now the reference pair.
* **Book page = PDF page** in this bank (checked p. 7 and p. 8); record both
  fields anyway because the offset differs in the other bank.
* **`◀` U+25C0 is not in the Bengali face** and rendered as a hollow box on the
  alternative-solution button. Only `•  ×  «  »  →` are safe decorative glyphs.
  Read a preview of every button you add: `audit_text.py` looks at the JSON data,
  not at builder label strings, so it never saw this.
* **Slide totals move with every data change.** Read them from
  `audit_animations.py` and `build_corpus.py` output rather than reusing a number
  from an earlier report.
