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

* ~~**The Udvash book numbers chapters by the short syllabus, not by NCTB.**~~ **This
  was wrong and is withdrawn (2026-12-25).** The printed সূচিপত্র and the page
  headers (`গণিত : অধ্যায়-০৭` above book p. 83, `অধ্যায়-০৯` above p. 149) show the
  SSC 2026 edition uses the NCTB numbers for 2, 3, 7, 8, 9, 16 and 17; only its
  `অধ্যায়-১০ বীজগাণিতিক অনুপাত ও সমানুপাত` is NCTB **11**. Verify per chapter anyway.
* **Defective printed items exist in that bank.** Found so far: p. 27 MCQ 25 (key
  impossible), p. 67 MCQ 135 (denominator x⁴ + x² + 1 contradicts its own key 1/6), p. 111 MCQ 1 (chord 30 with
  r = 17 forces ∠POQ ≈ 123.8°, yet the key says 120°). They are listed in
  `QUESTION_BANK_INDEX.md` and none of them entered a deck.
* **`SYLLABUS_PROGRESS.md` is generated**, by
  `python Scripts/validation/build_progress.py`; it counts from the JSON, so never
  hand-edit it.
* **The environment loses packages between sessions.** `pymupdf`, `Pillow`,
  `sympy` and `python-pptx` all had to be reinstalled with `pip install` before
  any render or build would run.

## Notes added after the board-attribution audit (2026-12-25)

* **A board tag is three facts to read at once: board, year and page.** Re-checking
  all 19 stored board items against their printed pages found six that were wrong.
  Read the tag from a **250–450 dpi crop**; at 95–165 dpi `'২৪` looks like `'২৫` and
  `কু.বো.` looks like `সি.বো.`. `QUESTION_BANK_INDEX.md` now carries the full
  abbreviation key and a per-item correction log.
* **`সি.বো.` is Sylhet, `কু.বো.` is Cumilla.** Book p. 83 MCQ 02 prints both in one
  tag, and the chapter-analysis headers use `DB RB Ctg.B BB SB JB CB Din.B MB`. Four
  records had `সি.বো.` stored as Cumilla.
* **`[সম্ভাব্য প্রশ্ন]` and `[মূল বইয়ের প্রশ্ন]` are not board tags.** Seven items
  stored as "board / all boards" were author-written practice (`সম্ভাব্য প্রশ্ন`).
  Store them as `model_question` with the tag quoted in `source.ref`.
* **Chapter 1 of the Udvash book has no question section at all.** The সূচিপত্র
  starts with `চ্যাপ্টার হাইলাইটস (০১-০৯) | ০১`, i.e. pp. 1–9 are formula highlights,
  and `অধ্যায়-০২` opens on p. 10. A chapter-1 row in an older index was a misreading.
* **A cited page can be checked in one render and is worth checking.** Two chapter-3
  "CQ 18(c)/19(c)" citations pointed at p. 30, which holds chapter-2 MCQ 59–71;
  chapter 3's CQ set is five items on pp. 52–54. Both were demoted rather than
  rewritten, because no page could be found that carries them.
* **Extraction completed for NCTB chapter 9** from bank p. 149 (MCQ 1–11): seven
  `[রা.বো. '২৩]` and four `[সি.বো. '২৫]`, with `[ঢা.বো. '২৪]` and
  `[রা.বো. '২৪; ব.বো. '২৩, '১৭]` repeats. That is 11 items × 4 slides = 44 slides per
  language; parity holds because both languages use the same question/alt structure.

## Notes added after the assessment-slide fix (2026-12-25)

* **The "Check yourself" slide was hardcoded and wrong in all 17 decks.** It listed
  five *Real Numbers* questions regardless of chapter. It now comes from
  `assessment_items(ch, lang)` in `chapter_builder.py`: the last five of the
  chapter's own questions whose text is ≤ 130 characters (falling back to
  `concept_check` when fewer than three qualify), with marks appended only when the
  item has real marks. Any builder change like this needs a full
  `build_all.py` rebuild, not `--chapters N`.
