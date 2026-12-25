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
| Board tags printed | Yes — e.g. `[সকল বোর্ড]`, `[ঢাকা.বো. '১৭]`, `[সি.বো. '২২]`, `[রা.বো. '২২]`; plus the non-board tags `[সম্ভাব্য প্রশ্ন]`, `[মূল বইয়ের প্রশ্ন]` and school/olympiad names |
| Years printed | Yes, as two-digit suffixes (`'17` … `'24`) |
| Chapter mapping | Read from the printed সূচিপত্র on book pages iii–iv (PDF pages 5–6) |
| Tag legibility | Board tags need **250 dpi or higher** crops; at 95–165 dpi `সি.বো.` reads as `সি.বা.`, `'২৪` blurs into `'২৫`, and `কু.বো.` cannot be told from `সি.বো.` |
| Page offset | book page = PDF page − 6 (re-verified 2026-12-25 on book 27, 30, 52, 54, 66, 67, 68, 83, 111, 149, 171, 266) |

### Chapter map, re-read from the সূচিপত্র (PDF page 5, folio iii) on 2026-12-25

| Chapter (Udvash numbering) | Topics and book pages | Question sections (book pages) |
|---|---|---|
| চ্যাপ্টার হাইলাইটস (০১–০৯) | pp. 1–9 — formula/highlight pages only | **none** — the book has no chapter-1 question section |
| 2 সেট ও ফাংশন (10–35) | T-01 10, T-02 12, T-03 14, T-04 15, T-05 17, T-06 18, T-07 19, T-08 21, T-09 23 | সংক্ষিপ্ত 24, MCQ 25, প্র্যাকটিস 33 |
| 3 বীজগাণিতিক রাশি (36–70) | T-01 36, T-02 38, T-03 41, T-04 49, T-05 51, T-06 52 | সংক্ষিপ্ত 54, MCQ 57, প্র্যাকটিস 68 (CQ set on 52–54) |
| 7 ব্যবহারিক জ্যামিতি (71–89) | T-01 71, T-02 75 | সংক্ষিপ্ত 81, MCQ 83, প্র্যাকটিস 87 |
| 8 বৃত্ত (90–125) | T-01 90, T-02 96, T-03 101, T-04 102, T-05 105 | সংক্ষিপ্ত 110, MCQ 111, প্র্যাকটিস 122 |
| 9 ত্রিকোণমিতিক অনুপাত (126–163) | T-01 126, T-02 135, T-03 140 | সংক্ষিপ্ত 147, MCQ 149, প্র্যাকটিস 161 |
| 10 বীজগাণিতিক অনুপাত ও সমানুপাত (164–182) | T-01 164, T-02 166, T-03 171 | সংক্ষিপ্ত 173, MCQ 175, প্র্যাকটিস 180 |
| 16 পরিমিতি (183–233) | T-01 183, T-02 188, T-03 194, T-04 197, T-05 198, T-06 205, T-07 208, T-08 210 | সংক্ষিপ্ত 212, MCQ 214, প্র্যাকটিস 230 |
| 17 পরিসংখ্যান (234–270) | T-01 234, T-02 238, T-03 241, T-04 244, T-05 247, T-06 250, T-07 255 | সংক্ষিপ্ত 259, MCQ 260, প্র্যাকটিস 266 |
| Model tests | — | মডেল টেস্ট-০১ 271, মডেল টেস্ট-০২ 274 |

**The numbering mostly coincides, but check each chapter, never assume.** In this
SSC 2026 edition the printed chapter numbers equal the NCTB numbers for 2, 3, 7,
8, 9, 16 and 17; only `অধ্যায়-১০ বীজগাণিতিক অনুপাত ও সমানুপাত` is NCTB **11**.
Earlier notes in this repository claimed "its ch 4 is practical geometry (NCTB 7)"
and "its ch 10 is trigonometric ratios (NCTB 9)". The printed সূচিপত্র and the
page headers (`গণিত : অধ্যায়-০৭` above book p. 83, `অধ্যায়-০৯` above p. 149)
disprove both; that claim was withdrawn on 2026-12-25.

The book covers the **SSC 2026 short syllabus**, so NCTB chapters 1 (highlights
only), 4, 5, 6, 10, 12, 13, 14 and 15 have no question section here at all. Those
chapters still carry only textbook-exercise and model questions.

