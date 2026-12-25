# Board attribution audit and chapter 9 extraction — 2026-12-25

Source for every claim below: the Udvash SSC 2026 question bank PDF
(`.tmp/udvash.pdf`, 284 pages, sha256 `68d5928b…a52e79b1`), rendered page by page
at 150–450 dpi. Book page = PDF page − 6.

## 1. What was checked

All 19 questions that the decks carried with `source.type = "board"` were compared
against their cited page: the board tag, the year, the page and the item number.

| Result | Count | Items |
|---|---|---|
| Board, year, page and item number all correct as stored | 6 | `CH02-Q0013`, `CH02-Q0014`, `CH03-Q0018`, `CH03-Q0019`, `CH08-Q0011`, `CH11-Q0013` |
| Still a board item, but the stored attribution was wrong | 4 | `CH07-Q0010`, `CH07-Q0011` (Cumilla 2025 → **Sylhet 2024**); `CH08-Q0010` (Cumilla → **Sylhet**); `CH07-Q0009` (three boards stored, nine printed) |
| Demoted — the printed tag is not a board tag | 7 | `CH03-Q0012` … `CH03-Q0015`, `CH17-Q0010` … `CH17-Q0012` — printed `[সম্ভাব্য প্রশ্ন]` |
| Demoted — the cited page does not contain the item | 2 | `CH03-Q0016`, `CH03-Q0017` — p. 30 holds chapter-2 MCQ 59–71 |

## 2. How the board abbreviations were settled

Book p. 83, MCQ 02 prints `সি.বো.` and `কু.বো.` **in the same tag**, and the
chapter-analysis headers on pp. 83/111/149 read `DB RB Ctg.B BB SB JB CB Din.B MB`.
So `সি.বো.` = Sylhet (SB) and `কু.বো.` = Cumilla (CB). The same page-level check
also showed the earlier notes' chapter mapping (ch 4 = practical geometry, ch 10 =
trigonometry) to be wrong: the headers read `গণিত : অধ্যায়-০৭` and `অধ্যায়-০৯`,
i.e. the numbering coincides with NCTB for 2, 3, 7, 8, 9, 16, 17.

## 3. Changes made to the data

* `ch03.json` — `Q0012`…`Q0015` reclassified to `model_question` with the printed
  `[সম্ভাব্য প্রশ্ন]` tag quoted; `Q0016`, `Q0017` lost their board attribution and
  are stored as model questions with `verified: false`. Their answers were
  re-derived with SymPy and are unchanged and correct (−20 and ±58√2).
* `ch07.json` — `Q0010`, `Q0011` → Sylhet Board 2024; `Q0009` now records the nine
  printed board-years instead of three, `year` set to null.
* `ch08.json` — `Q0010` → Dhaka and Sylhet 2025.
* `ch17.json` — `Q0010`…`Q0012` reclassified to `model_question`.
* `ch09.json` — eleven new board MCQs, `CH09-Q0010`…`CH09-Q0020`, from bank p. 149
  MCQ 1–11: seven `[রা.বো. '২৩]` and four `[সি.বো. '২৫]`, with `[ঢা.বো. '২৪]`
  (MCQ 3) and `[রা.বো. '২৪; ব.বো. '২৩, '১৭]` (MCQ 10) repeats.

## 4. Mathematical verification of the new items

Every answer was recomputed independently with SymPy before it was written:

| Item | Check | Result |
|---|---|---|
| 01 cos²θ − sin²θ = 1 | left side at 0°, 45°, 60°, 90° = 1, 0, −1/2, −1 | only 0° works |
| 02 tan x = 5/2 | 1/(1 + 25/4) = 4/29 | 4/29 |
| 03 sin(90° − θ) = √3/2 | cos 30° − √3/2 = 0 | 30° |
| 04 (1+cot²A)/(1−cos²A) | difference from cosec⁴A simplifies to 0 | identity holds |
| 05 tanθ = √3 | √(1+3) = 2 | secθ = 2 |
| 06 cosecθ = 2 | √(1 − 1/4)/(1/2) = √3 | cotθ = √3 |
| 07 sin5A = cos5A | tan 45° = 1 ⇒ A = 9° | 9° |
| 08 sin(30° − θ) = 0 | θ = 30° ⇒ cos 30° = √3/2 | √3/2 |
| 09 figure statements | AB = 2, A = 30°, cos(A+B) = cos 90° = 0 | i, ii only |
| 10 sin B | B = 60°, sin 60° = √3/2 | √3/2 |
| 11 A = B+C, B = 2x, C = x | 6x = 180 | x = 30 |

## 5. Two builder defects found while checking the result

* The "Check yourself" slide was hardcoded with five **Real Numbers** questions in
  every chapter deck. Replaced by `assessment_items()`, which draws on the chapter's
  own questions (≤ 130 characters each, up to five) and falls back to
  `concept_check`. Verified on chapters 1, 9, 16 and 17.
* The sources slide claimed on every deck that board/year attribution was omitted
  as unverifiable, which had just become false for chapter 9. It now reports the
  chapter's own count of board items.

## 6. Gate results after the rebuild (all 34 decks)

| Check | Result |
|---|---|
| `build_all.py` | 34 decks built; 3,970 → 4,210 slides |
| `check_layout.py` | 0 overflowing text frames |
| `validate_decks.py` | 0 structural problems, 0 missing cross-deck targets, parity PASS on 17/17 chapters |
| `audit_concepts.py` | 0 chapter QA gate failures; 17/17 traceability and completeness PASS |
| `audit_duplicates.py` | 0 duplicates, 0 naming problems |
| `audit_links.py` | 13,746 internal + 4,210 external links, 0 broken |
| `audit_text.py` | 0 foreign-script hits |
| `build_coverage.py` | 17 chapters, 17 complete, 344/344 pages |
| `build_progress.py` | 203 stored questions; 21 board-attributed; 142 model/pattern |

Slides grew by 240 (chapter 9 added 44 per language; no other chapter changed
count). No render pass was run: LibreOffice is not installed in this checkout, so
the layout evidence is the font-metric engine plus `validate_decks.py`, not a
rendered PDF.
