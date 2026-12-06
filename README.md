# JEE Main previous-year papers

Question papers with worked solutions, arranged **year -> subject**, each
subject holding every shift of every session for that year.

```
<year>/Physics/       <YYYY-MM-DD>-Shift-<n>-Physics.pdf
<year>/Chemistry/     <YYYY-MM-DD>-Shift-<n>-Chemistry.pdf
<year>/Mathematics/   <YYYY-MM-DD>-Shift-<n>-Mathematics.pdf
<year>/Full-Paper-All-Subjects/  the undivided paper, where the source
                                published one file per shift
```

The date is the exam date and the shift is NTA's: Shift 1 is the 9 am
paper, Shift 2 the 3 pm one.

## What is here

| Year | Shifts | Shifts per session | Files |
|---|---|---|---|
| 2019 | 16 | S1&nbsp;8 &middot; S2&nbsp;8 | 48 |
| 2020 | 16 | S1&nbsp;6 &middot; S2&nbsp;10 | 48 |
| 2021 | 26 | S1&nbsp;6 &middot; S2&nbsp;6 &middot; S3&nbsp;7 &middot; S4&nbsp;7 | 78 |
| 2022 | 22 | S1&nbsp;12 &middot; S2&nbsp;10 | 66 |
| 2023 | 24 | S1&nbsp;10 &middot; S2&nbsp;12 | 72 |
| 2024 | 20 | S1&nbsp;8 &middot; S2&nbsp;10 | 70 |
| 2025 | 19 | S1&nbsp;10 &middot; S2&nbsp;9 | 66 |
| 2026 | 19 | S1&nbsp;10 &middot; S2&nbsp;9 | 76 |

**162 shifts, 524 PDFs.**

**Every paper here prints the worked solution after each question.**

## Revision documents

Three chapter-wise formula and concept references, built from this corpus by `src/build_revision.py`:

**Formula references** &#8212; what to memorise:

| Document | Chapters | Formulae | Weightage measured from |
|---|---|---|---|
| `JEE-Main-Physics-PYQ-Revision.pdf` | 29 | 334 | 1765 of 2427 questions |
| `JEE-Main-Chemistry-PYQ-Revision.pdf` | 25 | 181 | 1929 of 2421 questions |
| `JEE-Main-Mathematics-PYQ-Revision.pdf` | 20 | 200 | 1926 of 2499 questions |

**Concept booklets** &#8212; what to understand, built by `src/build_booklet.py`:

| Document | Chapters | Concepts | Diagrams | Examples |
|---|---|---|---|---|
| `JEE-Main-Physics-Concept-Booklet.pdf` | 29 | 88 | 19 | 88 |
| `JEE-Main-Chemistry-Concept-Booklet.pdf` | 25 | 92 | 10 | 92 |
| `JEE-Main-Mathematics-Concept-Booklet.pdf` | 20 | 71 | 10 | 71 |

Each chapter is marked **HIGH / MEDIUM / LOW** with its measured share of the paper, and chapters are printed in that order. How the weightage was measured, and what it is worth, is set out on the second page of each document.

## The website

`site/` is a self-contained revision site &#8212; open `site/index.html`. Nothing loads from the network.

| Page | What it is |
|---|---|
| `site/index.html` | landing page; links the three decks and carries the panel for mock tests |
| `site/physics.html` | Physics revision deck &#8212; concept slides, then every formula of the chapter explained on its own slide with a diagram where one helps, a worked example and, where one could be traced, a question from the papers |
| `site/chemistry.html` | Chemistry revision deck &#8212; concept slides, then every formula of the chapter explained on its own slide with a diagram where one helps, a worked example and, where one could be traced, a question from the papers |
| `site/maths.html` | Mathematics revision deck &#8212; concept slides, then every formula of the chapter explained on its own slide with a diagram where one helps, a worked example and, where one could be traced, a question from the papers |

Built by `src/build_site.py`, checked by `src/verify_site.py --ui`. Chapters run heaviest first, the same order as the PDFs and from the same measurement, and the chapter menu in the bar carries each chapter's share and band so the heavy ones are pickable without leaving the slide you are on.

### Every past question, with its solution

| Page | What it is |
|---|---|
| `site/pyq-physics.html` | PYQ Physics — **1313** questions over 30 chapters, in NCERT order |
| `site/pyq-chemistry.html` | PYQ Chemistry — **1396** questions over 26 chapters, in NCERT order |
| `site/pyq-maths.html` | PYQ Mathematics — **899** questions over 21 chapters, in NCERT order |

