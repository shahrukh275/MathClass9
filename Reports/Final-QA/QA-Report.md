# QA Report — MathClass9

> **Historical report:** the original sections below contain stale snapshots
> (for example, 10-deck and 18-deck stages) retained as project history. Use
> [Current-Status-2026-12-24.md](Current-Status-2026-12-24.md) for the latest
> measured inventory and validation results.

Last full run: 2026-12-24, on the commit that added the corpus exporter and the
audit scripts. Every number below is measured, not estimated.

Status vocabulary: **PASS**, **FAIL**, **NOT TESTED**, **BLOCKED**.

---

## 1. Deck integrity

| Deck | Slides | Overflowing text frames | Card overlaps / spill | Out-of-bounds shapes | Internal jump links | Cross-deck language links |
|------|-------:|------------------------:|----------------------:|---------------------:|--------------------:|---------------------------:|
| Chapter-01-Bangla | 63 | 0 | 0 | 0 | 201 | 63 |
| Chapter-02-Bangla | 56 | 0 | 0 | 0 | 177 | 56 |
| Chapter-03-Bangla | 49 | 0 | 0 | 0 | 156 | 49 |
| Chapter-04-Bangla | 47 | 0 | 0 | 0 | 150 | 47 |
| Chapter-05-Bangla | 48 | 0 | 0 | 0 | 153 | 48 |
| Chapter-01-English | 63 | 0 | 0 | 0 | 201 | 63 |
| Chapter-02-English | 56 | 0 | 0 | 0 | 177 | 56 |
| Chapter-03-English | 49 | 0 | 0 | 0 | 156 | 49 |
| Chapter-04-English | 47 | 0 | 0 | 0 | 150 | 47 |
| Chapter-05-English | 48 | 0 | 0 | 0 | 153 | 48 |
| **Total** | **526** | **0** | **0** | **0** | **1674** | **526** |

* **PASS — text fit.** `check_layout.py` loads the bundled Noto Sans Bengali and
  Carlito, wraps each paragraph at the frame's real width and compares the needed
  height with the frame height. 0 overflows across 526 slides in both languages.
* **PASS — structure.** `validate_decks.py` walks shape geometry: no two content
  cards overlap, no text box spills outside the card that hosts it, no shape
  leaves the 13.333 × 7.5 in canvas.
* **PASS — links.** `audit_links.py` reads the raw OOXML: 1,674
  `ppaction://hlinksldjump` internal jumps whose `r:id` resolves to an existing
  `slideN.xml`, plus 526 external relationships to the sibling-language deck,
  each checked to exist on disk. 0 broken, 0 hyperlinks without an `r:id`.
* **PASS — duplicates.** `audit_duplicates.py`: 10 decks, 0 identical file
  hashes, 0 non-canonical names. Exactly one file per chapter per language.

## 2. Language parity

| Chapter | Bangla slides | English slides | Result |
|---------|--------------:|---------------:|--------|
| 01 | 63 | 63 | PASS |
| 02 | 56 | 56 | PASS |
| 03 | 49 | 49 | PASS |
| 04 | 47 | 47 | PASS |
| 05 | 48 | 48 | PASS |

Parity is structural: both decks are generated from the same
`Data/chapters/chNN.json` record, so a missing English string cannot produce a
shorter deck — it would produce a KeyError at build time.

## 3. Content traceability

`Data/traceability.csv` — 188 rows of `chapter, item_id, type, textbook_page,
pptx_file, slide_number, language, status`, covering every concept, formula,
theorem, example and question in the five built chapters, in both languages.

Every concept carries a textbook page number taken from the printed folio of the
Bangla edition. The page map (`book page = PDF page − 5`) was verified against
pp. 1–8.

**Concept count per chapter:** 17, 19, 12, 13, 12 (73 total).

## 4. Machine-readable corpus

| Measure | Value |
|---------|-------|
| Text-bearing slides indexed | 526 |
| Lexical terms in the index | 2,146 |
| Distinct math symbols indexed | 29 |
| Decks with SHA-256 recorded | 10 |

Exported from the generated PPTX files, so the corpus matches what ships. The
same claim is written into each deck's document properties (`comments` field), so
a reader of the PPTX alone can find the corpus.

## 4a. Typography (checked by inspecting the OOXML)

