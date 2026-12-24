# Link Verification Report

Checked on 2026-12-24 from this workspace with `curl -L --max-time 60 -r 0-1024`
(status code, returned content type and bytes recorded).

| # | Resource | Link | Result | Status |
|---|----------|------|--------|--------|
| 1 | NCTB Class 9–10 General Mathematics — Bangla, direct download (eGovCloud) | https://drive.egovcloud.gov.bd/index.php/s/HwrCrAtDhb9K484/download | `200`, `application/pdf` | VERIFIED |
| 2 | NCTB Class 9–10 Mathematics — English, direct download (eGovCloud) | https://drive.egovcloud.gov.bd/index.php/s/xRY6S1rHN20EoMR/download | `200`, `application/pdf` | VERIFIED |
| 3 | Bangla edition — Google Drive viewer | https://drive.google.com/file/d/1IuuYwHXUpTGHOpumKq-x6Th4h2xf1b9s/view | `200`, `text/html` (Drive viewer page, not the file itself) | PARTIALLY VERIFIED |
| 4 | English edition — Google Drive viewer | https://drive.google.com/file/d/1qMHB4hCVg-5yPtiV5UoWyGf2Q2gpOAqm/view | `200`, `text/html` (Drive viewer page, not the file itself) | PARTIALLY VERIFIED |
| 5 | NCTB textbook catalogue page | https://nctb.gov.bd/pages/static-pages/695b99afc4774958d7b70612 | `curl` exit code 000, no response within 60 s | UNREACHABLE from this sandbox |

## What the local copies are

Both PDFs were downloaded from links 1 and 2 and hashed:

| File | Bytes | PDF pages | SHA-256 | Text layer |
|------|-------|-----------|---------|-----------|
| Bangla edition | 106,241,164 | 362 | `6131d29fe293e9ad88d6a78812b24bed2a457efead895aa0e3ba2885cb0595cb` | none (scanned images) |
| English edition | 75,544,812 | 390 | `d0b7aebc13ae7ee4e593be58deae9dea1171478623f08059a4a29cf6b523bd6a` | none (scanned images) |

Neither file is committed to this repository — the licence is the Government of
Bangladesh's, so the repository stores the verified source links, page counts and
hashes instead of redistributing the books.

## Two consequences worth knowing

1. **The books are scans, so no text extraction is possible.** Every concept in
   this repository was read page by page from rendered images. OCR was not
   available in this environment (no root for `tesseract`), and it is a fair
   question whether OCR would have been acceptable for a maths book anyway, where
   a misread sign or exponent silently breaks a proof.
2. **The Bangla and English editions do not share pagination** (362 vs 390
   pages). All page references in this repository are to the **Bangla** edition,
   whose page map (`book page = PDF page − 5`) was verified against the printed
   folios. The English deck is a translation of the same content, not a page
   reference to the English book.

## Standing rules applied here

* No Google Drive ID, file name or download URL in this repository was invented.
* A link is called VERIFIED only when the response is the expected file type.
  Drive viewer URLs return an HTML page, so they stay PARTIALLY VERIFIED.
* No paid, login-gated or pirated copy is listed anywhere. Only official
  government distribution links are recorded.