Every question the collection holds, grouped by chapter in **NCERT order**, each with the paper, shift and question number it came from and **that paper's own worked solution** — these files are "TEST PAPER WITH SOLUTION" documents, so the solutions are extracted, not written. A question too damaged by the extraction to read is left out and counted rather than shown half-eaten; the pages say how many. Build with `python3 src/build_pyq_pages.py`, check with `python3 src/verify_pyq_pages.py --ui`.

### Mock tests

Three full-length papers on the JEE Main pattern in force since the 2025 session — **75 questions, 300 marks, 180 minutes**, with 20 multiple-choice and 5 numerical questions a subject and **+4 / &minus;1 in both sections**. Each is timed, locks once started, marks itself, estimates a percentile from the published 2025 tables and then works every question through.

| Page | What it is |
|---|---|
| `site/test-1.html` | Mock Test 1 — A straight-down-the-middle paper on the measured weightage: nothing exotic, every chapter in proportion. Sit this one first. |
| `site/test-2.html` | Mock Test 2 — Harder on the calculation. More multi-step numericals and more questions whose data has to be converted before it can be used. |
| `site/test-3.html` | Mock Test 3 — The widest spread of chapters, and the most "which statement is correct" questions &mdash; the kind that cannot be brute-forced. |
| `site/test-4.html` | PYQ Paper 1 — Every question here was actually set in a JEE Main paper between 2022 and 2026, reproduced as that paper set it. This is the real standard, not an imitation of it. |
| `site/test-5.html` | PYQ Paper 2 — A second full paper of real past questions, with no question shared with any other paper here. |
| `site/test-6.html` | PYQ Paper 3 — The third and last full paper the collection can supply: Mathematics runs out at exactly 75 quotable questions across the three. |


The first three are **written** to the measured chapter weightage; the three **PYQ papers** are assembled from questions actually set between 2022 and 2026, each carrying the paper, shift and question number it came from (216 of the 225; the 9 slots the past papers could not fill are taken from the NCERT Exemplar and say so). Measured over all 225 questions of each set, a written stem runs 85 characters at the median against 152 for a real one, so **papers 1-3 are easier than the real thing** — sit them for pacing and coverage, and the PYQ papers for the real standard.

**Solution PDFs** for all six are in `site/solutions/`, each question in full with its answer, working and citation. They are deliberately **not linked from the site** — they are the answer key.

The chapter mix is **measured, not guessed**: it follows each chapter's share of the 2025 and 2026 papers, which is the syllabus as NTA has examined it since the 2024 reduction. Every answer is recomputed from the question's own data by `verify_tests.py`, which found six wrong keys while the papers were being written. Build with `python3 src/build_tests.py`, check with `python3 src/verify_tests.py --ui`.

**Nothing is hidden behind a control.** A past-paper question is shown as the paper set it — the full stem, then its four options with the one the paper marked correct ticked, then the answer, the working and the note. A numerical-value question has no options and says so by having none. `verify_site.py` checks every option against that question's own text in `corpus/classified.json`, so a paraphrased or invented option fails the build.

## Shift by shift

### 2019

- 2019-01-09 Shift 1
- 2019-01-09 Shift 2
- 2019-01-10 Shift 1
- 2019-01-10 Shift 2
- 2019-01-11 Shift 1
- 2019-01-11 Shift 2
- 2019-01-12 Shift 1
- 2019-01-12 Shift 2
- 2019-04-08 Shift 1
- 2019-04-08 Shift 2
- 2019-04-09 Shift 1
- 2019-04-09 Shift 2
- 2019-04-10 Shift 1
- 2019-04-10 Shift 2
- 2019-04-12 Shift 1
- 2019-04-12 Shift 2

Complete: every Paper-1 shift NTA held that year.

### 2020

- 2020-01-07 Shift 1
- 2020-01-07 Shift 2
- 2020-01-08 Shift 1
- 2020-01-08 Shift 2
- 2020-01-09 Shift 1
- 2020-01-09 Shift 2
- 2020-09-02 Shift 1
- 2020-09-02 Shift 2
- 2020-09-03 Shift 1
- 2020-09-03 Shift 2
- 2020-09-04 Shift 1
- 2020-09-04 Shift 2
- 2020-09-05 Shift 1
- 2020-09-05 Shift 2
- 2020-09-06 Shift 1
- 2020-09-06 Shift 2

Complete: every Paper-1 shift NTA held that year.

### 2021

- 2021-02-24 Shift 1
- 2021-02-24 Shift 2
- 2021-02-25 Shift 1
- 2021-02-25 Shift 2
- 2021-02-26 Shift 1
- 2021-02-26 Shift 2
- 2021-03-16 Shift 1
- 2021-03-16 Shift 2
- 2021-03-17 Shift 1
- 2021-03-17 Shift 2
- 2021-03-18 Shift 1
- 2021-03-18 Shift 2
- 2021-07-20 Shift 1
- 2021-07-20 Shift 2
- 2021-07-22 Shift 2
- 2021-07-25 Shift 1
- 2021-07-25 Shift 2
- 2021-07-27 Shift 1
- 2021-07-27 Shift 2
- 2021-08-26 Shift 1
- 2021-08-26 Shift 2
- 2021-08-27 Shift 1
- 2021-08-27 Shift 2
- 2021-08-31 Shift 1
- 2021-08-31 Shift 2
- 2021-09-01 Shift 1