| Check | Result |
|-------|--------|
| Unicode superscript characters left in decks (`ᵐ ⁿ ⁰ …`, no glyph in the Bangla face) | 0 — all converted to real superscript runs (`baseline="30000"`, 72% size) |
| Math notation runs assigned Cambria Math | 654 runs across the five Bangla decks (492 in CH02 alone), and the same set in the English decks |
| Glyphs missing from *both* bundled faces (`∅ ∈ ∉ ∪ ∩ ⊂ ⊆ ∴ ✓ ⟹ ⟺`) | 10 characters — these now name Cambria Math explicitly instead of depending on PowerPoint's silent substitution |
| Stray non-Bengali character in Bangla text | 1 found (U+0562 Armenian `բ` inside "বাস্তব" in ch05), fixed |

Superscripts were converted after a preview render showed `aᵐ × aⁿ = aᵐ⁺ⁿ`
rendering as `a▯ × a▯ = a▯▯▯`. The preview renderer cannot draw superscripts, so
this row is verified by reading `a:rPr/@baseline` in the slide XML, not by the
image.

## 5. What could not be tested

These are **NOT TESTED** and are not claimed as working:

* **Rendering in Microsoft PowerPoint, LibreOffice or Keynote.** No office suite
  is installed here. Layout was validated by measurement (`check_layout.py`),
  geometry rules (`validate_decks.py`) and an approximate PIL renderer, not by a
  real layout engine. Font metrics match Calibri/Nirmala UI closely, but a real
  render can still differ by a line.
* **Animations and transitions.** None were added. There is no `p:timing` in any
  slide. Step-by-step teaching is done by splitting steps across lines and
  slides, which does not depend on the animation engine.
* **Print and PDF export.** Not attempted.
* **Windows-only fonts.** Bangla decks specify Nirmala UI (present on Windows and
  in Office). The bundled Noto Sans Bengali is what the fit checks measured and
  is a close metric match; on a machine with neither font, PowerPoint will
  substitute and line breaks may shift.
* **Actual Office behaviour of the cross-deck language link.** The relationship
  target `../English/Chapter-0N-English.pptx` is relative and exists in the
  repository, which is what makes it work when both folders travel together. It
  has not been clicked in a real PowerPoint session.

## 6. Known content gaps

**This is the most important section of this report.**

* **12 of 17 chapters are not built** (6–17). No decks exist for geometry,
  trigonometry, series, statistics or mensuration.
* **Built chapters are partial.** 36 pages were read closely enough to teach, out of the
  110 pages chapters 1–5 span (the whole book has 344 body pages). Each deck names its own gap on the exercise slide; for example
  Chapter 3 omits the remainder theorem, factor theorem and algebraic fractions
  (pp. 54–74), and Chapter 5 omits the quadratic formula and the nature of roots
  (pp. 106–110).
* **Board-question database is small and honest.** 21 questions, of which the
  ones marked `verified: true` are textbook examples or exercises with a page
  number; the rest are `board_pattern` practice with no board or year attribution
  because no board paper could be authenticated here.
* **No OCR.** The textbook PDFs are scans without a text layer, so nothing was
  machine-extracted. Concepts were read from rendered page images, which is
  slower but does not misread an exponent.

## 7. Reproduction

```bash
python Scripts/generation/build_all.py
python Scripts/generation/build_corpus.py
python Scripts/validation/check_layout.py
python Scripts/validation/validate_decks.py
python Scripts/validation/audit_links.py
python Scripts/validation/audit_duplicates.py
```

All six exit 0 on the current tree.


## Second build wave — chapters 11, 12, 13, 17

Measured after rebuilding every deck and re-running all audits.

| Check | Result |
|---|---|
| Decks | 18 (9 chapters × 2 languages) |
| Text-bearing slides | 924 |
| Bangla/English parity | PASS in all 9 chapters (63/56/50/47/48/54/49/54/41 each side) |
| Overflowing text frames (`check_layout.py`) | 0 |
| Structural problems (`validate_decks.py`) | 0 |
| Hyperlinks: internal / external / broken | 2,952 / 924 / 0 |
| Duplicate decks | 0 (18 checked, 0 naming problems) |
| Traceability rows | 486 (concepts, formulas, theorems, examples, questions — both decks) |
| Concept audit, traceability | PASS in all 9 chapters |
| Concept audit, completeness | FAIL in all 9 chapters — 58 of 190 chapter pages read (31%) |
| Symbolic checks (`Tests/test_math.py`) | 14/14 PASS |
| Rendering in real PowerPoint | NOT TESTED (no office suite in this environment) |
| Animations | NOT TESTED (none added) |

