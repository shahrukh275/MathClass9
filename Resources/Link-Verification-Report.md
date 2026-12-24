# Link Verification Report

Last check: 2026-12-24, from this workspace, with
`python Scripts/validation/check_sources.py`. That script sends a one-megabyte
range request to every URL in [Source-Register.csv](Source-Register.csv) and
rewrites the status columns, so the register and this report cannot drift apart.
The two textbook files were additionally downloaded in full and hashed.

Status words used, exactly as defined in the project brief:

* **VERIFIED** — the file itself downloads (HTTP 200/206 with a PDF body).
* **PARTIALLY VERIFIED** — the page opens but its content was not read, or the
  link is a viewer page rather than the file.
* **UNREACHABLE** — no response from this sandbox (not the same as broken).
* **BROKEN** — a 404-class answer from a reachable server. None found today.

## The two books this repository is built from

| # | Book | Link | Result | Status |
|---|------|------|--------|--------|
| 1 | NCTB General Mathematics, Class 9–10, Bangla (2026 academic year) | https://drive.egovcloud.gov.bd/index.php/s/HwrCrAtDhb9K484/download | `206`, `application/pdf`; full download 106,241,164 bytes, 362 pages | VERIFIED |
| 2 | NCTB Mathematics, English version, Class 9–10 (2026 academic year) | https://drive.egovcloud.gov.bd/index.php/s/xRY6S1rHN20EoMR/download | `206`, `application/pdf`; full download 75,544,812 bytes, 390 pages | VERIFIED |
| 3 | Bangla edition, Google Drive viewer | https://drive.google.com/file/d/1IuuYwHXUpTGHOpumKq-x6Th4h2xf1b9s/view | `200`, `text/html` — the Drive page, not the file | PARTIALLY VERIFIED |
| 4 | English edition, Google Drive viewer | https://drive.google.com/file/d/1qMHB4hCVg-5yPtiV5UoWyGf2Q2gpOAqm/view | `200`, `text/html` — the Drive page, not the file | PARTIALLY VERIFIED |

File hashes of the copies actually read in this workspace:

| File | Bytes | PDF pages | SHA-256 | Text layer |
|------|-------|-----------|---------|------------|
| Bangla edition | 106,241,164 | 362 | `6131d29fe293e9ad88d6a78812b24bed2a457efead895aa0e3ba2885cb0595cb` | none (scanned images) |
| English edition | 75,544,812 | 390 | `d0b7aebc13ae7ee4e593be58deae9dea1171478623f08059a4a29cf6b523bd6a` | none (scanned images) |

Neither PDF is committed here. The licence is the Government of Bangladesh's,
so the repository stores the source link, byte count, page count and hash
instead of redistributing the book.

## Examination and question-bank sources

| # | Resource | Link | Result | Status |
|---|----------|------|--------|--------|
| 6 | Dhaka Education Board, SSC 2027 form-fill notice (17 Oct 2026) | https://www.dhakaeducationboard.gov.bd/data/20261017143905194893.pdf | `206`, `application/pdf`, 1,731,150 bytes | VERIFIED |
| 7 | NCTB assessment guidance effective SSC 2027 (copy hosted by bkhsl.edu.bd) | https://bkhsl.edu.bd/uploads/file_uploads/ssc_exam_2027.pdf | `206`, `application/pdf`, 368,326 bytes | VERIFIED |
| 8 | RS Academy SSC Mathematics board question and solution PDF (2025) | https://rsacademybd.com/wp-content/uploads/2026/01/03.-Math-Board-Question-Solution.pdf | `206`, `application/pdf`, 3,296,169 bytes | VERIFIED |
| 9 | ExaminerPro SSC Mathematics archive | https://examinerpro.com/ssc/ | `200`, `text/html` | PARTIALLY VERIFIED |
| 10 | BD Math SSC board question directory | https://bdmath.com/ssc-board-math-question/ | `200`, `text/html` | PARTIALLY VERIFIED |
| 11 | Satt Academy | https://sattacademy.com | `200`, `text/html` | PARTIALLY VERIFIED |
| 12 | Talimit, SSC 2026 MCQ page | https://www.talimit.net/2026/05/ssc-2026-mcq.html | `200`, `text/html` | PARTIALLY VERIFIED |
| 5 | NCTB textbook catalogue page | https://nctb.gov.bd/pages/static-pages/695b99afc4774958d7b70612 | `curl` exit 000, no response in 45 s | UNREACHABLE |

Sources 8–12 are recorded as **discovery leads only**. No board question in the
repository is attributed to a board, year or mark that was read from one of
them, because the PDF (8) has not been imported and pages 9–12 were not read in
full. Anything not traceable to the textbook is stored as a
`board_pattern` item with `verified: false` and no attribution.

## Two consequences worth knowing

1. **The books are scans, so no text extraction is possible.** Every concept in
   this repository was read page by page from rendered images. OCR was not
   available in this environment (no root for `tesseract`), and a maths book is
   a poor OCR target in any case: one misread sign silently breaks a proof.
2. **The Bangla and English editions do not share pagination** (362 vs 390
   pages). All page references here are to the **Bangla** edition, whose map
   (`book page = PDF page − 5`) is verified against the printed folios. The
   English deck translates the same content; it is not a page reference to the
   English book.

## Standing rules applied here

* No Google Drive ID, PDF URL or file name is invented. Every link in the
  register was either supplied in the project brief or found and then fetched
  successfully before being written down.
* A link that needs permission, login or payment is never described as a free
  download.
* `UNREACHABLE` says only that this sandbox could not reach the host. It is not
  a claim that the site is down.
