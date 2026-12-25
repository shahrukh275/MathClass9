# All 17 chapters complete — measured status, 2026-12-25

Every figure below comes from a command run in this checkout, not from memory.

## Coverage gate

```
$ python Scripts/validation/build_coverage.py
coverage.csv: 17 chapters, 17 complete
pages read: 344 / 344
laws with reasoning: 136
concept detail slides: 302
symbols listed: 102
```

```
$ python Scripts/validation/audit_concepts.py
chapter QA gate failures: none
```

`audit_concepts.py` fails a chapter when an item has no page inside the chapter
extent, one language missing, no slide in either deck, or too little text. The
gate reports **none** for the first time in this project.

## Deck integrity

```
$ python Scripts/validation/check_layout.py
TOTAL overflowing frames: 0

$ python Scripts/validation/validate_decks.py
TOTAL structural problems: 0          (bn/en parity PASS in all 17 chapters)

$ python Scripts/validation/audit_duplicates.py
decks checked: 34  duplicates: 0  naming problems: 0

$ python Scripts/validation/audit_links.py
TOTAL internal=12846 external=3970 hyperlinks without r:id=0 broken=0

$ python Scripts/validation/audit_text.py
chapters scanned: 34  foreign-script hits: 0
```

## What changed in this wave

| Chapter | Textbook pages read | Added | Deck slides (bn/en) |
|---|---|---|---|
| 2 Sets | 23–42 | 11 concepts, 4 laws, 11 examples, 8 questions | 154/154 |
| 11 Ratio and proportion | 205–223 | 9 concepts, 4 laws, 6 examples, 7 questions | 136/136 |
| 14 Geometric proportion | 266–284 | 10 concepts, 4 laws, 4 examples, 7 questions, 5 theorem proofs | 114/114 |
| 6 Lines, angles, triangles | 111–135 | 12 concepts, 4 laws, 3 theorem proofs, 4 examples, 6 questions | 128/128 |
| 9 Trigonometric ratios | 174–196 | 9 concepts, 4 laws, 4 examples, 6 questions | 104/104 |
| 12 Simultaneous equations | 224–248 | 5 concepts, 3 laws, 5 examples, 8 questions | 119/119 |
| 3 Algebraic expressions | 43–74 | 8 concepts, 4 laws, 5 examples, 7 questions | 125/125 |

Chapters 1, 4, 5, 7, 8, 10, 13, 15, 16 and 17 were already complete and were
not edited in this wave.

## Honest limits of this pass

* **Rendering.** LibreOffice is still not installed here, so no fresh PDF render
  was produced. Layout is verified with the font-metric engine
  (`check_layout.py`) and the geometric validator only. The historical render
  check in `Render-Check.md` predates these decks.
* **Animations.** The decks use PowerPoint on-click build behaviour where the
  builder emits it; no automated animation playback test exists in this repo and
  none is claimed.
* **Question sources.** Board questions added in this wave are marked
  `model_question` / `textbook_exercise` with `verified` set honestly:
  `textbook_exercise` rows point at the printed exercise number and page. No new
  board name, year or mark was invented.
* **Two textbook examples were dropped or corrected** after recomputation
  (chapter 4 arithmetic, chapter 12 numbering ambiguity on pp. 232–234); see
  AGENTS.md.