### Extracted so far

| NCTB chapter | Items | Where they are | Printed tag → attribution |
|---|---|---|---|
| 1 | 1 MCQ (Newton p. 9, Jashore 2023 MCQ 3) | `Data/chapters/ch01.json` id `CH01-Q0016` | printed header of the paper: **যশোর বোর্ড ২০২৩, সেট ক** |
| 2 | 2 MCQ (bank p. 27, MCQ 27–28) | `Data/chapters/ch02.json` ids `CH02-Q0013`, `CH02-Q0014` | `[দি.বো. '২৪]` Dinajpur 2024; `[ম.বো. '২৪]` Mymensingh 2024 |
| 3 | 2 MCQ (bank p. 66, MCQ 122–123) | `Data/chapters/ch03.json` ids `CH03-Q0018`, `CH03-Q0019` | `[রা.বো. '১৭]` Rajshahi Board 2017 |
| 3 | 4 MCQ (bank p. 67, MCQ 136–139) | ids `CH03-Q0012` … `CH03-Q0015` | `[সম্ভাব্য প্রশ্ন]` — **probable practice, not a board item** (reclassified 2026-12-25) |
| 3 | 2 CQ | ids `CH03-Q0016`, `CH03-Q0017` | **attribution withdrawn 2026-12-25** — the cited p. 30 holds chapter-2 MCQ 59–71 and chapter 3 has only five CQs (pp. 52–54) |
| 4 | 2 MCQ (Newton p. 7, Dhaka 2023 MCQ 29–30) | `Data/chapters/ch04.json` ids `CH04-Q0010`, `CH04-Q0011` | printed header of the paper itself: **ঢাকা বোর্ড ২০২৩, সেট ঘ** |
| 7 | 11 MCQ (bank p. 83, MCQ 1–9) | `CH07-Q0009` … `CH07-Q0019` | Dhaka 2025 & Sylhet 2017 (MCQ 1); Rajshahi, Chattogram & Mymensingh 2025, Dinajpur 2023 & 2016, Rajshahi 2020/2017/2015, Barishal 2017, Sylhet/Jashore/Cumilla 2016 (MCQ 2); Rajshahi & Dinajpur 2025 (MCQ 3); Sylhet 2025 (MCQ 4, 5); Barishal 2025 (MCQ 6, 7); Cumilla 2025 & 2024 (MCQ 8); Dinajpur 2025 (MCQ 9) |
| 8 | 6 MCQ (bank p. 111, MCQ 2–7) | `CH08-Q0010` … `CH08-Q0015` | Dhaka & Sylhet 2025 (MCQ 2); Rajshahi, Chattogram & Barishal 2025 (MCQ 3); Rajshahi 2025, Jashore 2024, Dhaka 2023 & 2022, Cumilla 2020, Barishal 2019 & 2017 (MCQ 4); Rajshahi 2025 (MCQ 5); Rajshahi 2025, Jashore & Mymensingh 2023 (MCQ 6); Chattogram & Mymensingh 2025 (MCQ 7) |
| 9 | 11 MCQ (bank p. 149, MCQ 1–11) | `Data/chapters/ch09.json` ids `CH09-Q0010` … `CH09-Q0020` | `[রা.বো. '২৩]` ×7, `[সি.বো. '২৫]` ×4, with `[ঢা.বো. '২৪]` and `[রা.বো. '২৪; ব.বো. '২৩, '১৭]` repeats |
| 11 | 4 CQ parts (bank pp. 165, 171) | `CH11-Q0013` … `CH11-Q0016` | p. 171 item 13(ক) `[চ.বো. '১৯]` Chattogram 2019; p. 165 item 13(ক) and 13(খ) `[ঢ.বো. '২৫, '২০]` Dhaka 2025 & 2020; p. 165 item 14(গ) `[ম.বো. '২৫; সি.বো., য.বো. '১৮]` Mymensingh 2025, Sylhet & Jashore 2018. **This chapter has no MCQ section in the bank** — p. 164 opens the CQ theory section directly |
| 12 | 1 MCQ (Newton p. 10, Cumilla 2023 MCQ 11) | `Data/chapters/ch12.json` id `CH12-Q0014` | printed header: **কুমিল্লা বোর্ড ২০২৩, সেট ঘ** |
| 13 | 2 MCQ (Newton p. 8, Rajshahi 2023 MCQ 14, 24) | `CH13-Q0009`, `CH13-Q0010` | **রাজশাহী বোর্ড ২০২৩, সেট খ** from the paper header |
| 16 | 13 MCQ (bank pp. 214–215, MCQ 1–11, 13–15) | `Data/chapters/ch16.json` ids `CH16-Q0011` … `CH16-Q0023` | Dhaka, Chattogram, Sylhet, Barishal, Jashore, Cumilla, Dinajpur and Rajshahi 2025, plus Dinajpur 2023/2024, Dhaka 2022/2023, Barishal 2022/2024, Sylhet 2019/2020/2022, Jashore 2019, Cumilla 2024, all boards 2018 — each item keeps its own printed tag |
| 17 | 3 MCQ (bank p. 266, MCQ 75, 77, 78) | `Data/chapters/ch17.json` ids `CH17-Q0010` … `CH17-Q0012` | `[সম্ভাব্য প্রশ্ন]` — **probable practice, not a board item** (reclassified 2026-12-25) |