Missing: 2021-07-22 Shift 1.

### 2022

- 2022-06-24 Shift 1
- 2022-06-24 Shift 2
- 2022-06-25 Shift 1
- 2022-06-25 Shift 2
- 2022-06-26 Shift 1
- 2022-06-26 Shift 2
- 2022-06-27 Shift 1
- 2022-06-27 Shift 2
- 2022-06-28 Shift 1
- 2022-06-28 Shift 2
- 2022-06-29 Shift 1
- 2022-06-29 Shift 2
- 2022-07-25 Shift 1
- 2022-07-25 Shift 2
- 2022-07-26 Shift 1
- 2022-07-26 Shift 2
- 2022-07-27 Shift 1
- 2022-07-27 Shift 2
- 2022-07-28 Shift 1
- 2022-07-28 Shift 2
- 2022-07-29 Shift 1
- 2022-07-29 Shift 2

Complete: every Paper-1 shift NTA held that year.

### 2023

- 2023-01-24 Shift 1
- 2023-01-24 Shift 2
- 2023-01-25 Shift 1
- 2023-01-25 Shift 2
- 2023-01-29 Shift 1
- 2023-01-29 Shift 2
- 2023-01-30 Shift 1
- 2023-01-30 Shift 2
- 2023-01-31 Shift 1
- 2023-01-31 Shift 2
- 2023-02-01 Shift 1
- 2023-02-01 Shift 2
- 2023-04-06 Shift 1
- 2023-04-06 Shift 2
- 2023-04-08 Shift 1
- 2023-04-08 Shift 2
- 2023-04-10 Shift 1
- 2023-04-10 Shift 2
- 2023-04-11 Shift 1
- 2023-04-11 Shift 2
- 2023-04-12 Shift 1
- 2023-04-13 Shift 1
- 2023-04-13 Shift 2
- 2023-04-15 Shift 1

Complete: every Paper-1 shift NTA held that year.

### 2024

- 2024-01-27 Shift 1
- 2024-01-27 Shift 2
- 2024-01-29 Shift 1
- 2024-01-29 Shift 2
- 2024-01-30 Shift 1
- 2024-01-30 Shift 2
- 2024-01-31 Shift 1
- 2024-01-31 Shift 2
- 2024-02-01 Shift 1
- 2024-02-01 Shift 2
- 2024-04-04 Shift 1
- 2024-04-04 Shift 2
- 2024-04-05 Shift 1
- 2024-04-05 Shift 2
- 2024-04-06 Shift 1
- 2024-04-06 Shift 2
- 2024-04-08 Shift 1
- 2024-04-08 Shift 2
- 2024-04-09 Shift 1
- 2024-04-09 Shift 2

Complete: every Paper-1 shift NTA held that year.

### 2025

- 2025-01-22 Shift 1
- 2025-01-22 Shift 2
- 2025-01-23 Shift 1
- 2025-01-23 Shift 2
- 2025-01-24 Shift 1
- 2025-01-24 Shift 2
- 2025-01-28 Shift 1
- 2025-01-28 Shift 2
- 2025-01-29 Shift 1
- 2025-01-29 Shift 2
- 2025-04-02 Shift 1
- 2025-04-02 Shift 2
- 2025-04-03 Shift 1
- 2025-04-03 Shift 2
- 2025-04-04 Shift 1
- 2025-04-04 Shift 2
- 2025-04-07 Shift 1
- 2025-04-07 Shift 2
- 2025-04-08 Shift 2

Complete: every Paper-1 shift NTA held that year.

### 2026

- 2026-01-21 Shift 1
- 2026-01-21 Shift 2
- 2026-01-22 Shift 1
- 2026-01-22 Shift 2
- 2026-01-23 Shift 1
- 2026-01-23 Shift 2
- 2026-01-24 Shift 1
- 2026-01-24 Shift 2
- 2026-01-28 Shift 1
- 2026-01-28 Shift 2
- 2026-04-02 Shift 1
- 2026-04-02 Shift 2
- 2026-04-04 Shift 1
- 2026-04-04 Shift 2
- 2026-04-05 Shift 1
- 2026-04-05 Shift 2
- 2026-04-06 Shift 1
- 2026-04-06 Shift 2
- 2026-04-08 Shift 2

Complete: every Paper-1 shift NTA held that year.

