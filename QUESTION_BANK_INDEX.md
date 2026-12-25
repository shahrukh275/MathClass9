# Question-bank source index

Every row here was produced by actually opening the file and reading it. If a
field is unknown, it says `unknown` rather than a guess.

## 1. Udvash SSC 2026 question bank — **inspected**

| Field（পাঠ/Field） | Status |
|---|---|
| Source | `https://drive.google.com/file/d/1OSt7_sJxijUwMqjJPtZp1kdyhCLrXfwm/view` |
| Accessible | Yes — page title `SSC General Math Question Bank (Udcash 2026).pdf - Google Drive`; the file downloads through the virus-scan confirm step |
| Downloaded | 206,876,932 bytes, sha256 `68d5928bdbf60f2c5973d2e3c49c791071f2df246e6dfaed09b35c0fa52e79b1` |
| PDF pages | 284 |
| Text layer | **None** — CamScanner images; every page must be rendered and read as a picture |
| Title (PDF metadata) | সাধারণ গণিত (SSC26 Udvash Question Bank) |
| Publisher | উড়্যাশ / Udvash Academic & Admission Care (stated on the cover) |
| Edition | SSC 2026, শর্ট সিলেবাস; copyright date সেপ্টেম্বর ২০২৫ |
| Watermark | Educationblog24.com |
| Board tags printed | Yes — e.g. `[সকল বোর্ড]`, `[ঢাকা.বো. '17]`, `[সি.বো. '২২]`, `[রা.বো. '২২]` |
| Years printed | Yes, as two-digit suffixes (`'17` … `'24`) |
| Chapter mapping | Read from the printed সূচিপত্র on book pages iii–iv (PDF pages 5–6) |
| Tag legibility | Board tags need **230 dpi** crops; at 95–165 dpi `সি.বো.` reads as `সি.বা.` and years blur |
| Page offset | book page = PDF page − 6 (verified on book 24/27/30/67/171/266) |

### Chapter map read from the সূচিপত্র (book page → PDF page = book page + 6)

| Chapter | Topics (T-xx) and book pages | Question sections (book pages) |
|---|---|---|
| 1 Real numbers | T-01 p. 1 … T-09 p. 23 | সংক্ষিপ্ত p. 45, MCQ p. 46, প্র্যাকটিস p. 48 |
| 2 Sets and functions | T-01 p. 33 … T-09 p. 45 | সংক্ষিপ্ত p. 57, MCQ p. 66, প্র্যাকটিস p. 68 |
| 3 Algebraic expressions | T-01 p. 36 … T-06 p. 52 | সংক্ষিপ্ত p. 64, MCQ p. 67, প্র্যাকটিস p. 68, CQ p. 68 |
| 4 Practical geometry | T-01 p. 71, T-02 p. 75 | সংক্ষিপ্ত p. 81, MCQ p. 83, প্র্যাকটিস p. 87 |
| 8 Circle | T-01 p. 90 … T-05 p. 105 | সংক্ষিপ্ত p. 110, MCQ p. 111, প্র্যাকটিস p. 122 |
| 10 Trigonometric ratios | T-01 p. 126, T-02 p. 152, T-03 p. 160 | সংক্ষিপ্ত p. 161, MCQ p. 166 |
| 11 Ratio and proportion | T-01 p. 168, T-02 p. 168, T-03 p. 171 | সংক্ষিপ্ত p. 174, MCQ p. 171 |
| 16 Mensuration | T-01 p. 183 … T-08 p. 210 | সংক্ষিপ্ত p. 212, MCQ p. 214 |
| 17 Statistics | T-01 p. 238 … T-04 p. 244 | সংক্ষিপ্ত p. 259, MCQ p. 266 |
| Model tests | — | মডেল টেস্ট-০১ p. 273, মডেল টেস্ট-০২ p. 277 |