Every item stores `source.book_page` and `source.pdf_page`, and its solution was
recomputed with SymPy before it was written. `source.type` is `"board"` only when
the printed tag names a board; a `[সম্ভাব্য প্রশ্ন]` item is stored as
`"model_question"` with the tag quoted verbatim in `source.ref`.

### Board-abbreviation key (what the printed tags actually mean)

The bank prints both `সি.বো.` and `কু.বো.` in one tag on book p. 83 (MCQ 02), and
its chapter-analysis headers use `DB RB Ctg.B BB SB JB CB Din.B MB`. That gives one
unambiguous reading, which is what these decks use:

| Tag | Board | Tag | Board |
|---|---|---|---|
| `ঢা.বো.` | Dhaka | `সি.বো.` | **Sylhet** |
| `রা.বো.` | Rajshahi | `ব.বো.` | Barishal |
| `চ.বো.` | Chattogram | `য.বো.` | Jashore |
| `কু.বো.` | Cumilla | `দি.বো.` | Dinajpur |
| `ম.বো.` | Mymensingh | `সকল বোর্ড` | all boards, no year |

`সি.বো.` is **not** Cumilla. Earlier rows in this repository read it as Cumilla and
were corrected on 2026-12-25 (`CH07-Q0010`, `CH07-Q0011`, `CH08-Q0010`,
`CH03-Q0017`).

### School papers, second and third pages (2026-12-25)

Two more school papers were read whole — Cumilla Cadet College (p. 96) and Sylhet
Cadet College (p. 97) — plus Rajshahi Board 2023 CQ (p. 52).

