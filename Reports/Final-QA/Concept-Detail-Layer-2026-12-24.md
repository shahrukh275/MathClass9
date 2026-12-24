# Concept detail layer — 2026-12-24

The request: every chapter's basic slides must carry the depth of the two
reference decks that were supplied (Chapter 4, exponents and logarithms) — the
law, the reasoning, a worked instance — rather than a one-line definition. The
reference decks were **not** added to the repository (they are listed in
`.gitignore`).

## What was added

Every one of the 228 concepts now has a **second slide** directly after the
textbook-wording slide:

| Part | Content |
|------|---------|
| Why and how, step by step | two numbered steps explaining *why* the statement holds |
| Example | one short worked instance (numeric or geometric) |
| Your turn | one task with its answer |
| Footnote | states that the slide is added support, the textbook wording is above |

The data lives in `Data/details/chNN.json` (17 files, 228 records) and is merged
into the concept records at build time by `attach_details()`. The textbook bodies
in `Data/chapters/chNN.json` were not edited, so the textbook wording stays
verifiable against the page badges.

## Numbers

| Measure | Value |
|---------|-------|
| Concepts | 228 |
| Detail records | 228 (100% of concepts, all 17 chapters) |
| Detail slides | 456 (one per language) |
| Slides per edition | 2,834 total across 34 decks (was 2,378) |
| Laws with reasoning (previous layer) | 115 |
| Traceability rows | 1,874 (456 of them `concept-detail`) |

## Gates

`audit_concepts.py` gained a hard rule: a chapter fails when a concept's detail
slide is missing in either language, when `explain`/`example`/`check` lacks a
language, or when the rendered detail slide carries fewer than 200 characters.
Result on the current build: **traceability PASS for all 17 chapters**.

Completeness still FAILs for chapters 1, 2, 3, 6, 9, 11, 12, 14 — those chapters
have only partial textbook page coverage (212/344 pages read overall), which is
independent of this layer and is reported as such in the deck itself.

| Check | Result |
|-------|--------|
| `check_layout.py` | 0 overflowing text frames |
| `validate_decks.py` | 0 structural problems, parity PASS for all 17 chapters |
| `audit_duplicates.py` | 34 decks, 0 duplicates, 0 naming problems |
| `audit_links.py` | 8,856 internal + 2,834 external, 0 broken |
| `audit_text.py` | 34 decks, 0 foreign-script hits |
| `Tests/test_math.py` | 16/16 symbolic checks pass |

## Font coverage fix

`½ ¼ ⅓ ⅔ ∠ △ ≅ Σ θ π` were classified as Latin and therefore sent to Calibri.
They are now in `MATH_ONLY`, so `deck.write()` sends them to Cambria Math, which
covers all of them. The preview renderer collapses every run to one font, so it
still draws boxes for some of these; that is a preview limitation, not a deck
defect.

## Known limits

* The detail text is written for this project, not quoted from the textbook. Each
  detail slide says so, and the page badge points at the page that states the
  result.
* Chapters 1, 2, 3, 6, 9, 11, 12 and 14 remain PARTIAL on page coverage. Their
  detail records exist, but a fuller concept inventory needs the remaining pages
  read from the scanned PDF.
