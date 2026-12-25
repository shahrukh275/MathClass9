# Step-by-step animation, examiner alert and question analysis — 2026-12-25

Scope of this batch: make the solution flow click-by-click in every deck, add
the examiner trap / mark-protection slide required by the project brief, and add
a per-chapter question analysis slide. No new question was invented and no
textbook page was re-read, so the coverage numbers are unchanged.

## What changed

1. **`Scripts/lib/deck.py`**
   * `Deck.step_rows()` writes one line per shape and returns `(shapes, height)`.
     Heights come from `measured_lines()`, which uses the same metric-compatible
     fonts and the same `LINE_FACTOR = 1.22` as `check_layout.py`, so a frame is
     sized by the same measurement that later validates it.
   * `Deck.click(slide, *shapes)` records a click group; `Deck.card_group()`
     returns every shape a card call produced so a card and its text arrive on
     the same click.
   * `timing_xml()` builds a `<p:timing>` tree of `presetID="1"` entrance
     ("Appear") effects, one group per click, appended by `finalize()` before
     `p:extLst` when one exists.
2. **`Scripts/generation/chapter_builder.py`** — the single text frame that used
   to hold a whole solution was replaced by line frames in six places:
   textbook example steps, question solution steps, alternative-method steps,
   theorem proof lines, law "why it is true" steps and the concept-detail
   walkthrough. The answer card and the check card are revealed after the last
   step.
3. **Examiner alert slide** after the common-mistakes slide. Left column: the
   chapter's recorded mistakes. Right column: the `pitfall` recorded against up
   to four of the chapter's laws, with the law id. The footer states that the
   list is not an official marking scheme, so no mark deduction is claimed.
4. **Question analysis slide** before the summary. Counts by question
   provenance, the marks spread, and the verified board items (board and year).
   Chapters without a verified board item say so instead of implying one exists.
5. **`Scripts/validation/audit_animations.py`** — new gate: re-opens all 34
   decks, parses each `slideN.xml`, checks the time-node ids are unique, that
   every `p:spTgt` names a `p:cNvPr` id that exists on that slide, and that every
   entrance effect is a `clickEffect`.

## Results (measured, not estimated)

| Measure | Value |
|---|---|
| Decks rebuilt | 34 (17 chapters × 2 languages) |
| Slides | 2,119 per language (4,238 total) |
| Slides carrying a click chain | 1,019 per language (2,038 total) |
| Click groups | 6,954 |
| Reveal targets | 9,918 |
| New slides per deck | 2 (examiner alert, question analysis) |

Baseline before this batch: `3,970` slides, **0** slides with any `<p:timing>`.

These totals are the second rebuild of the batch; the first pass of six chapters
was rebuilt again after the navigation glyph fix described below.

## Gates run after the rebuild

| Gate | Result |
|---|---|
| `audit_animations.py` | 0 problems |
| `check_layout.py` | 0 overflowing text frames |
| `validate_decks.py` | 0 structural problems, parity PASS on all 17 chapters |
| `audit_concepts.py` | chapter QA gate failures: none |
| `audit_text.py` | 34 decks scanned, 0 foreign-script hits |
| `audit_links.py` | 13,800 internal, 4,238 external, 0 broken |
| `audit_duplicates.py` | 34 decks, 0 duplicates, 0 naming problems |

## What is still open

* The animation tree was verified structurally (well-formed XML, resolvable
  targets, unique ids). It has **not** been played back in PowerPoint or
  LibreOffice — neither is installed in this sandbox. A playback check is the
  remaining presentation gate.
* `concept_check` answer reveal, and the per-line reveal on the topic divider
  lists, were deliberately not animated; the brief asks for the solution flow,
  and animating navigation chrome would fight the reader.
* Board-attributed questions still exist only for the chapters that appear in
  the Udvash SSC 2026 short-syllabus bank. NCTB chapters 5, 6, 12, 13, 14 and 15
  need a different inspected source before any board label can be applied; the
  question analysis slide states that per chapter.
* No MCQ or university-admission item has been added yet. Nothing in the decks
  claims otherwise.

## Second pass: board questions for chapters the short-syllabus bank omits

The Udvash SSC 2026 bank has no section for NCTB chapters 5, 6, 12, 13, 14 and
15. The Newton Publications supplement was downloaded
(`HTTP/2 200`, 6,363,347 bytes, 158 pages) and opened: its text layer is legacy
Bijoy encoding, so pages 7 and 8 (Dhaka Board 2023 and Rajshahi Board 2023) were
read as rendered images at 190 dpi, with the printed `উত্তরমালা` strips read
separately at 300-400 dpi.

Six questions were added, all of them items where the printed key and an
independent recomputation agree:

| Id | Chapter | Board, year | Printed key | Recomputed |
|---|---|---|---|---|
| `CH13-Q0009` | 13 | Dhaka 2023, MCQ 9 | (খ) 8 | 3 × 2ⁿ⁻¹ = 384 ⇒ n = 8 |
| `CH13-Q0010` | 13 | Dhaka 2023, MCQ 10 | (ক) −234 | S₁₂ = 6(−6 − 33) = −234 |
| `CH13-Q0011` | 13 | Rajshahi 2023, MCQ 14 | (গ) a | a(−1)²⁴ = a |
| `CH12-Q0014` | 12 | Rajshahi 2023, MCQ 28 | (খ) (1, 2) | x + y = 3, x − y = −1 ⇒ (1, 2) |
| `CH16-Q0011` | 16 | Dhaka 2023, MCQ 19 | (গ) 201.06 | 64π = 201.06 |
| `CH16-Q0012` | 16 | Dhaka 2023, MCQ 20 | (ক) √π : 2 | 2πr : 4r√π, checked with r = 1 |

Nine further items on the same two pages were recomputed and also matched their
printed keys (chapters 1, 3, 4, 8, 9, 17); they were not added. Seven chapters
still have no board item: 1, 4, 5, 6, 9, 10 (Udvash sections not mined yet) and
14, 15 (no source read yet).

Board-attributed questions across the whole set: 25 of 198 (was 19).

### A glyph defect found during preview QA

The alternative-solution button was labelled `◀ মূল সমাধানে ফিরে যাও`. `◀`
(U+25C0) is not in the Bengali face, so the button led with a hollow box. Both
languages now use `«`, which the rest of the navigation already uses, and every
deck was rebuilt.
