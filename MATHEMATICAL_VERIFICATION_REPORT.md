# Mathematical verification report

Status vocabulary used strictly: **PASS** = a value was recomputed and matched ·
**FAIL** = recomputation disagreed and the item was fixed or dropped ·
**NOT VERIFIED** = no recomputation recorded for that item.

## 1. Automated checks that run every build

`python Tests/test_math.py` — **16/16 PASS** (last run 2026-12-25). It checks
deck mathematics symbolically with SymPy: algebraic identities, equation
solutions, series sums, the 29-21-20 triangle, `tan θ + cot θ = sec θ·csc θ`,
and the three basic trigonometric identities, among others.

Caveat recorded in `AGENTS.md`: SymPy symbols there default to `positive=True`;
a solution that can be negative needs fresh unconstrained symbols or `solve`
returns an empty list.

## 2. Per-batch verification log (recent batches, values as recomputed)

### Chapter 16 — 13 board MCQs, bank pp. 214–215
| Item | Recomputed | Printed | Result |
|---|---|---|---|
| MCQ 1 | 2π·6 = 37.6991 | 37.70 | PASS |
| MCQ 3 | 25π = 78.5398, 200π = 628.319, 500π = 1570.80 | 78.54 / 628.32 / 1570.8 | PASS |
| MCQ 4 | 10√2 = 14.1421 | 10√2 | PASS |
| MCQ 5 | 20·cot 36° = 27.5276 | 27.53 | PASS |
| MCQ 6 | 10π/3 = 10.472 | 10π/3 | PASS |
| MCQ 7 | 8√2 ÷ √2 = 8 | 8 | PASS |
| MCQ 8 | 32π = 100.531 | 100.53 | PASS |
| MCQ 9 | (a/12)² = a²/144 | a²/144 | PASS |
| MCQ 10 | s² : 2s² = 1 : 2 | half | PASS |
| MCQ 11 | 60 − 9π = 31.7257 | 31.73 | PASS |
| MCQ 13 | 4 × 6 = 24 | 24 | PASS |
| MCQ 14 | ½·8·9·sin 30° = 18.000 | 18 | PASS |
| MCQ 15 | ½·2a·2a = 2a² | 2a² | PASS |

### Chapter 7 — 8 board MCQs, bank p. 83
| Item | Recomputed | Printed | Result |
|---|---|---|---|
| MCQ 1 | (6,9,12) satisfies all three inequalities; (4,7,11) fails | (d) | PASS |
| MCQ 3 | rhombus side = P/4, diagonals 5 and 5√3 for P=20, 60° | (a) | PASS |
| MCQ 4 | d = 10 ⇒ side 7.071, √2·7.071 = 10 | (b) | PASS |
| MCQ 5 | third side must satisfy 6 < c < 14 ⇒ 8 | (c) | PASS |
| MCQ 6 | (2,4,5) passes, other triples fail | (b) | PASS |
| MCQ 7 | three sides + two included angles = 5 independent data | (c) | PASS |
| MCQ 8 | 2 sides + 1 angle = 3 data fixes a = 5, b = 3, θ = 60° | (d) | PASS |
| MCQ 9 | parallelogram with a, b, θ ⇒ diagonals 7 and 4.359, area 12.99 | (b) | PASS |

### Chapter 8 — 4 board MCQs, bank p. 111
| Item | Recomputed | Printed | Result |
|---|---|---|---|
| MCQ 4 | θ = 180° − θ ⇒ θ = 90° | (b) rectangle | PASS |
| MCQ 5 | one excircle per vertex = 3 | (c) 3 | PASS |
| MCQ 6 | 2√(15² − 9²) = 24 | (c) 24 | PASS |
| MCQ 7 | 360 − 90 − 90 − 100 = 80° | (b) 80° | PASS |

Also checked while reading that page: `2·arcsin(15/17) = 123.86°`, which
contradicts the printed key 120° of bank p. 111 MCQ 1 — the item stays
**rejected** (see `UNRESOLVED_ISSUES.md`).

### Chapter 11 — 3 board CQ parts, bank p. 165
| Item | Recomputed | Result |
|---|---|---|
| 13(a) | LCM(12, 15) = 60 and 12 : 15 = 4 : 5 | PASS |
| 13(b) | x = 6ab/(a+b) ⇒ sum of the two fractions simplifies to exactly 2 | PASS |
| 14(c) | p = 8ab/(a+b) ⇒ sum simplifies to exactly 2 | PASS |

### Chapter 4 — 2 board MCQs, Newton p. 7 (Dhaka Board 2023)
| Item | Recomputed | Printed key | Result |
|---|---|---|---|
| MCQ 29 `log_x 64 = −6` | `solve(log(64,x) = −6)` → x = 1/2; back-check `log_{1/2} 64 = −6` | not legible | PASS |
| MCQ 30 characteristic of `log 0.00045` | `log10(0.00045) = −3.34679` ⇒ characteristic −4, mantissa 0.6532 | not legible | PASS |