Two defects found by these new checks and fixed in the generator:

* **Traceability omitted formulas, theorems and worked examples.** The audit
  reported them as "slide reference missing" for every chapter. Fixed by
  recording their slide indices and emitting rows for them.
* **A partial build erased the traceability CSV.** `build_all.py --chapters 13`
  rewrote `Data/traceability.csv` with only chapter 13's rows. Fixed by merging
  rows for chapters that were not rebuilt.

Also fixed: formula slides overflowed their cards when a chapter had more than
five formulas (chapter 11 has eight); formulas now paginate four to a slide, and
the long Bengali cover title of chapter 11 now sizes itself to fit.


## Render pass — the first time the decks were looked at

LibreOffice Impress was installed in this environment and every deck was converted
to PDF and inspected (`Scripts/validation/render_check.py`, results in
`Render-Check.md`). All 18 decks: page count equals slide count, 0 text blocks
outside the page, 0 colliding text blocks.

Defects found by looking, and fixed:

* the language-switch button label was repainted in the theme's hyperlink colour,
  making white-on-teal into navy-on-teal. External links now attach to the shape,
  not the run.
* solution-step panels were a fixed 3.6 in tall, so a three-line solution sat at the
  top of a mostly empty box. Panels are now sized from the line count and the
  answer/check cards follow them.
* the "view alternative solution" button was pinned at 5.08 in and drifted away from
  the answer it belongs to; it now sits beside the answer row.
* the formula slide printed its section name as both kicker and title.
* the new frequency-polygon figure put its tick labels on top of the bars, which
  `validate_decks.py` reported as 16 spilled-text problems. Tick labels moved below
  the axis; back to 0 structural problems.


## Third build wave — chapter 6 (geometry)

Chapter 6, *Lines, Angles and Triangles*, is built in both editions: 46 slides each,
parity PASS. Pages read: 111, 113, 115, 117, 119, 121, 123, 125 (8 of the chapter's
25 pages). Content: 13 concepts, 5 formulas, 2 theorems with full proofs and their
corollaries, 2 worked examples, 3 questions with alternative solutions.

The theorem slide was extended: it now carries given information, a stepwise proof,
the corollaries and a figure. The figure engine draws Euclid's parallel-line diagram
(eight numbered angles, transversal, intersection points P and Q), the vertically
opposite angle crossing, the angle-sum construction with CE ∥ BA, and a labelled
triangle.

Two validator bugs surfaced while drawing these and were fixed, not worked around:

* `validate_decks.py` treated every large shape as a container, including a
  connector whose bounding box spans the whole figure, so labels drawn beside the
  line were reported as spilling out of a card. A card is now a filled shape only.
* `render_check.py` reported a collision between "A" and "B" and the point label
  "P". PyMuPDF had merged two labels that share a baseline into one wide
  multi-line block. Merged-label artifacts are now excluded, and blocks that merely
  touch along a shallow band are no longer counted.

Both decks pass: 46 pages rendered, no text off-page, no collisions.


## Fourth build wave — chapter 7 (practical geometry)

Chapter 7, *ব্যবহারিক জ্যামিতি / Practical Geometry*, built in both editions: 39
slides each, parity PASS. Pages read: 136, 138, 139, 141, 143, 150 (6 of 16).
Content: 7 concepts, 3 constructions (base + base angle + sum of the other sides;
the difference variant; a square from its perimeter) each with steps and proof,
3 formulas, 2 worked examples, 3 questions with alternatives.

The construction figures are computed, not sketched. For Construction 1 the
perpendicular bisector of CD, the point A on BF and the point R were solved so that
AC = AD actually holds in the drawing; the first attempt drew BF as a stray
horizontal segment and was wrong, which the render caught. For Construction 2 the
points B, C, D, A, E were placed from one angle and one length so that AD = AC.

The theorem slide now takes an optional `kicker`, so a construction is headed
"অঙ্কন ও প্রমাণ / Construction and proof" instead of "প্রমাণ".

Coverage caveat recorded in the deck itself: pages 144–149 (trapezium and the
remaining সম্পাদ্য) are not included yet.


## Fifth build wave — chapter 15 (area theorems)

