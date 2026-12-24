# Status after the 4/5/7/8/13/16/17 wave — 2026-12-24

This report replaces the blocking claims in `Current-Status-2026-12-24.md` for
the parts this session actually unblocked. Where the two disagree, this file was
measured later in the same day and is the one to trust.

## What changed in this session

1. **The two NCTB PDFs downloaded and were read.** `drive.egovcloud.gov.bd`
   resolved and served both files here: Bangla 106,241,164 bytes / 362 pages,
   English 75,544,812 bytes / 390 pages, both without a text layer. Chapters 8,
   16 and 17 were then read page by page from rendered images.
2. **Seven chapters were rebuilt from the textbook**: 4 (pp. 75–92), 5
   (pp. 93–110), 7 (pp. 136–151), 8 (pp. 152–173), 13 (pp. 249–265),
   16 (pp. 294–325) and 17 (pp. 326–344). Each now has every page
   of its extent recorded, bilingual concepts, theorems or constructions,
   worked examples, school questions and solutions.
3. **Validation now runs here**, not "blocked": `python-pptx`, `PyMuPDF`,
   `Pillow` and `SymPy` were installed, and `Tests/test_math.py` reports
   `16/16 checks passed`.
4. **Two reports stopped being hand-maintained.**
   `Scripts/validation/build_coverage.py` regenerates `coverage.csv` from the
   chapter JSON, and `Scripts/validation/check_sources.py` re-probes every URL in
   the new `Resources/Source-Register.csv` and rewrites its status.

## Measured inventory

| Measure | Value | Status |
|---|---:|---|
| Chapter extents in inventory | 17 chapters, pp. 1–344 | PASS |
| Pages recorded as read | 212 / 344 (61.6%) | FAIL (gate is 344/344) |
| Chapters with the full extent read | 9 / 17 (4, 5, 7, 8, 10, 13, 15, 16, 17) | FAIL |
| Topics | 71 | PASS |
| Concept records | 214 | measured |
| Concept kinds | 91 definition, 38 formula, 24 note, 18 rule, 16 property, 15 method, 5 construction, 3 derivation, 1 each classification / theorem / theorem note / example | measured |
| Formula records | 103 | measured |
| Theorem records (with proof) | 33 | measured |
| Worked example records | 77 | measured |
| Question records | 96 | measured |
| Alternative-solution records | 72 | measured |
| Authenticated historical board questions | 0 | FAIL — none imported |

## Chapter gate

`python Scripts/validation/audit_concepts.py` prints, for the three rebuilt
chapters:

```
CH04: 16 concepts, 18/18 pages (100%), traceability PASS, completeness PASS
CH05: 14 concepts, 18/18 pages (100%), traceability PASS, completeness PASS
CH07: 12 concepts, 16/16 pages (100%), traceability PASS, completeness PASS
CH08: 18 concepts, 22/22 pages (100%), traceability PASS, completeness PASS
CH13: 13 concepts, 17/17 pages (100%), traceability PASS, completeness PASS
CH16: 23 concepts, 32/32 pages (100%), traceability PASS, completeness PASS
CH17: 17 concepts, 19/19 pages (100%), traceability PASS, completeness PASS
```

The remaining twelve chapters print `completeness FAIL`, and the gate as a whole
still fails. That is the correct verdict: this wave finished three chapters, not
the project.

| Chapter | Pages read / extent | Completeness |
|---|---:|---|
| 04 | 18 / 18 | PASS |
| 05 | 18 / 18 | PASS |
| 07 | 16 / 16 | PASS |
| 08 | 22 / 22 | PASS |
| 13 | 17 / 17 | PASS |
| 10 | 8 / 8 | PASS |
| 15 | 9 / 9 | PASS |
| 16 | 32 / 32 | PASS |
| 17 | 19 / 19 | PASS |
| 01–03, 06, 09, 11, 12, 14 | partial | FAIL |

## Structure and links

| Check | Result |
|---|---|
| Canonical decks | 34 (17 Bangla + 17 English), 2,100 slides |
| Duplicate decks / naming problems | 0 / 0 |
| Overflowing text frames (`check_layout.py`) | 0 |
| Structural problems and bn/en parity (`validate_decks.py`) | 0 |
| Hyperlinks without `r:id` / broken (`audit_links.py`) | 0 / 0 |
| Foreign-script hits (`audit_text.py`) | 0 |
| Symbolic maths checks (`Tests/test_math.py`) | 16 / 16 pass |
| Source register | 12 URLs: 5 VERIFIED, 6 PARTIALLY VERIFIED, 1 UNREACHABLE (nctb.gov.bd from this sandbox) |

`nctb.gov.bd` still does not answer from this environment, so the official 2027
catalogue page could not be read. The book metadata therefore still describes a
2025 reprint for academic year 2026; it is not evidence of an official SSC 2027
edition, and no report here claims otherwise.

## Not done

* Eight chapters still have partial page coverage.
* No historical SSC board question has been authenticated: the RS Academy PDF
  downloads but has not been imported, and the four archive sites were not read
  in full.
* PowerPoint click-through, animation playback and a fresh LibreOffice render
  were not run. `render_check.py` was not executed in this session.
