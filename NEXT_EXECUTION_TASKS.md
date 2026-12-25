# Next execution tasks

Ordered by value to the finished product. Each task names the source, the file
it touches and the acceptance test. Work the top item first; do not re-audit
finished work.

## Q-series — board and CQ coverage from the banks

**Q-1: open the Newton PDF for the nine uncovered chapters.** DONE for the map:
MCQ papers pp. 7–50 by board and year, CQ papers from p. 51, `pdf index =
book page − 1`, all read off the printed contents pages and confirmed on p. 7.
Recorded in `SOURCE_REFERENCES.md` §3 and `QUESTION_BANK_INDEX.md`.

**Q-1b (next unit): mine one Newton paper per batch.** Read a whole MCQ paper
(one page, 300 dpi body / 700 dpi fine print), split its 30 items by NCTB
chapter, derive each answer, and append the ones belonging to chapters that
still lack board items. Dhaka 2023 is done (ch4 only). Rajshahi 2023 (p. 8)
next, then Jashore, Cumilla, Chattogram, Sylhet, Barishal, Dinajpur — eight
papers cover 2023 for every chapter; the 2022 and 2020 sets (pp. 16–33) then
deepen it. Acceptance per paper: every extracted item carries the printed
header's board and year, an id that matches its chapter, and an answer derived
with SymPy.

**Q-2: enrich chapters 1, 4, 5, 6, 10, 12, 13, 14, 15 with verified board
items** from whatever Q-1 maps. One chapter per batch: read the page, extract,
recompute every answer, write `CHnn-Q00xx` records, build, run every gate,
update the index, commit.

**Q-3: finish the Udvash CQ sections that were never mined.** Chapter 11 has
CQ items 15–20 on pp. 165–171 that are not yet stored, and chapters 2, 3, 7, 8,
9, 16 have entire CQ sections untouched. CQ parts carry their own printed tags
and are stored as separate questions, so a chapter can gain several items per
page. Acceptance: every CQ part in a chapter either stored with a verified tag
or explicitly listed as rejected.

**Q-4: chapter 17.** The bank prints only `[সম্ভাব্য প্রশ্ন]` for it, which is
not a board attribution. Either find a board-tagged source (Newton / Satt) or
leave the three existing items labelled probable practice — never upgrade them
to "board".

**Q-5: retry the 10 Minute School 2018 PDF** with a browser user-agent; if it
still fails, record the limitation in `SOURCE_REFERENCES.md` and move on.

## V-series — verification

**V-1: a table-driven answer harness.** Add `Tests/verify_answers.py` holding a
`{id: SymPy expression}` table for every stored question whose answer is
machine-checkable, so `python Tests/verify_answers.py` re-derives 231 answers
instead of relying on batch logs. Start with the numeric geometry and
trigonometry items, then algebra. Acceptance: the harness runs green and
`MATHEMATICAL_VERIFICATION_REPORT.md` §4 shrinks.

**V-2: figure assertions.** For each `figure` spec, assert the numeric
relations it is meant to show (e.g. the two circles in a tangent construction
are at distance r₁ + r₂). Assertions go next to the spec, not in prose.

## P-series — presentation

**P-1: a real render pass on a machine with LibreOffice** (or a PowerPoint
COM session). Install the Bengali font first (`Assets/Fonts/NotoSansBengali.ttf`
→ `fc-cache`), render every deck, compare page count to slide count, and record
a fresh `Reports/Final-QA/Render-Check.md`. Closes `UNRESOLVED_ISSUES.md` C4.

**P-2: animation playback test.** Open two decks (one Bangla, one English) and
step every on-click sequence. Record the result per deck in
`POWERPOINT_QA_REPORT.md`. Until then the animation column stays NOT TESTED.

**P-3: exercise-question audit.** Confirm that every textbook exercise question
of every chapter is either stored with a solution or listed as intentionally
excluded, chapter by chapter, against the rendered pages. Report as
`Reports/Final-QA/Exercise-Coverage.md`.

## D-series — documentation that is still thin

**D-1: formula collection deck.** A cross-chapter "all formulas" deck (one per
language) assembled from `formulas` in the 17 chapter files — the master
instruction lists it as its own deliverable.

**D-2: full-book revision deck.** Chapter summaries already exist per chapter;
a book-level revision deck does not.

## Standing rules for every task above

1. Read the page before citing it; high-resolution tag crops for any board/year.
2. Recompute every answer; never propagate a printed value you did not verify.
3. Keep Bangla and English step lists the same length (parity).
4. Run the full gate chain, regenerate the trackers, update the knowledge-base
   documents that changed, then one commit to `main`.
5. Say NOT TESTED when it was not tested.