Chapter 15, *ক্ষেত্রফল সম্পর্কিত উপপাদ্য ও সম্পাদ্য / Area Related Theorems and
Constructions*, built in both editions: 32 slides each, parity PASS. Pages read:
285, 286, 287, 289 (4 of 9). Content: 5 concepts (area and the unit square,
rectangle and square formulas, congruent-equal-area vs the false converse,
same base / same parallels, the two corollaries), Theorem 36 with its proof and
corollaries, Theorem 37, and সম্পাদ্য ১৩ (a parallelogram equal in area to a
triangle) with its proof.

Two figures were corrected after rendering. Theorem 36 had F labelling the bottom
corner instead of the foot of the perpendicular from C on AD, which is exactly the
point the proof needs. Construction 13 had F inside the parallelogram instead of on
the parallel through A. Both are now placed from the construction's own conditions.

Coverage caveat in the deck: Theorems 38–40 (including Pythagoras, pp. 287–289),
Constructions 12 and 14, and Exercise 15 are not included yet.


## Sixth build wave — chapter 8 (circle)

Chapter 8, *বৃত্ত / Circle*, built in both editions: 39 slides each, parity PASS.
Pages read: 152, 153, 154, 158 (4 of 22). Content: 7 concepts (circle, concyclic
points, interior and exterior, chord and diameter, arc, central angle, inscribed
angle), Theorem 17 with both corollaries, Theorem 18, Theorem 20, four formulas,
two supplementary worked examples and three questions with alternatives.

Both proofs on the slides are the book's own, step for step, including the reason
"[perpendicular from the centre bisects a chord]" and the RHS congruence in
Theorem 18. The figures were checked against the textbook: Theorem 17 shows the
right-angle marker at M, Theorem 20 shows the dashed A–D through O with D on the
circle.

Two things are labelled as mine, not NCTB: the worked examples in this chapter are
supplementary applications (marked so in their source line), and Question 2 is marked
`verified: false` because it is an application I wrote, not a textbook item.

Coverage caveat in the deck: cyclic quadrilaterals, the tangent theorems,
Constructions 12–16 and Exercise 8 (pp. 155–173) are not included yet.


## Seventh build wave — chapter 10 (distance and elevation)

Chapter 10, *দূরত্ব ও উচ্চতা / Distance and Elevation*, built in both editions: 36
slides each, parity PASS. Pages read: 197, 199, 201, 202 (4 of 8). Content: the five
concepts the book opens with (why the topic matters, horizontal line / vertical line /
vertical plane, angle of elevation, angle of depression, and how a problem becomes a
right triangle), four worked examples from the book with their full algebra — the
75 m tower at 30°, the 105 m tree at 60°, the minar seen at 60° and then 45° after
moving 42 m back, and the broken pole at 30° — and three exercise questions with
alternatives (shadow and elevation, minar distance, ladder at 45°).

A real content bug was caught here and fixed, and it is the reason a new validator
exists. One Bangla sentence had picked up two Chinese characters ("水平") where the
word should have been "দৃষ্টিরেখার". Nothing in the layout or render checks can see
that: the glyphs simply do not appear in the Bengali font. `Scripts/validation/audit_text.py`
now scans every chapter file for CJK and Hangul characters and reports the JSON path;
it is part of the suite and currently reports 0 hits across all 14 chapters.

Details worth noting: exercise question 1 is easy to misread. The Bangla says the
square of the pole's length is one third of the square of the shadow's, not that the
shadow is a third of the pole. Read correctly, s = √3·h and the answer is 30°, which
matches option (খ).

Coverage caveat in the deck: Examples 3 and 4 and exercise questions 9–14 on pages
200–204 are not included yet.


## Eighth build wave — chapter 9 (trigonometric ratios)

Chapter 9, *ত্রিকোণমিতিক অনুপাত / Trigonometric Ratios*, built in both editions: 40
slides each, parity PASS. Pages read: 174, 175, 177, 178, 180 (5 of 23). Content: the
naming of the sides relative to an angle (hypotenuse, opposite, adjacent — with the
book's own ∠PON / ∠OPN figure), the Greek letters the chapter introduces, the proof
that the three ratios are constant for a fixed angle, the definitions of all six
ratios, the note that sin θ is not a product, the derivation of tan θ = sin θ ⁄ cos θ
by dividing through by OP, and the textbook's own relations box (reciprocals plus
sin²+cos²=1, sec²=1+tan², cosec²=1+cot²). Three worked examples and three questions.

The constancy proof is the deck's theorem slide, and its figure is drawn the way the
book draws it: two perpendiculars PM and P₁M₁ from different points on the same arm,
with the right-angle markers, so the similar-triangle argument is visible rather than
asserted.