* **The sources slide now counts the chapter's own board items.** It used to say
  "board/year attribution is omitted because it could not be verified" on every
  deck, which became false once chapter 9 carried 11 verified board questions. It
  now prints "this chapter carries N board questions…" or the no-tag sentence,
  whichever is true for that chapter.
* **`bn_num()` passes non-digits through.** `marks` is sometimes `—` or `2+4+4`, so
  the digit converter must not call `int()` on every character.

## Notes added after the chapter 16 extraction (2026-12-25)

* **Chapter 16 (পরিমিতি) now carries 13 board MCQs**, `CH16-Q0011`…`CH16-Q0023`,
  taken from bank pp. 214–215 (MCQ 1–11 and 13–15). Each one records the printed
  tag in `source.ref` and the full board-year list in `source.board`, with
  `year: null` whenever more than one year is printed.
* **A suspected bad key is usually a bad read.** At 150 dpi, bank p. 215 MCQ 12
  appeared to key ⓑ `½ΔABC` while `½▱ABCD` is provably right. A 420 dpi crop showed
  the key is ⓐ `½▱ABCD` and the item is sound. Read the key ring, not just the
  options, at 400 dpi before calling an item defective.
* **Two tags on one spread were misread at 150 dpi**: `দি.বো. '২৮` was
  `দি.বো. '২৪, ২৩`, and `ই.বো.` (not a board) was `ঢা.বো. '২৫`. Crop the tag line
  itself at 400 dpi; a full-page 150 dpi view is only good for locating items.
* **Question text may run to ~235 characters** without overflowing the question
  card (11.6 × 2.32 in at 18 pt), so three-statement MCQ stems are safe; `check_layout.py`
  is the arbiter, not a character guess.
* **Chapter 16 deck is now 198 slides per language** (was 146): 13 × 4 slides.

## Notes added after the chapter 7 and 8 extraction (2026-12-25)

* **Chapters 7 and 8 now carry 11 and 6 board MCQs** — `CH07-Q0012`…`Q0019`
  (bank p. 83, MCQ 1, 3–9) and `CH08-Q0012`…`Q0015` (bank p. 111, MCQ 4–7).
  Both bank pages are pure construction/geometry reasoning, so no figure is
  needed and the items are text-faithful.