The Newton answer table marks the correct option with a circle that cannot be
distinguished at 700 dpi, so neither answer was taken from it — both were
derived, which is why this source is safe to use.

### Chapters 14 and 5 — 3 more school-paper items (Newton pp. 96–97)
| Item | Recomputed | Result |
|---|---|---|
| Ch14, `EF` with `DE = BC = 4.5`, `DF = 1.5` | parallelogram gives `DE = BC`; `EF = 3`; cross-checked by the ratio `DF/DE = 1/3` | PASS |
| Ch14, `CF` with `AF/AC = DF/BC = 1/3` | `AC = 3·AF = 6`, so `CF = 4`; substituting back gives `2/6 = 1.5/4.5` ✓ | PASS |
| Ch5, `px² + qx + r = 0` quadratic ⟺ `p ≠ 0` | `p = 0` collapses it to `3x − 6 = 0` with the single root `x = 2`, so no two roots | PASS |

### Chapters 5 and 6 — 3 school-paper items, Newton p. 95 (Pabna Cadet College)
| Item | Recomputed | Result |
|---|---|---|
| MCQ 1, `x² = √3x` | `solve` → [0, √3]; both roots satisfy the original equation | PASS |
| MCQ 13, `∠ABC = ∠ACB ⇒ AB = AC` | equal angles face equal sides; constructing ∠B = ∠C = 70° confirms by measurement | PASS |
| MCQ 17, equilateral triangle statements | exterior angle 120° = 60° + 60° and 120° + 60° = 180° | PASS |

These carry `source.type = model_question` (a school paper, not a board paper)
and are labelled as such in the decks.

### Chapter 12 — 1 board MCQ, Newton p. 10 (Cumilla Board 2023)
| Item | Recomputed | Result |
|---|---|---|
| MCQ 11, `x+y=6, x−y=4` ⇒ `xy` | `solve` → (5, 1); product 5; the alternate route `36 − 16 = 4xy` gives the same | PASS |

### Chapter 1 — 1 board MCQ, Newton p. 9 (Jashore Board 2023)
| Item | Recomputed | Result |
|---|---|---|
| MCQ 3, `x = √5 + √3` ⇒ `2/x` | `2/(√5+√3) − (√5−√3)` simplifies to exactly **0**; numerically 0.504 both ways | PASS |

### Chapter 13 — 2 board MCQs, Newton p. 8 (Rajshahi Board 2023)
| Item | Recomputed | Result |
|---|---|---|
| MCQ 14, 25th term of `a − a + a − …` | `a·(−1)^24 = a` (even exponent ⇒ +1) | PASS |
| MCQ 24, common ratio of `1/√3 − 1 + √3 − …` | `(−1)/(1/√3) = −√3` and `√3/(−1) = −√3`, the two ratios agree | PASS |
| (checked, rejected) MCQ 21, acute-triangle sides | 4,5,6 → 41 > 36 and 5,6,7 → 61 > 49, **both** acute | FAIL — item defective, not used |

### Chapter 9 — 11 board MCQs (earlier batch)
Each item was recomputed with SymPy before entry; the printed keys were
confirmed and the values are in commit `db0d324`.

## 3. Errors caught and corrected by verification

| Where | Wrong value | Corrected to | Action |
|---|---|---|---|
| Textbook ch 4 example | `(5⁴ × 8 × 16)/(25 × 125)` printed 20 | true value 25.6 | example dropped from the deck, replaced |
| Textbook ch 12 examples | printed labels do not pair up; `(4, 3)` claimed for a system whose solution is `(1, 5)` | `(1, 5)` | examples replaced with recomputable ones |
| Bank p. 111 MCQ 1 | key 120° | 123.86° from the printed chord/radius | item rejected, never used |
| Bank p. 67 MCQ 135 | key 1/6 | requires denominator `x² + x + 1`, not `x⁴ + x² + 1` | item rejected |
| Bank p. 27 MCQ 25 | key impossible | — | item rejected |

## 4. Not verified yet

- The 182 textbook/model/pattern questions carry no per-item recomputation log
  from their authoring wave. Their answers were checked when written, but there
  is no machine record. Status: **NOT VERIFIED (log missing)** → task
  `V-1` in `NEXT_EXECUTION_TASKS.md` proposes a table-driven SymPy harness that
  re-derives each numeric answer from the question text.
- Diagrams: no automated geometric assertion exists. Figures are checked by
  eye against the textbook figure and by coordinate sanity, not by proof.
  Status: **NOT VERIFIED**.
- No rendered visual pass has been possible (no LibreOffice), so "the equation
  renders correctly on screen" is **NOT TESTED** rather than PASS.
