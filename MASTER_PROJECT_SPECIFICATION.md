# MASTER PROJECT SPECIFICATION

NCTB Class 9–10 General Mathematics — bilingual (Bangla/English) PowerPoint
teaching system. This file is the authoritative specification. It restates
every requirement of the 26-section Master Instruction plus the addendum of
2026-12-25 so that no requirement depends on conversational memory.

Status legend used across the project: **PASS / FAIL / PENDING / BLOCKED /
NOT TESTED / NOT VERIFIED**. A requirement is only *done* when the evidence in
the "Evidence" column exists in this repository.

---

## 1. Roles to hold simultaneously

NCTB Mathematics teacher · SSC examiner · mathematics researcher · NCTB
curriculum specialist · university-admission coach (BUET/DU/CKRUET/GST) ·
educational content developer · Python/Open-XML automation engineer ·
mathematical verification engineer · QA engineer · presentation designer ·
repository manager.

## 2. Scope: the whole book, not one chapter

All **17 chapters** of the NCTB Class 9–10 General Mathematics textbook, both
languages. Mandatory per chapter: every topic and subtopic, definition, rule,
formula, theorem, proof, worked example, exercise and exercise question,
activity (কাজ / নিজে কর), relevant diagram, graph and table, application, and
examination technique. General Mathematics only — no Higher Mathematics
content. Work may be split into chapters and batches, but the objective never
shrinks to a batch.

## 3. Source verification

NCTB textbook is the primary curriculum source (`https://nctb.gov.bd/`).
The school copies are **image-only scans with no text layer**, so every fact
must be read from a rendered page image. `book page = pdf page − 5` (Bangla
edition). A page may only be cited after it has actually been rendered and
read, and every page read must be recorded in that chapter's `pages_inspected`.
Ambiguities are recorded, never guessed (recurring decimals, signs, indices,
fractions, superscripts).

## 4. Complete mathematical explanations

Every problem slide set carries: original question · given · required ·
concept and why the formula applies · formula/rule · full step-by-step
solution · intermediate arithmetic · final answer · independent check ·
alternative method where valid · common mistakes · examination tip.

## 5. Mathematical accuracy

Every numerical answer is recomputed (SymPy where useful) before it enters the
data. Printed answers that contradict arithmetic are corrected or the item is
dropped and the discrepancy logged. Verified results are recorded in
`MATHEMATICAL_VERIFICATION_REPORT.md`.

## 6. SSC board and admission preparation

Question types covered: verified board questions, chapter model questions,
creative questions (CQ), short questions, MCQ, problem-solving, university
admission style, formula-based, conceptual, application. Every board item
records board, year, chapter, topic, source page and a complete solution.
An item that cannot be verified is labelled model / board-pattern /
AI-generated practice — never "board".

## 7. Question-bank sources (supplementary, never a substitute for NCTB)

Udvash SSC 2026 bank (Google Drive), Newton Publications, 10 Minute School
2018, Satt Academy, NCTB portal. See `SOURCE_REFERENCES.md` for URL, access
status and what was actually extracted from each.

## 8. Examination-oriented solutions

Full-mark solution structure, correct presentation, reasoning, formulas,
diagrams, examiner observations, common mark-losing errors, valid faster
methods; 15–30 s MCQ shortcuts where mathematically valid. An **Examiner Trap
& Mark-Protection Alert** appears on suitable solution slides. No guarantee of
"zero deduction" is ever claimed.

## 9. Alternative methods and fastest method

Method 1 full examination solution (default), Method 2 alternative valid
method, Method 3 MCQ/admission shortcut. Three methods are not forced where
only one practical method exists. Fastest method named when a comparison is
meaningful.

## 10. Two complete editions

Bangla edition and English edition with equivalent coverage, typography and
notation. One may never be thinner than the other; slide parity is enforced by
`Scripts/validation/validate_decks.py`.

## 11. Design

16:9, 13.333 × 7.5 in. Palette: canvas #F8FAFC, header #0F172A, royal blue
#2563EB, cyan #22C7D6, white, text #1E293B, border #CBD5E1, gold #F59E0B,
shortcut #ECFDF5/#059669, alert #FEF2F2/#DC2626, final answer #FEF3C7/#D97706.
Fonts: Bangla Noto Sans Bengali / Nirmala UI / Kalpurush; English Aptos /
Arial / Calibri; math via Cambria Math. Body ≥18 pt, side notes ≥15 pt,
headings ≥22 pt. No emoji or exotic glyphs in slide text.

## 12. Slide structure

