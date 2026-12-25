# Source references

Every source below is listed with what was **actually** done to it. Status
words: ACCESSIBLE / DOWNLOADED / INSPECTED / NOT INSPECTED / NOT REACHABLE.

## 1. NCTB textbook — primary curriculum source

| Field | Value |
|---|---|
| Portal | https://nctb.gov.bd/ |
| Files | Bangla edition 362 pp, English edition 390 pp (image-only scans, **no text layer**) |
| Status | DOWNLOADED and INSPECTED — every cited page was rendered and read |
| Page mapping | `book page = pdf page − 5` (Bangla edition), verified on pp. 1–8 and re-verified on 12 pages up to p. 266 |
| Evidence | `pages_inspected` in every `Data/chapters/chNN.json`; `Reports/Textbook-Coverage/coverage.csv` = 344/344 pages |
| Caveat | The PDFs are not committed to the repository. A fresh checkout must download them again before any *new* page reading. |

Chapter 17 note: its first page is book page 326 = pdf index 330, i.e. the
`+4` index rule stated in `AGENTS.md`; the printed offset stays −5.

## 2. Udvash SSC 2026 General Mathematics question bank — main bank

| Field | Value |
|---|---|
| URL | https://drive.google.com/file/d/1OSt7_sJxijUwMqjJPtZp1kdyhCLrXfwm/view?usp=drivesdk |
| Access path | virus-scan interstitial → `drive.usercontent.google.com/download?id=…&export=download&confirm=t&uuid=…` |
| File | 206,876,932 bytes, 284 pp, CamScanner scan, no text layer |
| Status | DOWNLOADED (`.tmp/udvash.pdf`) and INSPECTED page by page at 150–900 dpi |
| Page mapping | `book page = pdf page − 6`, re-verified on book pages 27, 30, 52, 54, 66, 67, 68, 83, 111, 149, 164, 165, 171, 214, 215, 266 |
| Chapter map | `QUESTION_BANK_INDEX.md` (its chapter numbering mostly coincides with NCTB) |
| Coverage limit | It is the **SSC 2026 short-syllabus** bank: question sections exist only for NCTB 2, 3, 7, 8, 9, 11, 16, 17 (and 17 offers only `[সম্ভাব্য প্রশ্ন]`). Chapters 1, 4, 5, 6, 10, 12, 13, 14, 15 have **no question section**, so they cannot be enriched from this file. |
| Defective printed items | logged in `UNRESOLVED_ISSUES.md`; none entered a deck |

## 3. Newton Publications — SSC Mathematics supplement

| Field | Value |
|---|---|
| URL | https://newtonpublications.com/ebook/ssc_supplement/common/Mathematics.pdf |
| Probe 2026-12-25 | HTTP 206, `application/pdf`, content-length 6,363,347 |
| Status | DOWNLOADED (`.tmp/newton.pdf`, 158 pp) and INSPECTED: contents pp. 2–3, and the full Dhaka 2023 MCQ paper on p. 7 |
| Structure | **One board-year MCQ paper per page.** Text layer exists but is legacy Bijoy (`WvDb‡jvW`), so text extraction is unusable — pages must be read as images at 300 dpi |
| Printed map | *MCQ papers, pp. 7–50*: 2023 boards pp. 7–14 (Dhaka 7, Rajshahi 8, Jashore 9, Cumilla 10, Chattogram 11, Sylhet 12, Barishal 13, Dinajpur 14) · 2022 pp. 16–24 · 2020 pp. 25–33 · 2019 pp. 34–41 · all boards 2018 p. 42 · 2017 pp. 43–50. *CQ papers start at p. 51* (2023 boards pp. 51–59, 2022 pp. 60–68, 2020 pp. 69–70 onward). Pages 95–158 were not yet opened. |
| Page mapping | `pdf index = book page − 1` (verified: contents says Dhaka 2023 MCQ = p. 7, and pdf index 6 carries that header) |
| Value | This is the **answer to the coverage gap**: every chapter, including the nine the Udvash bank does not cover, appears in each paper, and the board + year is printed in the paper's own header — the strongest attribution available |
| Caveat | The answer table at the foot of each page marks the correct option with a distinguishing circle; at 700 dpi the marks are not reliably distinguishable, so answers are **derived mathematically** and the key is not used as evidence |
| Used so far | Dhaka 2023 MCQ 29 and 30 → `CH04-Q0010`, `CH04-Q0011` |

## 4. 10 Minute School — SSC General Mathematics 2018

| Field | Value |
|---|---|
| URL | https://10minuteschool.com/content/wp-content/uploads/2022/05/এসএসসি-সাধারণ-গণিতের-সকল-বোর্ড-প্রশ্ন-সমাধান-২০১৮.pdf |
| Status | NOT REACHABLE from this container in the last attempt (the URL is percent-encoded Bangla and the host blocked the request) — treat as NOT INSPECTED |
| Plan | retry once with a browser user-agent; if it still fails, record the limitation and rely on Newton for 2018 board papers |

## 5. Satt Academy — board question archive

| Field | Value |
|---|---|
| URL | https://sattacademy.com/board-exams/ |
| Probe 2026-12-25 | HTTP 200, `text/html`, 360,355 bytes |
| Status | ACCESSIBLE as a website, **NOT INSPECTED** as a question source (no PDF, no chapter export taken) |
| Plan | only for cross-checking a specific board/year tag that another source prints ambiguously |

## 6. Derived / generated references inside the repository

| File | What it is |
|---|---|
| `QUESTION_BANK_INDEX.md` | chapter map, extracted items, rejected items, tag-reading corrections |
| `Reports/Textbook-Coverage/coverage.csv` | per-chapter page and item counts, COMPLETE/PARTIAL |
| `Data/traceability.csv` | one row per concept / formula / theorem / example / question with its page |
| `Data/corpus/*` | searchable corpus exported from the decks |
| `MASTER_PROGRESS_TRACKER.csv/.md` | book-level status |

## 7. Rules that apply to every source

1. NCTB is authoritative; a bank never overrides the textbook.
2. A board name, year or page may only be written after the printed tag has
   been read at high resolution — no inference from neighbouring items.
3. Every answer is recomputed before it enters a deck.
4. A defective printed item is dropped and logged, never "fixed" silently.
5. Access claims are dated; a source marked NOT INSPECTED has not been used.