**Its chapter numbers are not NCTB chapter numbers.** The book follows the short
syllabus sequence, so its `অধ্যায়-০৪ ব্যবহারিক জ্যামিতি` is NCTB chapter **7**, its
`অধ্যায়-১০ ত্রিকোণমিতিক অনুপাত` is NCTB chapter **9**, and its mensuration chapter
(printed `অধ্যায়-১৪`, topics ত্রিভুজের ক্ষেত্রফল … পরিমিতি) is NCTB chapter **16**.
Map by topic, never by number. Chapters 1, 2, 3, 8, 11 and 17 happen to coincide.

The book covers the **SSC 2026 short syllabus**, so NCTB chapters 5, 6, 12, 13,
14 and 15 have no question section here at all. Those chapters still carry only
textbook-exercise and model questions.

### Extracted so far

| Chapter | Items | Where they are | Board/year attribution |
|---|---|---|---|
| 3 | 4 MCQ + 2 CQ | `Data/chapters/ch03.json` ids `CH03-Q0012` … `CH03-Q0017` | copied from the printed tags (e.g. `[সকল বোর্ড]`, `[রা.বো. '২২]`, `[সি.বো/ম.বো/য.বো/দি.বো/ঢা.বো]`) |
| 11 | 1 CQ | `Data/chapters/ch11.json` id `CH11-Q0013` | `[চ.বো. '১৯]` → Chattogram Board 2019 |
| 3 | 2 MCQ | `Data/chapters/ch03.json` ids `CH03-Q0018`, `CH03-Q0019` | `[রা.বো. '১৭]` → Rajshahi Board 2017 |
| 17 | 3 MCQ | `Data/chapters/ch17.json` ids `CH17-Q0010` … `CH17-Q0012` | `[সকল বোর্ড]` → all boards, no year printed |
| 2 | 2 MCQ | `Data/chapters/ch02.json` ids `CH02-Q0013`, `CH02-Q0014` | `[দি.বো. '২৪]` Dinajpur 2024, `[ম.বো. '২৪]` Mymensingh 2024 |
| 7 (Udvash ch 4) | 3 MCQ | `Data/chapters/ch07.json` ids `CH07-Q0009` … `CH07-Q0011` | `'২৫` tags: Rajshahi/Chattogram/Mymensingh, Cumilla ×2 |
| 8 | 2 MCQ | `Data/chapters/ch08.json` ids `CH08-Q0010`, `CH08-Q0011` | `'২৫` tags: Dhaka/Cumilla, Rajshahi/Chattogram/Barishal |

Each extracted item stores `source.type = "board"`, `source.board`,
`source.year`, `source.book_page` and `source.pdf_page`, and its solution was
recomputed with SymPy before it was written.

### Items rejected after reading them

| Where | Why |
|---|---|
| Udvash p. 67, MCQ 135 | Denominator unreadable at 95 dpi; the printed answer 1/6 only works if it is x² + x + 1, not x⁴ + x² + 1 |
| Udvash p. 27, MCQ 25 | Its own key says i, ii, but (ii) claims n(P(A∪B)) = 16 while the true value is 8, and (iii) is false too — no option is correct |
| Udvash p. 111, MCQ 1 | Data conflict: PQ = 30 with radius 17 forces ∠POQ ≈ 123.8°, yet the key and the inscribed angle both give 120° |
| Udvash p. 266, MCQ 77 (first read) | The word জোড় was lost in the scan; kept only in the correct "even numbers" form, mean 510 |

## 2. Other question-bank references

| Reference | Status in this repository |
|---|---|
| Newton Publications `Mathematics.pdf` | **Not inspected.** No page of it has been read here, so no question is attributed to it. |
| 10 Minute School SSC 2018 PDF | **Not inspected.** |
| Satt Academy board-exam archive | Home page returns HTTP 200 (see `Resources/Source-Register.csv`), but no question has been read or extracted from it. |

## Rules this index enforces

1. A question may be labelled `board` only when the board tag is printed in a
   source that was actually read; the page number goes into `source.book_page`.
2. A year is recorded only when the source prints one.
3. `[সকল বোর্ড]` is recorded as "all boards" with no year, never narrowed to one
   board.
4. No question is copied from a source that was not opened.
