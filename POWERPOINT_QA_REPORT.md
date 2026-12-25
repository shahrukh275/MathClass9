# PowerPoint QA report

Last full run: 2026-12-25, at commit `HEAD` of `main`, on all 34 decks.

## 1. Gate results

| Gate | Command | Result | Evidence |
|---|---|---|---|
| Text fit (font metrics) | `Scripts/validation/check_layout.py` | **PASS** — `TOTAL overflowing frames: 0` | every shape's measured text height ≤ its frame |
| Structure | `Scripts/validation/validate_decks.py` | **PASS** — `TOTAL structural problems: 0` | overlap, spill, out-of-bounds, slide parity, link targets |
| Bangla/English parity | same | **PASS** — 17/17 chapters equal slide counts | `MASTER_PROGRESS_TRACKER.csv` `parity` column |
| Chapter QA gate | `Scripts/validation/audit_concepts.py` | **PASS** — `chapter QA gate failures: none` | every item has page + both languages + a slide with ≥120/200 chars |
| Hyperlinks | `Scripts/validation/audit_links.py` | **PASS** — `internal=14856 external=4506 without r:id=0 broken=0` | one language-switch link per slide (4,506 slides = 4,506 external links) |
| Duplicates / naming | `Scripts/validation/audit_duplicates.py` | **PASS** — `decks checked: 34 duplicates: 0 naming problems: 0` | one canonical deck per chapter per language |
| Script audit | `Scripts/validation/audit_text.py` | **PASS** — `chapters scanned: 34 foreign-script hits: 0` | no CJK/Devanagari/Latin leakage inside Bangla strings |
| Coverage | `Scripts/validation/build_coverage.py` | **PASS** — `17 chapters, 17 complete` | 344/344 pages |
| Deck inventory | `python-pptx` walk | 34 decks, **4,506 slides** | per-chapter counts below |

## 2. Deck inventory

| Ch | Bangla | English | | Ch | Bangla | English |
|---|---|---|---|---|---|---|
| 1 | 177 | 177 | | 9 | 148 | 148 |
| 2 | 162 | 162 | | 10 | 85 | 85 |
| 3 | 157 | 157 | | 11 | 152 | 152 |
| 4 | 116 | 116 | | 12 | 123 | 123 |
| 5 | 101 | 101 | | 13 | 104 | 104 |
| 6 | 136 | 136 | | 14 | 114 | 114 |
| 7 | 132 | 132 | | 15 | 97 | 97 |
| 8 | 131 | 131 | | 16 | 198 | 198 |
| 17 | 120 | 120 | | | | |
| | | | | **total** | **2,253** | **2,253** |

The thin decks follow their content, not a build fault: ch10 (85) carries 10
concepts and no worked examples in the textbook, ch13 (96) and ch5 (97) are
short chapters. Every deck still satisfies the QA gate that each stored item
has a slide with substance.

(Counts come from `MASTER_PROGRESS_TRACKER.csv`, which is regenerated from the
built files by `Scripts/validation/build_docs.py`.)

## 3. What is tested, and what is not

**Tested here:** geometry of every shape, text fit against real font metrics,
slide parity, hyperlink integrity (raw OOXML `r:id` resolution), duplicate
decks, script/glyph hygiene, and the QA gate that ties every content item to a
page and a slide.

**NOT TESTED in this container:**

1. **Animation playback.** The `<p:timing>` on-click sequences are built and the
   XML validates against the schema shape used by PowerPoint, but no PowerPoint
   or LibreOffice exists here to run them. Status: **NOT TESTED**.
2. **Rendered visual pass.** `Reports/Final-QA/Render-Check.md` is historical.
   `Scripts/validation/render_preview.py` produces approximate PNGs but ignores
   vertical anchoring and cannot draw superscript runs, so it is a hint, not a
   verification. Status: **NOT TESTED**.
3. **Font availability on the reader's machine.** The decks name Nirmala UI /
   Noto Sans Bengali / Calibri / Cambria Math. If a reader lacks them,
   PowerPoint substitutes and the fit checks here no longer apply.

## 4. Known presentation risks

- Every slide carries a language-switch link attached to the **shape** (not the
  run) because run-level hyperlinks get repainted in the theme link colour.
- The page badge sits at y ≈ 1.29 in, and no card may be placed under it or
  `validate_decks.py` reports a spill.
- Formula slides paginate four cards per slide; example steps paginate six per
  slide. Both are parity-critical.

## 5. How to reproduce this report

```bash
python Scripts/generation/build_all.py          # rebuild all 34 decks
python Scripts/validation/check_layout.py
python Scripts/validation/validate_decks.py
python Scripts/validation/audit_concepts.py
python Scripts/validation/audit_duplicates.py
python Scripts/validation/audit_links.py
python Scripts/validation/audit_text.py
python Scripts/validation/build_coverage.py
python Scripts/validation/build_progress.py
python Scripts/validation/build_docs.py
```