Two new SymPy checks were added for this chapter — the four identities and the
29-21-20 triangle of the activity box (cos²θ − sin²θ = 41/841). The identity check
failed on its first run: `simplify(tan+cot−sec·csc)` returns tan(t)+cot(t)−2/sin(2t)
rather than 0, so the test now writes the left side in sin and cos and reduces over a
common denominator. The suite is at 16/16.

Coverage caveat in the deck: the values for 30°, 45° and 60° (p. 179), the ratios at
0° and 90° (p. 181), the identity work on pp. 182–187 and Exercise 9 (pp. 188–196)
are not included yet.


## Ninth build wave — chapter 14 (ratio, similarity and symmetry)

Chapter 14, *অনুপাত, সদৃশতা ও প্রতিসমতা / Ratio, Similarity and Symmetry*, built in
both editions: 38 slides each, parity PASS. Pages read: 266, 267, 268, 269 (4 of 19).
Content: the book's seven properties of ratio and proportion verbatim, including the
Bangla names for invertendo, alternendo, componendo and dividendo; the two geometric
proportions on pages 267 (equal heights give areas as bases, equal bases give areas as
heights); Theorem 28 with its full area proof and both corollaries; and Theorem 29,
the converse, with its proof. Theorem 30 (the angle bisector) is stated as a concept
with its result but its proof is explicitly marked as not yet in the deck.

The figure for Theorem 28 reproduces the book's Figure 1 — triangle ABC, DE ∥ BC, and
the two crossing joins BE and CD that the area argument needs. Without them the proof
on the slide would refer to triangles that are not drawn.

The new foreign-script audit caught a second real bug here: a Devanagari "ख" in the
word "খণ্ডের" (it had been typed into a Bangla sentence). The validator now also scans
the Devanagari block, excluding U+0964/U+0965 — the danda is the ordinary Bangla full
stop and must stay allowed. After the fix: 0 hits across 16 chapter files.

Coverage caveat in the deck: the proof of Theorem 30 (pp. 269–270), the similarity
ratio theorems, symmetry (pp. 271–280) and Exercise 14 (pp. 281–284) are not included.


## Tenth build wave — chapter 16 (mensuration), and the chapter set is complete

Chapter 16, *পরিমিতি / Mensuration*, built in both editions: 30 slides each, parity
PASS. Pages read: 294 and 296 only — 2 of 32. This is by far the thinnest deck in the
series and the deck says so on its own exercise slide. It covers the definition of
measurement (measure = quantity ⁄ unit), the triangle area formula and its use for
polygons, Heron's formula with the book's derivation result, and the equilateral
triangle: the height (√3 ⁄ 2)a, the area (√3 ⁄ 4)a², the full derivation, two worked
examples and two questions.

With this, all 17 chapters of the textbook exist as decks in both languages. That is a
structural milestone, not a coverage milestone: 13 of the 17 decks are partial and the
concept audit fails all 17, which is the honest state.

Chapter-by-chapter coverage, printed from the chapter JSON files (pages
inspected / chapter pages):
1 (8/20) 2 (9/22) 3 (7/32) 4 (5/18) 5 (7/18) 6 (8/25) 7 (6/16) 8 (4/22) 9 (5/23)
10 (8/8) 11 (6/19) 12 (6/25) 13 (6/17) 14 (4/19) 15 (6/9) 16 (2/32) 17 (4/19).
Total 101 of 344 pages = 29%.

Correction: prose paragraphs in this report used to carry a hand-written coverage
list, and adding those numbers by hand gave wrong totals — 73, and before that 83,
against a true 101, because several chapters had been undercounted. The numbers
above are now printed from the data, and they are the ones the final report uses.
## Eleventh build wave — chapter 10 completed (first chapter to PASS the audit)

Chapter 10 now covers all 8 pages: 197, 198, 199, 200, 201, 202, 203 and 204. It grew
from 36 to 72 slides per edition and is the **first chapter whose concept audit PASSES**
— 8/8 pages, 100%, traceability PASS, completeness PASS.

What the four new pages added:
- p. 198 — the book's own drawing rule, which is easy to skim past and matters a lot:
  a 30° diagram must have base > perpendicular, 45° base = perpendicular, 60° base <
  perpendicular. Also the worked statement of Example 1.