* `CH14-Q0011` and `CH14-Q0012` (**chapter 14's first two items**) come from the
  Cumilla Cadet figure: `DF ∥ BC`, `AF = 2`, `DF = 1.5`, `BC = 4.5`, `DECB` a
  parallelogram ⇒ `EF = 4.5 − 1.5 = 3` and `CF = 6 − 2 = 4`.
* `CH05-Q0011` from Sylhet Cadet MCQ 10: `px² + qx + r = 0` is quadratic ⟺
  `p ≠ 0` (if p = 0 it is linear, with one root instead of two).
* Sylhet Cadet MCQ 29 (rotational symmetry of a cube) also belongs to chapter 14
  and may be added later; it needs the printed options read again.

**Chapters 10 and 15 still have no item after thirteen pages read.** Rajshahi
2023 CQ (p. 52) has sections ক/খ/গ/ঘ but no height-distance part and no area
theorem, like Dhaka 2023 CQ. Next probe for them: the geometry and trigonometry
sections of the 2022 and 2020 CQ papers (Newton pp. 60–77).

### School papers fill the gap the board papers leave (2026-12-25)

Newton pp. 95–118 are **শীর্ষস্থানীয় স্কুল/কলেজের বহুনির্বাচনি প্রশ্নপত্র** — a
different category from the board papers, so items taken from them are stored as
`source.type = "model_question"` with the printed institution in `ref` and are
**never** presented as board questions.

Book p. 95 (পাবনা ক্যাডেট কলেজ) was read whole and yielded the first items for two
chapters that six 2023 board MCQ papers had not touched:
* `CH05-Q0010` — `x² = √3x` ⇒ solution set `{0, √3}` (the root x = 0 that is lost
  if you divide by x) — MCQ 1
* `CH06-Q0010` — `∠ABC = ∠ACB ⇒ AB = AC` — MCQ 13
* `CH06-Q0011` — equilateral triangle: exterior-angle and straight-angle
  statements i, ii, iii all true — MCQ 17

Chapters **10, 14 and 15** still have no item from any of the nine pages read so
far; they need the CQ papers (Newton pp. 51–94) or a section of the school
papers that contains them.

### Six 2023 papers read end to end — and what they do *not* contain (2026-12-25)

Newton pp. 7–12 (Dhaka, Rajshahi, Jashore, Cumilla, Chattogram, Sylhet 2023)
were each read whole and split by chapter. Across all six, **no item belongs to
NCTB 5 (এক চলকবিশিষ্ট সমীকরণ), 10 (দূরত্ব ও উচ্চতা), 14 (অনুপাত, সাদৃশ্য ও
সমতুল্য) or 15 (ক্ষেত্রফল সংক্রান্ত উপপাদ্য)**. That is not an accident of
sampling: those four chapters are proof- and construction-oriented in the SSC
paper and are examined through **CQ parts**, not MCQs. ch12 came out of Cumilla
MCQ 11 (`x+y=6, x−y=4 ⇒ xy=5`).

Consequence for the plan: **stop looking for ch5/10/14/15 in MCQ papers.** They
must come from the CQ papers (Newton pp. 51–94) or from Udvash CQ sections,
where each part carries its own printed tag.

Defective items met in this pass (not used):
* Sylhet 2023 MCQ 8 — a 30°-60°-90° triangle is **both** right-angled and
  scalene, so "কোন ধরনের ত্রিভুজ" has two correct options.
* Chattogram 2023 MCQ 23 — the stem asks for ক্ষেত্রফল but the four options are
  widths (22, 12, 6, 3.2); the printing is inconsistent, so it was dropped.

### Jashore 2023 paper read in full (2026-12-25)

Newton p. 9 (যশোর বোর্ড ২০২৩, সেট ক) was read whole and split by chapter: it
carries items for chapters 1, 2, 3, 4, 8, 9, 11, 13, 16 and 17, and none for 5,
6, 10, 12, 14 or 15. Chapter 1 was still empty, so it gained `CH01-Q0016`:
with `x = √5 + √3`, `2/x = √5 − √3` by rationalising with the conjugate.

### Rajshahi 2023 paper read in full (2026-12-25)

Newton p. 8 was read end to end (30 MCQ items) and split by NCTB chapter. It
yields items for ch2, 3, 8, 9, 13, 16 and 17 — of which only chapter 13 was
still without board questions, so it gained two: MCQ 14 (25th term of
`a − a + a − …` = `a`) and MCQ 24 (common ratio of `1/√3 − 1 + √3 − …` = `−√3`).

The paper contains **no** item for NCTB 1, 5, 10, 12, 14 or 15, and its MCQ 21
("which set of sides forms an acute triangle", options 2,3,4 / 3,4,5 / 4,5,6 /
5,6,7) has **two correct options** — 4,5,6 and 5,6,7 both satisfy
`a² + b² > c²` — so it is rejected and logged in `UNRESOLVED_ISSUES.md`.

### Second bank: Newton Publications, SSC papers (2026-12-25)

`.tmp/newton.pdf` is a different kind of source: one **board-year MCQ paper per
page**, with the board and year printed in the paper header. Its printed map is
in `SOURCE_REFERENCES.md`. This is the route for the nine chapters the Udvash
bank does not cover, and it overlaps the Udvash years (2017–2023) rather than
repeating them.

First items taken: `CH04-Q0010` (`log_x 64 = −6`) and `CH04-Q0011`
(characteristic of log 0.00045), both from the **Dhaka Board 2023** paper on
p. 7, MCQ 29 and 30.

Reading rule for this source: the answer table at the foot of the page marks the
correct option with a distinguishing circle that is **not reliably legible even
at 700 dpi**. Do not treat it as evidence — derive each answer and let the
mathematics decide, exactly as for the Udvash bank.

### Chapter 11 has no MCQ section (2026-12-25)

p. 164 is the chapter divider plus the CQ theory section (typified analysis,
Concept box, invertendo/alternendo/componendo/dividendo table); pp. 165–171 are
CQ items, each part carrying its own tag. So chapter 11 gains **CQ parts**, not
MCQs: 13(ক) ratio 4:5 with LCM 60, 13(খ) the `ax + bx − 6ab = 0` identity, and
14(গ) the `8/p = 1/a + 1/b` identity. The bank prints no marks for a part, so
`marks` is `"——"` rather than a guess.

### Corrections applied on 2026-12-25 (chapter 7 re-read)

Three stored chapter-7 attributions were wrong; each is now fixed after a
700–900 dpi crop of the printed tag itself:

| Record | Was | Printed tag | Now |
|---|---|---|---|
| `CH07-Q0009` board list | Sylhet, Jashore, Cumilla **2014** | `সি.বো., য.বো., কু.বো. '১৬]` | 2016 (2014 is outside the bank's own 2015–2025 window) |
| `CH07-Q0010` | `[সি.বো. '২৪]` Sylhet 2024 | `[সি.বো. '২৫]` | Sylhet 2025 |
| `CH07-Q0011` | `[সি.বো. '২৪]` Sylhet 2024 | `[সি.বো. '২৫]` | Sylhet 2025 |

### Reading lessons from the chapter 16 extraction (2026-12-25)

| What looked wrong at 150 dpi | What the 400+ dpi crop shows |
|---|---|
| p. 214 MCQ 03 tag read `দি.বো. '২৮` — an impossible 2028 | `দি.বো. '২৪, ২৩` — the ৪ and ৩ blur together |
| p. 215 MCQ 11 tag read `ই.বো.` — no such board | `ঢা.বো. '২৫` — Dhaka Board 2025 |
| p. 215 MCQ 12 looked defective (key ⓑ `½ΔABC` while `½▱ABCD` is the true answer) | key is ⓐ `½▱ABCD`, which is correct; the item was kept |

So a suspected bad key must be re-read at 400 dpi before it is called defective.

### Corrections applied on 2026-12-25 (each one after re-reading the page)

| Item | Was recorded | Printed page shows | Action |
|---|---|---|---|
| `CH03-Q0012` … `CH03-Q0015` | `[সকল বোর্ড]` | p. 67, MCQ 136–139: `[সম্ভাব্য প্রশ্ন]` | reclassified as model questions, tag quoted |
| `CH03-Q0016`, `CH03-Q0017` | p. 30, CQ 18(c) / 19(c), Rajshahi/Cumilla 2022 | p. 30 is chapter 2 MCQ 59–71; chapter 3's CQ set is five items on pp. 52–54 | board attribution withdrawn, kept as model questions (answers re-checked: −20 and ±58√2) |
| `CH07-Q0009` | three boards, year 2025 | p. 83, MCQ 02 prints nine board-year entries | full list recorded in `source.board`, `year` set to null |
| `CH07-Q0010`, `CH07-Q0011` | Cumilla 2025 | p. 83, MCQ 04/05: `[সি.বো. '২৪]` | → Sylhet Board 2024 |
| `CH08-Q0010` | Dhaka + Cumilla 2025 | p. 111, MCQ 02: `[ঢা.বো., সি.বো. '২৫]` | → Dhaka + Sylhet 2025 |
| `CH17-Q0010` … `CH17-Q0012` | `[সকল বোর্ড]` | p. 266, MCQ 75/77/78: `[সম্ভাব্য প্রশ্ন]` | reclassified as model questions, tag quoted |

### Items rejected after reading them

| Where | Why |
|---|---|
| Udvash p. 67, MCQ 135 | Read at 400 dpi the denominator is x⁴ + x² + 1, which gives 1/(24x), not a constant; the printed solution silently divides by x² + x + 1 (= 6x) to reach 1/6. The item and its key disagree, so it was not used |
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
4. `[সম্ভাব্য প্রশ্ন]` and `[মূল বইয়ের প্রশ্ন]` are **not** board attributions; such
   items are stored as `model_question` with the tag quoted in `source.ref`.
5. `সি.বো.` means Sylhet Education Board, `কু.বো.` means Cumilla — read the tag at
   250 dpi or higher, because at lower resolutions the two look alike.
6. No question is copied from a source that was not opened.
