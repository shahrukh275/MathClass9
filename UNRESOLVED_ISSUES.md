# Unresolved issues

Nothing here is hidden: each entry says what is wrong, what was done about it,
and what would close it. Status words: OPEN / DEFERRED / CLOSED.

## A. Source defects (bank prints something impossible)

| # | Where | Problem | Action | Status |
|---|---|---|---|---|
| A1 | Udvash bank p. 111, MCQ 1 | Chord 30 with r = 17 forces ∠POQ = 2·arcsin(15/17) = 123.86°, but the key says 120° | item rejected, never used; the chapter-8 id gap (`CH08-Q0009` missing) is deliberate | OPEN (permanently rejected) |
| A2 | Udvash bank p. 67, MCQ 135 | printed denominator is unreadable at 160 dpi; the key only works if the denominator is `x² + x + 1` | item rejected | OPEN (permanently rejected) |
| A3 | Udvash bank p. 27, MCQ 25 | key impossible for the printed data | item rejected | OPEN (permanently rejected) |
| A6 | Newton p. 8, MCQ 21 (Rajshahi 2023) | asks which side set forms an acute triangle; **two** options qualify (4,5,6 → 41 > 36 and 5,6,7 → 61 > 49) | item rejected | OPEN (permanently rejected) |
| A7 | Newton p. 12, MCQ 8 (Sylhet 2023) | a 30°-60°-90° triangle is both right-angled and scalene, so two options are correct | item rejected | OPEN (permanently rejected) |
| A8 | Newton p. 11, MCQ 23 (Chattogram 2023) | stem asks for area but the options are widths (22, 12, 6, 3.2) | item rejected | OPEN (permanently rejected) |
| A4 | Textbook ch 12, pp. 232–234 | printed example labels/answers do not pair up; claimed `(4, 3)` where the system solves to `(1, 5)` | examples replaced with recomputable ones | CLOSED |
| A5 | Textbook ch 4 example | `(5⁴ × 8 × 16)/(25 × 125)` printed 20, true value 25.6 | example dropped, replaced | CLOSED |

## B. Coverage limits of the enrichment source

| # | Issue | Consequence | Status |
|---|---|---|---|
| B1 | The Udvash bank is the **SSC 2026 short syllabus**: question sections exist only for NCTB 2, 3, 7, 8, 9, 11, 16, 17 | chapters 1, 4, 5, 6, 10, 12, 13, 14, 15 carry **zero** board questions, and 17 carries only `[সম্ভাব্য প্রশ্ন]` | OPEN — needs the Newton / 10 Minute School / Satt route |
| B2 | Chapter 11 has no MCQ section at all (p. 164 goes straight into CQ theory) | ch11 board items are CQ parts (4 in total), not MCQs | OPEN by design |
| B3 | Newton PDF (158 pp) has a **legacy Bijoy** text layer | cannot be text-mined; every page must be read as an image | DEFERRED — file is downloaded |
| B4 | 10 Minute School 2018 URL did not download from this container | 2018 board papers not yet sourced from it | OPEN |

## C. Verification gaps

| # | Issue | Status |
|---|---|---|
| C1 | The 182 textbook/model/pattern questions have no per-item machine recomputation log (they were checked at authoring time) | OPEN — task `V-1` |
| C2 | No automated geometric assertion for figures; figures are checked by eye against the textbook | OPEN |
| C3 | Animation playback is **untested** — no PowerPoint or LibreOffice in this container | OPEN — environment |
| C4 | No rendered visual pass; layout rests on font metrics + `render_preview.py` | OPEN — environment |
| C5 | `render_preview.py` ignores vertical anchors and cannot draw superscripts, so it cannot be trusted as a verdict | DEFERRED |

## D. Data hygiene

| # | Issue | Status |
|---|---|---|
| D1 | `Reports/Final-QA/Render-Check.md` is historical (from a machine with LibreOffice) and can be mistaken for a current result | OPEN — every report now says so explicitly |
| D2 | `pymupdf`, `Pillow`, `python-pptx`, `sympy` disappear between sessions | OPEN — reinstall before long runs |
| D3 | The NCTB source PDFs are not in the repository, so a fresh checkout cannot read a new page without downloading them again | OPEN by design (size) |

## E. Closed during earlier waves (kept for the record)

- Fraction slash U+2044 and `≠` in Bengali font → `≠` is routed to Cambria Math
  via `MATH_ONLY`; `/` is used in new prose.
- `x̄` and `ᵢ` are not in the Latin font's coverage → written as words.
- A CJK `。` in five chapter-9 strings and a Devanagari cluster in a chapter-3
  heading → caught by `audit_text.py`, fixed.
- Formula slides squashed eight cards → now paginate four per slide.
- Hyperlinks attached to runs were repainted by the renderer → attached to
  shapes instead.
- Chapter-7 attributions wrong in three records (2014 vs 2016; 2024 vs 2025) →
  corrected after 900 dpi tag crops.