* **Three older chapter-7 attributions were wrong and are fixed**: `CH07-Q0009`
  listed Sylhet/Jashore/Cumilla **2014**, but the tag reads `'১৬` (and 2014 is
  outside the bank's own 2015–2025 window); `CH07-Q0010` and `Q0011` said Sylhet
  **2024** where both tags read `[সি.বো. '২৫]`.
* **Do not guess crop coordinates.** Percentages estimated from a 150 dpi view
  drifted by 2–4 % and produced four wasted crops. Detect the tag rows by colour
  instead: render at 200 dpi, mask `R>110 & R−G>50 & R−B>40`, group the rows, and
  crop those bands at 800–900 dpi. One pass, every tag.
* **`♦` is not in the whitelist.** A "count the vertices" check line used it;
  replaced with `।` / `;` before the build.
* **Bank p. 111 MCQ 01 stays rejected.** Chord 30 with r = 17 forces
  ∠POQ = 2·arcsin(15/17) = 123.86°, but the key says 120°. The gap in chapter-8
  ids (`CH08-Q0009` missing) is that rejected item — do not "fill" it.

## Notes added after the knowledge-base and chapter-11 wave (2026-12-25)

* **Twelve documents now hold the project state**: `MASTER_PROJECT_SPECIFICATION.md`,
  `PROJECT_CONTEXT.md`, `MASTER_PROGRESS_TRACKER.csv/.md`, `SOURCE_REFERENCES.md`,
  `QUESTION_BANK_INDEX.md`, `TEXTBOOK_COVERAGE.csv`, `MATHEMATICAL_VERIFICATION_REPORT.md`,
  `POWERPOINT_QA_REPORT.md`, `GITHUB_CHANGELOG.md`, `UNRESOLVED_ISSUES.md`,
  `NEXT_EXECUTION_TASKS.md`. Read the first two before working.
* **`Scripts/validation/build_docs.py` regenerates the trackers**, the coverage
  copy and the changelog from the JSON + decks + `git log`. It reads laws and
  symbols from `Data/laws/` and `Data/symbols/` (they are *not* merged into the
  chapter JSON on disk) and matches decks by zero-padded chapter number.
* **Chapter 11 has no MCQ section in the Udvash bank.** p. 164 goes from the
  chapter divider straight into the CQ theory section. Its board items are CQ
  parts: `CH11-Q0014`/`Q0015` (13(ক), 13(খ), `[ঢ.বো. '২৫, '২০]`) and `CH11-Q0016`
  (14(গ), `[ম.বো. '২৫; সি.বো., য.বো. '১৮]`). At 900 dpi that last tag is `'১৮`,
  not the `'২৮` a small render suggests.
* **The Newton PDF downloads here** (6.36 MB, 158 pp) but its text layer is
  legacy Bijoy (`WvDb‡jvW`), so pages must be read as images. It is the planned
  route for the nine chapters the Udvash bank does not cover.
* **Deck sizes** (slides per language): 173, 162, 157, 108, 97, 128, 132, 131,
  148, 85, 152, 119, 96, 114, 97, 198, 120 — 2,217 each side, 4,434 total.

## Notes added after the Newton-source wave (2026-12-25)

* **`.tmp/newton.pdf` is a second, stronger source** (6.36 MB, 158 pp): one
  **board-year MCQ paper per page**, board + year printed in the paper header,
  `pdf index = book page − 1`. MCQ papers pp. 7–50 (2023 boards pp. 7–14, 2022
  pp. 16–24, 2020 pp. 25–33, 2019 pp. 34–41, all boards 2018 p. 42, 2017
  pp. 43–50); CQ papers from p. 51. Full map in `SOURCE_REFERENCES.md`.
* **Do not trust its answer table.** The correct option is marked with a circle
  that stays ambiguous at 700 dpi. Derive every answer instead — that is how
  `CH04-Q0010` (x = 1/2) and `CH04-Q0011` (characteristic −4) were done.
* **This is the route for the nine chapters the Udvash bank omits** (1, 4, 5, 6,
  10, 12, 13, 14, 15). Each paper carries items from every chapter, so one page
  read fills several chapters at once — read a paper, then split its items by
  chapter.
* **Barred numbers (`3̄`, `4̄`) do not render.** Write the characteristic as
  `−4` and say in the check line that the book prints it barred.
* **PDF page numbers here are US Letter 612 × 792 pt and the pages are digital,
  not scans**, so 300 dpi is enough for the body and 700 dpi for the fine print.

## Notes added after the Rajshahi 2023 paper (2026-12-25)

* **One Newton paper spans many chapters, so read it whole and split it.** Rajshahi
  2023 (book p. 8) touched NCTB 2, 3, 8, 9, 13, 16 and 17; only ch13 needed
  items, so it gained `CH13-Q0009` (25th term of `a − a + a − …` = `a`) and
  `CH13-Q0010` (ratio of `1/√3 − 1 + √3 − …` = `−√3`).
* **Some papers carry nothing for the six chapters still empty** (1, 5, 10, 12,
  14, 15). Check the split before assuming a paper will help; ch10 (দূরত্ব ও
  উচ্চতা) and ch15 in particular appear rarely.
* **A defective item on p. 8:** MCQ 21 asks which side set makes an acute
  triangle and both 4,5,6 and 5,6,7 qualify. Rejected and logged.
* **Zoom the item before transcribing a series.** At 300 dpi `1/√3 − 1 + √3`
  reads as `1/√3 + 1 − √3`, which flips the sign of the ratio; only the 800 dpi
  crop settled it as `−√3`.
* **Jashore 2023 (p. 9) gave chapter 1 its first board item**: `CH01-Q0016`,
  `x = √5 + √3 ⇒ 2/x = √5 − √3` (conjugate rationalisation; SymPy difference 0).
  That paper also has nothing for chapters 5, 6, 10, 12, 14 or 15.
* **Chapters still without any board item after two papers: 5, 6, 10, 12, 14,
  15.** Cumilla (p. 10), Chattogram (p. 11), Sylhet (p. 12), Barishal (p. 13) and
  Dinajpur (p. 14) are unread; ch5/ch12 (equations) and ch14 (similarity) appear
  in most papers, so they should come out of the next two or three.
* **Stop hunting chapters 5, 10, 14 and 15 in MCQ papers.** Six 2023 papers
  (Newton pp. 7–12) were read whole and none of them contains an MCQ for those
  four chapters — they are examined through CQ parts. Their board items must come
  from the CQ papers (Newton pp. 51–94) or Udvash's CQ sections.
* **Two more defective items:** Sylhet 2023 MCQ 8 (a 30-60-90 triangle is both
  right-angled and scalene, so two options are right) and Chattogram 2023 MCQ 23
  (asks for area, prints four widths). Both logged in `UNRESOLVED_ISSUES.md`.
* **Cumilla 2023 gave chapter 12 its first board item**: `CH12-Q0014`,
  `x+y=6, x−y=4 ⇒ xy=5`, doubled-checked with the identity route
  `(x+y)² − (x−y)² = 4xy`.

## Notes added after the school-paper probe (2026-12-25)

* **Newton pp. 95–118 are school/college MCQ papers** ("শীর্ষস্থানীয় স্কুলের
  প্রশ্নপত্র"), not board papers. Items from them must be
  `source.type = "model_question"` with the institution printed in `ref`; never
  present them as board questions.
* **One school page yields the chapters the board MCQs never cover.** Pabna
  Cadet College (p. 95) gave `CH05-Q0010` (`x² = √3x` ⇒ `{0, √3}`),
  `CH06-Q0010` (`∠ABC = ∠ACB ⇒ AB = AC`) and `CH06-Q0011` (equilateral triangle
  statements). Six 2023 board papers had produced nothing for ch5 or ch6.
* **Dhaka 2023 CQ (p. 51) was also read whole** — its sections are bীজগণিত /
  জ্যামিতি / ত্রিকোণমিতি ও পরিমিতি / পরিসংখ্যান and carry chapters 2, 3, 8, 9, 13,
  16, 17 only. Chapters 10, 14, 15 remain empty.
* **Still empty: 10, 14, 15.** Probably not in MCQ form at all; try school papers
  pp. 96–101 and, failing that, the Udvash CQ sections.
* `build_all.py --chapters` takes a **comma list** (`--chapters 5,6`); two
  space-separated numbers is an argparse error, and the build silently does not
  run while the gates still pass on the *old* decks — always check the printed
  slide counts changed.
* **Chapter 14's first items came from a figure, not a formula**: Cumilla Cadet
  College (p. 96) gives an `AF = 2`, `DF = 1.5`, `BC = 4.5` figure with `DF ∥ BC`
  and a parallelogram `DECB`, so `EF = DE − DF = 3` and `CF = AC − AF = 4`. The
  figure must be cropped at 650–700 dpi: at 300 dpi the apex A is unreadable and
  the "1.5" could be taken for `DE` instead of `DF`, which flips both answers.
* **Sylhet Cadet College (p. 97) MCQ 10** gave `CH05-Q0011`
  (`px² + qx + r = 0` quadratic ⟺ `p ≠ 0`).
* **Chapters 10 and 15 are still empty after thirteen pages** (six board MCQ
  papers, Dhaka and Rajshahi 2023 CQ, three school papers). Try the 2022/2020 CQ
  papers (Newton pp. 60–77) next; if those fail too, say so in
  UNRESOLVED_ISSUES rather than inventing an attribution.
