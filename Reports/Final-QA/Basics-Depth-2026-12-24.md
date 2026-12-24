# Basics and alternatives to reference depth — 2026-12-24 (second pass)

The supplied reference decks for Chapter 4 set a depth target: every rule carries
its formula, a proof and a numeric check; every question carries a second method.
Two gaps against that target were still open after the concept-detail layer.

## 1. Alternative solutions — now 114 of 114 questions

| Before | After |
|--------|-------|
| 57 questions had a second method, 57 had none | 114 of 114 |

The 57 new alternatives are genuinely different routes, not rephrased repeats:
change of base instead of matching exponents (CH04), clearing the denominator
instead of substituting (CH04-Q0003), the 9-rule for digit swaps (CH05-Q0002),
assumed base interest (CH05-Q0003), the sine rule instead of an arc test
(CH07-Q0004), cosine rule then SSS (CH07-Q0006), the arcs instead of the cyclic
quadrilateral rule (CH08-Q0005), Pythagoras on the two tangents (CH08-Q0008),
combining logarithms before summing (CH13-Q0007), the last-term form of the
geometric sum (CH13-Q0006), curved surface plus two bases (CH16-Q0010), the
assumed-mean method (CH17-Q0002).

Every alternative slide carries a working "back to the main solution" button in
both editions; `audit_links.py` reports 0 broken internal targets.

## 2. Signs and symbols — a new slide in every chapter

`Data/symbols/chNN.json` holds 102 entries (6 per chapter) and each chapter deck
now has a table slide between prerequisites and the first topic: symbol, and its
meaning in one line. The notation chosen is notation the chapter data already
uses, so a reader can check each meaning against the slides that follow.

The reference deck calls this slide "Signs and symbols"; it is the item the
brief lists as "symbols and notation".

## Numbers after this pass

| Measure | Value |
|---------|-------|
| Slides across 34 decks | 2,982 (was 2,834) |
| Concepts with a detail slide | 228 / 228 |
| Laws with derivation | 115 |
| Signs-and-symbols entries | 102 (6 × 17) |
| Questions with a default solution | 114 / 114 |
| Questions with an alternative solution | 114 / 114 |

## Gates

| Check | Result |
|-------|--------|
| `check_layout.py` | 0 overflowing text frames |
| `validate_decks.py` | 0 structural problems, parity PASS on all 17 chapters |
| `audit_concepts.py` | traceability PASS on all 17 chapters; completeness FAIL on the 8 partial chapters (unchanged) |
| `audit_duplicates.py` | 0 duplicates, 0 naming problems |
| `audit_links.py` | 9,528 internal + 2,982 external, 0 broken |
| `audit_text.py` | 0 foreign-script hits |
| `Tests/test_math.py` | 16/16 |

## Still short of the reference

The reference chapter carries 82 example slides because it works every exercise
question of the chapter, one step per slide, plus applications and a teacher's
plan. This project has one worked solution per selected question (114 across the
seventeen chapters) and no per-exercise sweep of the book's exercise sets. That
remains the largest honest gap, and it needs the exercise pages read from the
scanned PDF, chapter by chapter.
