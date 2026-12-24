# Repository notes for future sessions

## What this is
Bilingual (Bangla/English) slide decks for the NCTB Class 9-10 General
Mathematics textbook, generated from `Data/chapters/chNN.json` by
`Scripts/generation/build_all.py`. 17 chapters exist in the textbook; 5 are
built. **Nothing here is complete until all 17 exist and each chapter's pages
have actually been read.**

## The one hard constraint you cannot engineer around
The textbook PDFs are **scanned images with no text layer** (Bangla 362 pp,
English 390 pp). No OCR is installed and there is no root. Every concept must be
read from rendered page images:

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
No office suite, so rendering is unverified. `pdf2image`/`pymupdf` are available;
`unzip` is not (use `python -m zipfile` or `zipfile`).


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
* **Still unbuilt:** chapters 6–10 (geometry, needs a diagram engine) and 14–16
  (ratio/similarity/symmetry, area theorems and constructions). The builder draws
  no figures yet; adding labelled shapes (`MSO_SHAPE`, connectors, or inline SVG →
  PNG) is the prerequisite for those chapters.


## Rendering and figures

* LibreOffice Impress is installed in this image (`sudo apt-get install
  libreoffice-common libreoffice-impress-nogui`); `soffice` needs
  `LD_LIBRARY_PATH=/usr/lib/libreoffice/program` or it fails with
  `libreglo.so: cannot open shared object file`.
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