Cover · navigation · contents · chapter navigation · introduction · objectives
· concepts · definitions and rules · formula sheets · theorems and proofs ·
worked examples · exercise questions · full solutions · diagrams and graphs ·
common mistakes · exam tips · alternative methods · MCQ shortcuts · chapter
practice · MCQ practice · CQ practice · verified board questions · admission
questions · chapter question analysis · revision · chapter summary · full-book
revision · formula collection · final assessment.

## 13. Dual-track navigation

Each deck opens with a mode selector (বাংলা ভার্সন / English). Home, previous,
next, chapter menu, section navigation, return to chapter, and an explicit
language switch. Sequential navigation must never leak into the other
language; a deck ends on "বাংলা ভার্সন সমাপ্ত / হোম স্ক্রিনে ফিরুন" or "End of
English Version / Return to Home". All hyperlinks are audited.

## 14. Question-by-question flow

Question → complete solution → next question, with side notes, examiner
alerts, alternatives and final answer. No question is skipped as "repetitive".

## 15. Animation

Solution lines, side notes and final answers are revealed on click, not all at
once: real `<p:timing>` on-click sequences built through Open XML. Animations
must be *tested* before being called working; untested means "NOT TESTED".

## 16. Visualisation

Number lines, algebraic diagrams, constructions, coordinate graphs, statistical
charts, tables — mathematically correct only. No decorative diagram that could
mislead.

## 17. Automation

Python, `python-pptx`, `lxml`, SymPy, NumPy, Matplotlib, Pillow, PyMuPDF.
Open XML is edited directly for anything `python-pptx` cannot express. Scripts
are reusable and committed; no placeholder junk (`TODO`, `# add more here`)
is ever committed.

## 18. Four QA gates

1 Source (page read, notation resolved, source recorded) · 2 Mathematics
(recalculated, answer checked, proof checked, diagram correct) · 3 Education
(steps complete, guidance sound, categories correct, bn/en equivalent) ·
4 Presentation (layout, readability, equations, navigation, animation, no
missing slide or asset).

## 19. Progress tracking

`MASTER_PROGRESS_TRACKER.csv/.md` hold chapter-wise and deliverable-wise
status; `SYLLABUS_PROGRESS.md` is generated from the JSON. Totals: chapters,
topics, examples, exercises, questions solved, verified board questions, model
questions, per-language progress, bank inspection progress, outstanding errors
and source issues. Progress counts only completed, verified work.

## 20. GitHub

Single repository, branch `main` only, no pull requests, no force-push, no
invented hashes. Commit and push after a verified batch and confirm the remote
commit. Trackers and documentation are updated in the same commit.

## 21. Error handling

Investigate, document in `UNRESOLVED_ISSUES.md`, never guess silently, never
mark blocked work complete, continue independent work where possible.

## 22. Working method

Per batch: identify source → read pages → read bank pages → write explanations
and solutions → verify mathematics → prepare board/admission questions →
generate Bangla slides → generate equivalent English slides → test →
QA → update trackers → save → synchronise.

## 23. Deliverables

Complete Bangla deck · complete English deck · all chapters covered ·
example and exercise solutions · verified formulas and proofs · accurate
diagrams · SSC board collection · CQ/MCQ solutions · chapter question analysis
· admission practice · source index · formula collection · revision material ·
tested navigation · tested animations · reproducible scripts · progress
tracker · QA report · organised repository.

## 24. Reporting

Every batch ends with the mandated report: project, objective, working unit,
completed, mathematical verification, question-bank status, PowerPoint status,
QA, GitHub status, master progress, next unit. Nothing is reported that was not
done.

## 25. Continuation

Audit the repository before working, resume from the last verified commit, and
prefer the highest-value unfinished task over re-auditing finished work.

## 26. Priorities

1 complete coverage · 2 mathematical correctness · 3 NCTB accuracy ·
4 bank source verification · 5 clarity · 6 examination usefulness ·
7 bn/en equivalence · 8 presentation quality · 9 navigation and animation ·
10 project management · 11 verified synchronisation · 12 accurate deliverables.

---

## Addendum of 2026-12-25 (persistent knowledge base)

Twelve documents must exist and stay current: this file, `PROJECT_CONTEXT.md`,
`MASTER_PROGRESS_TRACKER.csv`, `MASTER_PROGRESS_TRACKER.md`,
`SOURCE_REFERENCES.md`, `QUESTION_BANK_INDEX.md`, `TEXTBOOK_COVERAGE.csv`,
`MATHEMATICAL_VERIFICATION_REPORT.md`, `POWERPOINT_QA_REPORT.md`,
`GITHUB_CHANGELOG.md`, `UNRESOLVED_ISSUES.md`, `NEXT_EXECUTION_TASKS.md`.
They must carry real project values, be regenerated from data where the value
is mechanical, and be read at the start of every session.
Requirements are never discarded because a task spans many sessions.