- p. 200 — Example 3 (the 18 m ladder, sin 45°, h = 12.728 m), Example 8 (the kite
  post: 7 m up, depression 30°, so the post is 14 m — the step that turns a depression
  angle into an angle of the triangle is ∠ACB = ∠DBC, alternate angles), and the
  three-part activity where ∠CAE = 60°, ∠ADB = 30°, AC = 36 m give AB = 18√3 m,
  AD = 36√3 m and CD = 72 m.
- pp. 203–204 — the whole exercise, now listed question by question.

Seven new questions were authored with full solutions and one alternative each:
Exercise 8 (house, 20√3/3 ≈ 11.55 m), 9 (pillar, 25√3/2 ≈ 21.65 m), 10 (minar,
30(3+√3) ≈ 141.96 m), 11 (tower and river, 16√3 ≈ 27.71 m and 16 m), 14 (∠CAD = 30°,
BC = 48 m, perimeter 192 + 96√3 ≈ 358.28 m), creative 5(b) (ladder lowered
15 − 8√3 ≈ 1.14 m) and model MCQs 3–4 (BC = 4 m, AB = 4√3 m).

Each answer was cross-checked a second way: the minar by substituting back into
tan 30°, the triangle 14 case by the cosine rule (AD = 96√3), the ladder by
Pythagoras. Exercise question 2 is figure-dependent — the printed figure cannot be
reconstructed reliably from the page image, so it is listed but left unsolved rather
than guessed.


## Twelfth build wave — chapter 15 grows to 6 of 9 pages

Added from pages 288 and 290: the closing step of Theorem 37 (the CL = EK argument that
makes two parallelograms on the same base equal), Theorem 38 — Pythagoras — with its
full square-on-the-hypotenuse proof, and Construction 14, the triangle equal in area to
a quadrilateral. Chapter 15 went from 32 to 43 slides per edition, coverage 4/9 to 6/9.

Two real errors were caught by looking at the render rather than trusting the code:

1. The first Pythagoras figure was geometrically wrong. I had placed the three squares
   by eye, and two of them were not attached to the sides they claimed. It was replaced
   with coordinates computed from the triangle itself — legs 1.0 and 1.2 in units, the
   hypotenuse square built from the outward normal of AB, and the perpendicular's foot
   M found by projection.
2. The corrected figure still drew its "squares" 17% too wide, because the drawing box
   is 4.55 x 3.9 inches: a unit in x is wider on screen than a unit in y. The figure
   coordinates are now built in true units and scaled by 0.217 in x against 0.253 in y,
   so the squares render square. The same latent problem exists in every figure drawn
   with axis-aligned shapes in the other chapters; triangles are barely affected, but
   any figure claiming a square or a circle radius is worth re-checking.

An over-long text label added to that figure also pushed one frame past its box
(47.6pt needed against 17.3pt available); the label was removed and the decks are back
to 0 overflowing frames.


## Thirteenth build wave — chapter 15 completed; two chapters now pass the audit

Chapter 15 went from 6 to 9 of 9 pages (291, 292 read, plus the exercise pages) and from
43 to 78 slides per edition. Its concept audit now PASSES, so chapters 10 and 15 are the
only two of seventeen that clear it.

New content: Construction 15 (the parallelogram of given angle equal in area to a
quadrilateral, with the AF-midpoint step and its proof), the extended Pythagoras pair
from the exercise (acute: AB² = AC² + BC² − 2BC·CD; obtuse: + 2BC·CD), the trapezium
area formula, and Exercise 15 questions 1, 2, 3, 6, 8, 10, 13 plus model questions 1
and 2 — each with a default solution, a verification, and one alternative.

Question 11 of the exercise ("PB² + PC² = 2PA²" in an equilateral triangle) was left
out. The statement as read does not hold at the midpoint of BC, so either the figure or
my reading of it is wrong, and the honest move was to skip it rather than publish a
"proof" of something false. The deck's exercise slide says so.

Two things went wrong in the tooling and are worth recording:
- A heredoc that was supposed to write a 200-line patch script silently wrote nothing
  and returned exit code 0. No data was changed, but the lesson is that a heredoc
  writing a large file needs verifying before the following command chain is trusted;
  the patches were rewritten with the file editor and applied in three stages.
- A text label added inside the Pythagoras figure overflowed its frame (47.6pt needed,
  17.3pt available). It was removed, and check_layout is back to 0 overflowing frames.

Coverage after this wave: 104 of 344 pages (30%), printed from the chapter JSON files.
Chapter 10 is 8/8 and chapter 15 is 9/9; chapter 16 is 2/32.
