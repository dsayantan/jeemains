I need to download the JEE Main papers for the last 5 years along with their solutions, Please find a good archive. I found one and you may use it.

https://www.esaral.com/jee/jee-main-question-paper/?utm_source=chatgpt.com#jee-main-previous-year-question-paper-2026-2019 seems an archive of JEE main paper for last 7 years. I want to download papers of JEE main and solutions and arrange them yearwise and inside yearwise directory I want to arrange them Subjectwise. Wach subject should contain all the papers for different sessions.

---

## What is here (done 2026-09-14)

**2022-2026, every Paper-1 shift NTA held: 104 shifts, 350 PDFs, 1.6 GB.**
Every subject PDF carries the worked solution after each question.

```
<year>/Physics/       <YYYY-MM-DD>-Shift-<n>-Physics.pdf
<year>/Chemistry/     …-Chemistry.pdf
<year>/Mathematics/   …-Mathematics.pdf
<year>/Full-Paper-All-Subjects/   <YYYY-MM-DD>-Shift-<n>.pdf
src/build_readme.py   regenerates README.md from what is on disk
src/verify_papers.py  checks every file (see below)
src/split.py, dosplit.py, ocrscan.py
                      how the 38 combined PDFs were cut into subjects
```

`README.md` is **generated** — edit `src/build_readme.py`, not the markdown.
Re-run it after adding or removing any paper.

`Full-Paper-All-Subjects/` holds the undivided file for the 38 shifts whose
source published one PDF per shift rather than three. It exists so the split can
be audited; the subject folders are what you actually work from.

## Two sources, and which to prefer

- **eSaral** (`esaral.com/jee/jee-main-<year>-question-papers/`) — the archive
  named above. Plain `<a href="…pdf">` links, `curl` with a browser UA works.
  Supplied 2022 and 2023 complete, 2024 January, and the 2026 question-only set.
- **Allen** (`allen.in/jee-main/previous-year-papers`) — **the better source, and
  one step upstream: eSaral rehosts Allen's files.** Subject-wise, text-based,
  "TEST PAPER WITH SOLUTION". Supplied all of 2025, all of 2026, April 2024 and
  1 Feb 2024 Shift 2.

**Allen's links are not in the HTML as `.pdf` hrefs.** The pages are Next.js and
each download is a `<button data-action="<base64>">` whose decoded JSON is
`{"data":{"filename":…,"uri":"https://asset.allen.in/<uuid>/original.pdf"},…}`.
The `isAuthRequired: true` flag in that JSON is a lie — every URL downloads
anonymously. Guessing URL patterns does not work; 2025/2026 files are UUID-named.
`allen.in/jee-main/previous-year-papers` is a **superset** of the per-session
pages and carried one 2025 file the April page lacked — read it first.

**Allen publishes two tiers per shift and they are easy to confuse.** Take the
one whose filename starts `DDMM-` (`2901-…`, 9-13 pp, the real paper). The ones
named `02+April+2025+Evening+Session Chemistry.pdf` are 5-7 pp **memory-based**
reconstructions. Vedantu's equivalents are memory-based too.

**Dead hosts.** `adpl-free-resources.allendigital.in` (June 2022) no longer
resolves in DNS, and the whole `cdn.digital.allen.ac.in/…JEE_Main_APRIL_2023…`
tree 503s, while both are still linked from Allen's live page. 24 June 2022 came
from **BYJU'S** instead (`cdn1.byjus.com/wp-content/uploads/2022/07/ans-and-sol-jee-main-2022-phase-1-24-06-2022-<m|e>-<physics|chemistry|math>[-final|-revised].pdf`,
Aakash-produced, with solutions) — `m-` is Shift 1, `e-` is Shift 2, and the
suffix varies per file, so try all three.

## The exam calendar, which is not uniform

Pinned in `CALENDAR` in `src/build_readme.py` so a missing file shows as a gap.
**Five days ran a single shift** and are not gaps: 12 and 15 April 2023 (morning
only), 8 April 2025 and 8 April 2026 (afternoon only). In 2022 the first day of
each session was Paper 2, so **Paper 1 ran 24-29 June and 25-29 July** — 23 June
and 30 July have no Paper 1 to download.

## Splitting the combined papers

38 shifts were published as one PDF for all three subjects and were cut up by
`src/split.py` (boundary finder) driven by `src/dosplit.py`, with
`src/ocrscan.py` for the files whose headings are images.  They read from a
`_staging/<year>/` directory of downloaded combined PDFs, which no longer exists
— they are kept as the recipe, not as a runnable step:

- **Boundaries come from the subject headings in the text**, first occurrence of
  each. 2025 (Aakash) puts them at the top of a page, so page 1 is the
  instructions cover and is copied into all three parts. 2026 puts them **partway
  down** a page, so the boundary page goes into **both** parts rather than being
  cut in half.
- **April 2024 headings are images**, so `pdftotext` finds only "PHYSICS" and the
  vocabulary heuristics fail on the image-only solution pages. `pdftoppm -r 120
  -gray` piped to `tesseract … tsv` found all 30 headings, all at the top of a
  page (y ≈ 114-168 px of 1403). Those splits were later **replaced** by Allen's
  proper subject-wise files, but the technique is the one to reuse.
- **`pdftoppm -f 1 -l 1 out` writes `out-1.png` for a short file and `out-01.png`
  once the document has ten or more pages.** Globbing `out-1.png` silently finds
  nothing on the long ones — which looks exactly like a failed OCR. It produced
  three phantom "mismatches" here. Glob `out*.png`.

## Checking

```
python3 src/verify_papers.py          # 312 subject PDFs, text checks
python3 src/verify_papers.py --ocr    # also OCRs the 62 image-only scans
```
Both pass with 0 problems. It checks each file is readable, has at least three
pages, carries its solutions, and is about the subject whose folder it sits in.

Three things that make that verifier work, all learned by it failing first:

- **Most of these papers never print their own subject.** An Allen single-subject
  file opens `FINAL JEE–MAIN EXAMINATION – JANUARY, 2023 / Held On … / SECTION-A`
  and goes straight into the questions. Checking page 1 for the word "Physics"
  failed 68 correct files. Classify by **what the paper is about** instead.
- **Maths vocabulary must exclude what physics also uses.** sin, cos, log, vector,
  derivative and integral are as common in a physics paper as a maths one; scoring
  on them put five physics papers in Mathematics. Only matrices, determinants,
  conics, binomial, probability, complex numbers and the like discriminate.
- **A garbled scan can extract thousands of characters and match no term at all.**
  That is unreadable, not misfiled — treat an all-zero score as a scan rather than
  a mismatch, or two correct 2022 maths papers fail.

**Roughly a fifth of the collection is image-only** (most of 2022, some of 2023).
`pdftotext` returns a few hundred characters of noise for those, so **any grep of
this corpus silently misses them** — the same trap as `Chemistry/OCR/` and
`Maths/OCR/` upstream. OCR at 300 dpi if you need to search them.

---

## Revision documents (added 2026-09-14)

Three chapter-wise references built **from** this corpus, not from a textbook:

```
JEE-Main-Physics-PYQ-Revision.pdf        29 chapters, 334 formulae, 23 pp
JEE-Main-Chemistry-PYQ-Revision.pdf      25 chapters, 181 formulae, 18 pp
JEE-Main-Mathematics-PYQ-Revision.pdf    20 chapters, 200 formulae, 15 pp
```

Each chapter carries **HIGH / MEDIUM / LOW** with its measured share of the paper
and the number of questions seen, and chapters print in descending weightage, so
the front of each book is where the marks are. Sections per chapter: *Formulae to
have by heart*, *Must know*, *Traps these papers set*.

```
python3 src/build_corpus.py        # 7,347 questions out of all 312 papers
python3 src/classify.py --eval     # chapter labels + the accuracy report
python3 src/weightage.py --json    # corpus/weightage.json
python3 src/build_revision.py      # the three PDFs
python3 src/verify_revision.py     # 2090 checks, all passing
```

`corpus/` is generated and can be rebuilt from the PDFs; `src/ocr_corpus.sh`
refreshes the OCR for the 77 image-only papers and skips what is already done.
**Content lives in `src/content_{physics,chemistry,maths}.py`** — edit those, not
the PDFs. The weightage is read from `corpus/weightage.json` at build time and is
never typed into the content, so a document cannot drift from its measurement.

### How the weightage is measured, and how far to trust it

Every question is extracted, placed in a chapter by keyword signatures, and the
ties broken by a naive Bayes model trained on what the signatures placed.
Coverage 73&#8211;80%; the bands are reliable, the individual percentages good to
a point or two. **Do not quote these to a decimal place.** The second page of each
document states the same caveats to the reader.

Four things that had to be got right, each of which silently destroyed the
measurement first:

- **The papers are two-column and `pdftotext` interleaves them.** Question numbers
  come out 31, 32, 34, 33, 35 … and, worse, each question's *body* is scattered:
  the median "question" recovered by cutting between markers was 208 characters,
  many just the marker. `src/extract.py` extracts three ways — column crops, a
  `-bbox` reading-order reconstruction, and plain — and keeps whichever gives a
  question count closest to the paper's real length (30 for 2022&#8211;23, 25
  after). **Ranking the three on body length instead rewards exactly the wrong
  thing**, because the crop overlaps the columns by a few points and so bleeds the
  neighbour's text into every body.
- **Numbering is not monotonic, consecutive, or consistent.** 1-30, 31-60, 61-90,
  1-25, 26-50, 51-75, and Section B restarting at 1. A longest-increasing-
  subsequence and a consecutive-run walk each threw away a third to two-thirds of
  a real paper. `src/qsplit.py` keys identity on the *value* (the dense band of
  numbers) and boundaries on the *position*, and pushes each new section up by
  1000 so Section B cannot collide with Section A.
- **Line breaks fall inside phrases.** A paper reading `Moment of\ninertia` does
  not match `moment of inertia`. Normalising whitespace before any keyword match
  is not optional — skipping it left about a third of the corpus unplaced.
- **Patterns written with `repr()` *and* an `r` prefix are double-escaped.**
  `r'\\bfoo\\b'` asks for a literal backslash and matches nothing, silently. 96 of
  the signatures were dead this way before it was noticed.

### Two measurement judgements worth keeping

- **A 20-way classifier is not good enough; a 2-way one is.** Asked to pick one
  chapter out of twenty the naive Bayes model scores 52&#8211;72% on held-out
  data — too low to publish a weightage from. Asked only to break a tie between
  the two chapters the signatures scored equally, it scores **91&#8211;95%**. So
  the wide pass is not used and the tie-break is, which lifts coverage from ~60%
  to 73&#8211;80% without inventing numbers.
- **The unplaced 20&#8211;27% are not spread evenly.** A question whose stem is a
  diagram or is almost all symbols carries few words to match on, so chapters made
  of such questions are undercounted. The clearest casualty is the Vector Algebra
  / 3-D Geometry boundary: together they measure about right, but the split
  between them is the least reliable number in the set.

### Signature-writing rules that earned their place

- **A term shared between chapters may never be weight 3.** "frequency" belongs to
  Oscillations, Waves, AC, EM Waves and Modern Physics alike.
- **Check a pattern against the whole word.** `\bcapacit` matches *heat capacity*
  and inflated Capacitance to 8.8% of the Physics paper before it was caught.
- **Maths vocabulary must exclude what physics also uses.** sin, cos, log, vector,
  derivative and integral discriminate nothing; matrices, determinants, conics,
  binomial and complex numbers do.
- **A tie is left unclassified, never broken by dictionary order.** Doing the
  latter put statistics questions in Vector Algebra.
- **A garbled scan can extract thousands of characters and match no term at all.**
  That is unreadable, not misfiled — count it as a scan or two correct 2022 maths
  papers fail the check.

### Typesetting

`src/rev_lib.py` follows the house style of `../Maths/src/paper_lib.py`.
**DejaVu Sans Mono is missing eight of the mathematical signs these formulae need**
(∥ ∮ ≪ ≫ ⟹ ⟺ and two combining marks) and a missing glyph renders as a hollow box
with no error anywhere, so a formula containing one is set in the proportional
face instead. `MONO_GAPS` records them and `verify_revision.py` re-derives the set
from the font files so it cannot go stale. Note also that **every font used inside
a Paragraph needs `registerFontFamily`**, or reportlab raises "Can't map determine
family/bold/italic".

## Concept booklets (added 2026-09-15)

A second trio, explaining the ideas rather than listing the formulae:

```
JEE-Main-Physics-Concept-Booklet.pdf       29 chapters,  88 concepts, 19 diagrams, 25 pp
JEE-Main-Chemistry-Concept-Booklet.pdf     25 chapters,  92 concepts, 10 diagrams, 23 pp
JEE-Main-Mathematics-Concept-Booklet.pdf   20 chapters,  71 concepts, 10 diagrams, 19 pp
```

Each concept is a heading, a short explanation with **no derivation**, a diagram
where the picture carries the idea, and **one worked example**. Chapters run in
the same measured weightage order as the formula references and read the same
`corpus/weightage.json`, so the two sets cannot disagree.

```
python3 src/build_booklet.py       # the three PDFs
python3 src/verify_booklet.py      # 3758 checks, all passing
python3 src/preview_figs.py [sub]  # every figure on one page -> /var/tmp/figpreview.pdf
```

Content in `src/explain_{physics,chemistry,maths}.py`, figures in
`src/figs_{physics,chemistry,maths}.py`, drawing toolkit in `src/fig_lib.py`,
page furniture in `src/booklet_lib.py` (which reuses `rev_lib`'s fonts and palette).

### Drawing the figures

reportlab cannot place SVG, so the 39 diagrams are built from its own graphics
primitives through `Fig` in `src/fig_lib.py` -- arrows, dimension lines, arcs,
dashed construction lines, axes, hatching, and labels.

**Render every figure and look at it.** `preview_figs.py` exists for this and it
earned its place immediately: of the first 19 Physics figures, **ten were wrong in
ways no check would catch** -- a ray construction that put the image on the wrong
side, a Carnot cycle whose corners fell off the axes, a prism whose refracted ray
left through the face it came in by, a disc floating above its incline, an
acceleration arrow pointing up the slope instead of down, benzene's ortho and para
positions marked on the meta carbons, and four sets of labels sitting on top of
each other. All of them looked fine in the source.

Three specific traps, each of which cost a figure:

- **`Fig.fn` plots (x, f(x)).** A sideways parabola and the branches of a
  hyperbola are not functions of x, so passing them to `fn` drew a wavy line and
  a bare pair of asymptotes. Build those from explicit point lists.
- **The tangent half-angle from an external point is asin(r/d), not acos.** With
  acos the tangent lines miss the circle altogether.
- **`arc` must normalise its sweep.** Two `atan2` results on different branches
  make a naive arc draw the reflex angle -- a near-full circle through the middle
  of the figure. `Fig.arc` folds the difference into (-180, 180].

Geometry that can be computed should be: the prism figure works in global bearings
from Snell's law and prints the real angles in its caption, the mirror figure gets
its image position from the mirror formula, and the Carnot figure derives the cold
isotherm from the four chosen volumes so the loop is always a visible quadrilateral.

### One markup trap

**Markdown emphasis is not markup here.** `*position*` prints as literal asterisks
on the page -- 29 of them shipped into the first build before it was noticed in a
rendered page. `verify_booklet.py` now fails on any matched `*...*` pair, while
still allowing the lone star of antibonding notation (pi*).

#NEWTASK
I need 3 revision htmls for Physics Chemistry and Maths. Each will have a slide for the concepts their explanation with figures as in the Concept-Booklets additionally it should show other formulas in the same area which we need to learn. And 1 or 2 example from the PYQ with solution with explanation. Once these revision htmls are created a separate index.html needs to be created having links of these. Later I will add links to Mock tests to this index.html. So build it as a website in a separate directory here. Later I will ask you to make mock tests based on JEE pattern.

## The revision website (added 2026-09-22)

`site/` is a self-contained site: a landing page and three slide decks. Open
`site/index.html`. There is no CDN, no maths library and no web font, so it works
offline and under a strict content policy.

```
site/index.html      links the three decks; the panel with id="mocks" is where
                     the mock tests will go
site/physics.html     88 slides
site/chemistry.html   92 slides
site/maths.html       71 slides
```

One slide per concept, carrying the explanation and figure from the concept
booklet, **the whole chapter's formula table** with the rows this concept is
about marked, the booklet's worked example, and &mdash; where one could be traced
&mdash; a question from the papers with its solution. Keyboard
<kbd>&larr;</kbd>/<kbd>&rarr;</kbd>/<kbd>space</kbd>, <kbd>S</kbd> to open the
boxes, <kbd>D</kbd> to mark done, <kbd>Home</kbd>/<kbd>End</kbd>; swipe on a
phone; `#p57` deep-links and editing the hash moves the deck; the place and the
ticks persist per deck in localStorage.

```
python3 src/build_site.py          # the four pages
python3 src/verify_site.py --ui    # 641 checks, all passing
```

**Everything comes from the sources the PDFs use** &mdash; `explain_*.py`,
`figs_*.py`, `content_*.py`, `corpus/weightage.json` &mdash; so the site and the
books cannot disagree. `src/svg_figs.py` exports the same reportlab drawings
through `renderSVG`, which is why one set of figures serves both.

### Quoting the papers: the rule that makes it honest

**The corpus is not quotable as it stands.** Even the cleanest extractions mix
two questions together, and the chapter labels are only about 87% precise; of the
first batch of candidates, several were filed under the wrong chapter and one
was a different subject's question entirely. So `src/pyq_pick.py` only *ranks*
candidates &mdash; nothing reaches a slide unread.

Each quoted question is then pinned: `src/pyq_*.py` records the paper, shift and
question number, a few distinctive `cite` phrases, and `off`, the answer that
paper printed. `verify_site.py` looks the question up in the corpus and requires
both the phrases and the official answer to be present. A misattributed or
invented question fails the build.

Two things that rule caught:

- **The lookup key must include the subject.** The same date, shift and question
  number exist in all three subjects, so keying on (date, shift, qno) silently
  resolves to another subject's question and the check is worthless.
- **A question whose printed answer cannot be reconciled is dropped.** A 2025
  parabola question and a hyperbola latus-rectum question were both discarded
  because the extraction had lost a term and the option list no longer matched
  the geometry. Better a thinner set than a wrong one.

Coverage is deliberately uneven: 23 Physics, 17 Chemistry, 13 Maths. Maths is
thinnest because a maths question is mostly symbols and symbols are what the
extraction handles worst &mdash; the same bias already recorded for the
weightage. Every slide still carries its own worked example.

### Three web traps worth keeping

- **renderSVG writes the reportlab font name into the SVG** &mdash;
  `font-family: DJS` &mdash; which no browser has, so every label silently falls
  back to the default serif. `svg_figs.py` maps the registered names onto real
  CSS stacks, longest first so `DJS-B` is not eaten by `DJS`.
- **The browser scrolls to the `#hash` after the script runs**, so the sticky bar
  ended up covering each slide's own heading. Scroll on the next animation frame,
  not immediately.
- **A long monospace formula cannot break**, so the formula table forced the whole
  page wider than a phone screen. Each table now has its own `overflow-x` scroller.
  Note that `--window-size` in headless Chrome *crops* rather than reflows, so it
  is no test of this &mdash; `verify_site.py --ui` measures `scrollWidth` against
  `innerWidth` under `Emulation.setDeviceMetricsOverride` at 390px instead.

### Reshaped 2026-09-22: the formula card

The decks no longer repeat the whole chapter's formula table on every slide.
**Each formula now gets its own slide** &mdash; the formula set large, what it
says and when it applies, a diagram where one helps, and an example. So a deck
runs: the chapter's concept slides, then its formulae one at a time.

```
                concepts   formula cards   slides   PYQ uses
Physics            88          189           277       54
Chemistry          92          149           241       37
Mathematics        71          120           191       38
```

Content in `src/formula_{physics,chemistry,maths}.py`, one `F(...)` per card:
name, formula, explanation, optional `fig`, optional `pyq` ids, and an `ex`
worked example. `src/card_lib.py` defines the card and indexes the question bank.

**A past-paper question may be referenced by more than one card**, which is the
point: a real question usually needs several formulae, and the same question
earns its place on each of them. `verify_site.py` does not treat reuse as an
error &mdash; but it does check that every id a card names exists in the bank.

That check immediately caught three cards referencing questions that were never
added, including one I had **deliberately discarded** because its printed answer
could not be reconciled with the geometry. Without the check it would have
silently rendered nothing.

The question banks in `pyq_*.py` now expose a flat `ALL` list with an `id` of
`date/shift/qno` alongside the by-chapter `PYQ` grouping, so a card and a concept
slide can point at the same verified question.

**Where a card has no past-paper question it carries a worked example of its
own**, clearly labelled as such rather than implied to be from a paper. 52 of the
458 cards cite a real question; the rest do not pretend to. (It was 55 before
the full-question work: two Ray Optics cards lost their citation when
2022-06-27 S2 Q16 was dropped. The 19 questions mined afterwards for the heavy
chapters went onto **concept** slides, through the bank's `after` index, rather
than onto cards, so they do not raise this number.)

## Questions are shown in full, options included

The decks used to put each worked example and each past-paper question inside a
collapsed `<details>` and hide the working behind a *Show the solution* summary.
They no longer hide anything: `example_box()` in `src/build_site.py` emits a
plain `<div class="box">` and the slide carries the stem, the options, the
answer, the working and the note all laid out. The <kbd>S</kbd> key, which used
to open and close those disclosures, now scrolls to the question on the current
slide; `deck_kit.js` no longer has a `beforeprint` handler, because there is
nothing left to open before printing.

**A past-paper question is quoted as the paper set it**, not paraphrased. `Q()`
in `src/pyq_physics.py` (imported by the other two banks) now takes an `opts`
list between the stem and the working:

```python
Q(chapter, after, date, shift, qno, stem, opts, work, ans, off, cite, why=None)
```

`opts` is the paper's four options in the paper's own order and wording, or `[]`
for a numerical-value question &mdash; the ones whose answer is a blank to fill.
The option the paper marked correct is worked out from `off` by
`right_option()` and rendered bold with a tick, so the answer is visible without
counting down the list.

```
                questions   with options   numerical-value
Physics             31           26               5
Chemistry           20           17               3
Mathematics         23           22               1
```

**Every option is checked against the paper.** `verify_site.py` looks the
question up in `corpus/classified.json` by `(subject, date, shift, qno)` and
requires each quoted option to appear in that question's own text. It cannot be
a plain substring test, and the reason is the two-column extraction: it drops a
stray character into the middle of an option &mdash; *"voltage regulator in
reverse bias **S** and behaves"*, *"fringes of **g** red and green"*, *"outer
**EN** edges"*, *"individually **n** charged"* &mdash; and it splits a stacked
fraction so that 1/4 arrives as its numerator and denominator several tokens
apart. So `squash()` reduces both sides to letters and digits (NFKD first, which
folds n&#8337; to `ne` and 2&#185;&#8310; to `216`, which is how `pdftotext`
prints them anyway) and `printed_as()` matches the option's characters **in
order** with at most 3 dropped in any one place and 4 over the whole option.
Enough slack for the noise, not enough to match a different option &mdash;
tested by changing one word of one option, which fails the build.

Two consequences worth knowing:

- **The stem alone can be shorter than the old 60-character floor.** *"Which of
  the following is steam volatile"*, *"Lassaigne's test is used for detection
  of:"* are complete questions. The floor is 25 now.
- **Where extraction lost a symbol the stem says so in its `why` line.** Three
  questions need it: the &radic;2 of the 2026-01-22 prism (flattened to a bare
  2), the refractive index of the 2023-01-31 apparent-depth question (gone
  entirely; 5/3 is what the printed answer of 75 cm requires), and the Greek
  letters of the 2024-01-27 differential equation (reconstructed from the
  printed solution). In every one of the three the **options** are still the
  paper's own and are checked as such.

**2022-06-27 Shift 2 Q16 was dropped**, and with it the two Ray Optics cards
that cited it. Its extraction has no option list at all and a stem garbled to
*"rarer dens ensor reported pieces"*. A question that cannot be quoted in full
is not quoted.

## The heavy chapters now carry more than one question each

The first pass left the HIGH-weightage chapters thin &mdash; Capacitance at 8.7%
of the Physics paper had none at all, Vector Algebra at 12.9% of the Mathematics
paper none. 19 more questions were mined and verified, and every HIGH chapter
that had a clean candidate now has at least one:

- Physics &mdash; Ray Optics +3, Capacitance +4, Rotational Motion +2
- Chemistry &mdash; Basic Principles of Organic Chemistry +3
- Mathematics &mdash; Vector Algebra +2, Matrices and Determinants +2,
  Conic Sections +2, Limits/Continuity/Differentiability +2

**Mathematics is still the hardest to mine and always will be**, for the reason
already recorded here: a maths question is mostly symbols and symbols are what
the extraction handles worst. Roughly one candidate in six is quotable. The
filter that found these is worth reusing &mdash; require a *compact* option list
(`\(1\).{1,45}\(2\).{1,45}\(3\).{1,45}\(4\)`), because a wide gap between the
option markers means another column has bled into the middle of them.

**Do not trust the chapter label when picking.** It is about 87% precise, and the
misfires cluster exactly where you are searching: a question labelled
*Capacitance* turned out to be about organ pipes, another about a spherometer,
another about the Bohr model. Read the text and file the question under the
chapter it is actually about.

## The chapter menu carries the weightage

The jump menu in each deck's bar reads `1. Vector Algebra (12.9%, HIGH)` rather
than just the chapter name, so the heavy chapters can be picked out without
leaving the slide you are on. It comes from the same `corpus/weightage.json` row
the slide's own crumb uses, so the two cannot disagree.

## The examples were unreadable, and it was one line of code

**Every HTML entity in an authored example printed literally on the page** --
`&minus;`, `&times;`, `&sup2;`, 579 of them across the three decks. `card_slide`
and the concept-slide branch both passed the example through `esc()`, so
`&minus;` became `&amp;minus;` and the reader saw the entity, not the sign. The
past-paper boxes were fine, because those pass their HTML straight through.

The examples are **authored HTML, exactly like the quoted questions**, so they
must not be escaped. The only thing escaping was buying was five bare `<` used
as *less than* (`X-rays < visible`, `|r| < 1`, `x < 3`), and those are now
written `&lt;` in the source modules where they belong. `verify_site.py` now
fails on `&amp;#?\w{1,8};` anywhere in a built page -- note the pattern, not a
bare `&amp;`, because a literal ampersand (`T &amp; p`) is correct and must
stay -- and separately refuses a bare `&` or a non-inline `<` inside any `ex`
tuple.

**The lesson worth keeping: escape at the boundary you control.** These modules
are written by hand in this repository and are not user input; treating them as
untrusted text corrupted them. The PDFs never showed the bug because reportlab
takes the same markup unescaped.

## A cited card drops its authored example

A formula card that quotes a real question no longer also shows the authored
one. The authored examples are deliberately gentle -- one substitution into the
formula just stated -- and next to a past-paper question they read as padding.
They remain in the source as the fallback for the cards that have no question
yet, and `verify_site.py` still requires every card to have one or the other.

`after=None` in a question bank **changed meaning** at the same time. It used to
put the question on *every* concept slide of the chapter, which is unusable once
a chapter carries a dozen; it now means "a formula card quotes this, not a
concept slide", and the verifier fails if no card names it.

## Harvesting at scale: `src/pyq_harvest.py`

`pyq_pick.py` ranks candidates on how cleanly they read. `pyq_harvest.py` asks
the stricter question: **could this be printed on a slide as the paper set it?**
A stem, four options (or a blank to fill), and the answer the paper gave. It
rejects a loose option list (more than ~45 characters between `(1)` and `(2)`
means another column has bled in), a body carrying two question numbers (the
extraction has merged a neighbour), and anything with no printed answer.

```
python3 src/pyq_harvest.py --counts                    # the pool, chapter by chapter
python3 src/pyq_harvest.py Chemistry "Coordination" --n 14
```

It still only *ranks*. Nothing reaches a slide unread.

**The pool is far larger than the citations.** About 250 Physics, 400 Chemistry
and 60 Mathematics questions clear the filter. Of those, roughly half are
genuinely quotable once read -- the rest have their options scrambled by a
stacked fraction, need a structure or a circuit that is not in the text, or
carry a merged neighbour's answer.

**The chapter label is the least trustworthy field.** Searching *Equilibrium*
returned questions on amphoteric oxides, industrial hydrogen, hypnotic drugs and
white phosphorus; searching *Capacitance* returned organ pipes, a spherometer
and the Bohr model. Read the text and file each question under the chapter it is
actually about, not the one it was labelled with.

**Where the harvester's `ans=` field is wrong.** When two questions are merged it
picks up whichever `Ans.` came first, which may belong to the other one. Always
read the printed solution: the EDTA question shows `ans=1` and is answered (2),
the fuming-sulphuric-acid one shows `ans=2` and is answered (7).

## 194 questions, and what is still missing

```
              questions   chapters   concept slides w/ one   cards w/ one
Physics           69         29               43 of 88          23 of 189
Chemistry         82         24               53 of 92          17 of 149
Mathematics       43         15               23 of 71          12 of 120
```

Every Physics chapter now carries at least one. **Six chapters still carry
none**, and each for a stated reason rather than for want of looking:

- Chemistry *States of Matter* (1.2%, LOW) -- two candidates, both misfiled.
- Mathematics *Trigonometry and Inverse Trigonometry* (6.0%), *Definite
  Integration and Areas* (5.1%), *Three Dimensional Geometry* (3.7%),
  *Mathematical Reasoning* (1.2%), *Indefinite Integration* (0.6%) -- the whole
  quotable pool for these five is a handful of questions, and every one of them
  is a wall of interleaved symbols. This is the bias already recorded twice in
  this file: a maths question is mostly symbols, and symbols are what the
  extraction handles worst. **Roughly one Mathematics candidate in six can be
  quoted; for Physics and Chemistry it is closer to one in two.**

Three questions were dropped during transcription rather than patched, and the
reason is the same each time -- *the options could not be quoted as printed*:
2022-06-27 S2 Q16 (no option list at all), 2025-01-22 S2 Q18 (the dipole
question, whose stacked fractions arrive as `E0 ,0 8` for E&#8320;/8), and a
handful of Maths candidates whose four options had another column's text between
them.

## Figure labels are checked against the canvas now

Looking at a rebuilt slide showed the concave-mirror figure with *image* sitting
on top of *F* and *P* clipped at the right edge. Scanning every figure the same
way found two more, both from `Fig.axes`, which placed its labels just past the
arrow tips: on a 172-unit canvas "mole fraction of B" ran to 226 and "vapour
pressure" to &minus;27. `axes()` now measures the label and pushes it back
inside when it will not fit, which leaves every short-label figure (`x`, `y`,
`t`, `V`, `p`) exactly where it was.

`verify_site.py` carries `overflowing_labels()` and runs it over every figure a
card uses. Two things it has to undo first, both particular to renderSVG:
**the text anchor is resolved into the x coordinate** (there is no `text-anchor`
attribute to read) and **y is flipped by a `translate(0,h) scale(1,-1)`
transform** on each `<text>`. Tested by putting a label at x = 400 on a
190-wide figure, which fails the build.

## Mock test papers (added 2026-10-05)

Three full-length papers on the JEE Main pattern, linked from `site/index.html`:

```
site/test-1.html   Mock Test 1 -- straight down the middle
site/test-2.html   Mock Test 2 -- heavier on the calculation
site/test-3.html   Mock Test 3 -- the widest spread of chapters
```

```
python3 src/build_tests.py [1|2|3]     # no argument: all three
python3 src/verify_tests.py            # 2033 checks
python3 src/verify_tests.py --ui       # 2108, sitting each paper in Chrome
```

### The pattern, and why it is this one

**75 questions, 300 marks, 180 minutes.** Each subject has 20 multiple-choice
questions in Section A and **5 numerical-value questions in Section B, all
compulsory**, with **+4 and &minus;1 in both sections**. This is the pattern in
force since the **2025** session: NTA removed Section B's optional choice (which
used to be "attempt any 5 of 10") and extended the negative marking to it. A
mock built to the older shape teaches the wrong pacing, so `paper_lib.paper()`
refuses to build a paper that is not 20 and 5 in every subject.

### The syllabus question, settled from the corpus rather than from blogs

The user is sitting **JEE 2027**, so the papers have to match the syllabus as it
will then stand. The coaching sites' "deleted syllabus" lists are unreliable --
one of them claims **Capacitance** was removed from Physics and **Alcohols,
Phenols and Ethers** from Chemistry, and the corpus shows both at 7.3% and 4.9%
of the **2026** papers. NTA has published no reduced syllabus for 2026 at all.

So the blueprint is **measured from the 2025 and 2026 papers only**, which is
the post-reduction syllabus as NTA has actually examined it. The 2024 cut shows
up in the corpus as a clean cliff between 2023 and 2024, and that is the
evidence used:

```
                                        2022   2023   2024   2025   2026
Physics / Communication Systems          1.6%   3.0%   0.0%   0.0%   0.0%
Chemistry / Solid State & Surface Chem   4.7%   5.3%   0.7%   0.0%   0.0%
Chemistry / Isolation of Metals & Env    5.6%   3.1%   0.3%   0.0%   0.2%
Chemistry / Hydrogen and s-Block         3.0%   6.6%   0.3%   0.9%   1.0%
Maths / Mathematical Reasoning           1.5%   2.8%   0.3%   0.0%   0.3%
```

Those chapters are absent from the papers. Everything else is present in
proportion to its 2025-26 share.

**One caution on reading that table.** Maths *Three Dimensional Geometry* also
drops (6.5% to about 1%) and is **not** deleted -- the classifier is folding 3-D
questions into Vector Algebra, which is why Vector Algebra reads an implausible
11.8%. This is the weakest number in the whole measurement, already recorded
twice above. The papers therefore allocate the pair together and split it by
hand.

### Every answer is recomputed, and that is not a formality

`chk` on a question is a lambda that derives the answer by a route the prose
does not use: a number for Section B, and for Section A the **option number**,
through `pick(value, [option values])`. `verify_tests.py` runs all of them and
requires **at least half of every paper** to carry one.

It earned its place immediately. Hand-checking and then recomputing found
**six wrong answer keys** across the three papers:

- the coil-at-the-centre field, where the solution text had drifted into
  nonsense (`6.28` was right, the working was not);
- an induced emf given as 1 V that is 10 V;
- a coplanarity condition giving &lambda; = 1, keyed as 2;
- (1 + &omega; &minus; &omega;&sup2;)&#8311;, keyed with the wrong sign;
- a perpendicular line keyed as `4x - 3y - 1 = 0` when substituting the point
  gives `+1`;
- two circles keyed as touching that in fact cut at two points.

**`pick()` also refuses to resolve when two options match**, which is what
caught a different failure: three "checks" written as
`pick(v, [v, ..., v + 1e-9, ...])` -- a value compared with itself, padded so
the list looked distinct. A check that cannot fail is worse than none, because
it buys false confidence. Removing those three exposed the last three wrong
keys above.

Two further papers' worth of discipline, both recorded upstream and both used
here: **`chk()` returns the number in the units the answer prints**, and
**a question whose working does not survive checking is dropped, not patched** --
a lens-plus-plane-mirror question went that way, because the sign convention
reverses mid-problem and I could not stand behind the answer.

### The percentile estimate, and what it is worth

`src/percentile.py` holds the published **JEE Main 2025** marks-against-
percentile table and interpolates it. Two independently published tables (the
2025 actual and the 2026 expected) agree to within about 0.1 percentile over the
whole range, which is what makes the curve usable; a third source claiming
200 marks is the 98th percentile is an outlier and is wrong -- the consistent
figure is about **99.78**.

The page reports a **band, not a point**, widening from &plusmn;0.02 above the
99.9th percentile to &plusmn;1.2 below the 90th, because that is roughly how far
the real curve moves between sessions. It also prints an approximate All-India
rank, because a percentile above 99.9 means nothing without one: 99.9 is still
about 1,200 people ahead.

**The page says plainly that this is an estimate from a mock, not a
prediction.** No mock is calibrated against a real cohort, and an easy or hard
shift moves everyone together. That caveat is in the result panel, not buried in
a footnote.

### The exam shell

`src/test_kit.py` carries one stylesheet and one script for all three papers.
It is modelled on NTA's own interface -- subject tabs, Section A and B, a
question palette with NTA's five states and colours, *Save & Next*, *Clear*,
*Mark for Review & Next* -- because sitting a mock in a different interface from
the real one wastes half of what a mock is for.

**The attempt locks once started.** The state machine lives in localStorage, and
the recovery is in the **load path, not the teardown path**: `beforeunload` and
`pagehide` are unreliable, especially on mobile, while the next load always
runs. A stored state of `running` seen at load time means the candidate left
without submitting, so the page offers the time that is left or submits what
was there. The clock **re-reads its deadline from storage on every tick** rather
than capturing it, so it cannot drift and it stops if the attempt is finalised
in another tab. Each paper has its own storage key, and `verify_tests.py`
asserts that no page carries another paper's key -- two papers sharing one would
overwrite each other's attempts.

**`confirm()` blocks the renderer**, so a `Runtime.evaluate` on a click that
raises one never returns. `verify_tests.py` fires those clicks without waiting
and answers the dialog on `Page.javascriptDialogOpening` -- the same trap
recorded for the Physics proofs MCQ upstream.

### Adding a fourth paper

Write `src/paper4_{phy,chem,math}.py` with 20 `Q(...)` and 5 `N(...)` each, add
a row to `PAPERS` in `src/build_tests.py`, and run the builder. The index picks
it up automatically, and `verify_site.py` fails if a paper in `PAPERS` is not
linked from it. The verifier also refuses a question that appears in two
papers, so the banks cannot quietly overlap.

**Chapter coverage across the three papers.** 27 of 29 Physics chapters appear,
19 of 25 in Chemistry and 19 of 20 in Mathematics. Every absence is either a
chapter NTA deleted (Communication Systems; Solid State and Surface Chemistry;
Isolation of Metals and Environmental Chemistry; Mathematical Reasoning) or one
measuring under about 1.2% of the paper, which is less than one question across
all three papers put together. A fourth paper should reach for those: Magnetism
and Matter, States of Matter, Haloalkanes and Haloarenes, Practical and
Analytical Chemistry.

**On a phone the question comes before the palette.** A sticky sidebar collapses
to the top of the page by default, which buried the stem under seventy-five
palette buttons -- you had to scroll before you could read anything.
`verify_tests.py` now measures both positions at 390px and fails if the palette
is above the question.

## Papers 4-6: assembled from past questions (added 2026-10-08)

Three more papers, linked from the same panel. **Every question in them was
actually set**, and carries the paper, shift and question number it came from.

```
site/test-4.html   PYQ Paper 1
site/test-5.html   PYQ Paper 2
site/test-6.html   PYQ Paper 3
```

Where they come from, in order of preference:

1. `pyq_{physics,chemistry,maths}.py` -- the 194 questions the revision decks
   quote, every one already checked against `corpus/classified.json`;
2. `pyq_extra_{physics,maths}.py` -- 42 more mined for these papers, to the same
   discipline, in the two subjects the decks held fewest of;
3. `pyq_exemplar.py` -- the NCERT Exemplar, **used only for slots the past
   papers cannot fill**, and never labelled as a JEE Main question.

Of the 225 questions, **216 are JEE Main questions** drawn from 2022 to 2026 and
**9 are Exemplar**. `verify_tests.py` fails if the Exemplar share of any paper
goes above an eighth.

### Why the Exemplar is needed at all

Mathematics runs out. The whole quotable yield of **1,926 classified
Mathematics questions** is 59 multiple-choice and 15 numerical &mdash; one short
of the 60 needed, with nothing to spare in Section B. And the mix is skewed:
sixteen of them are Permutations and Combinations against a measured weightage
of **1.85%**, because counting questions are the ones that survive text
extraction best, while Vector Algebra at **11.8%** yields almost nothing.

So the deal caps a chapter at three questions a paper and tops up from the
Exemplar. The Exemplar is the right fallback rather than an invented question:
it is a source NTA itself draws on, it is at the same standard, and every
answer is the book's own. Its multiple-choice sections extract cleanly from
`../Exlemper/` with the answers printed inline.

### The deal, and the three rules that shape it

`src/paper_pyq.py`, deterministic, no question in two papers:

- **Section B is dealt first.** Mathematics has exactly 15 numerical questions
  for 15 slots, so their chapters are forced whatever the weightage says;
  Section A then fills what the cap leaves. Dealing Section A first spends the
  allowance on chapters Section B then has to exceed.
- **The cap counts a chapter across both sections of one paper.** Capping each
  section separately permits three Permutations and Combinations in Section A
  and three more in Section B, which is six in one Mathematics paper.
- **Each question goes to the paper holding fewest of its chapter**, not
  round-robin. A plain round-robin honours the cap across the three papers put
  together but not within any one of them.

Chapters NTA dropped in 2024 are excluded by name (`DROPPED`), because the bank
was built from 2022-2026 and the student sits 2027.

### Are papers 1-3 as hard as the real thing? No.

Measured rather than guessed, over all 225 questions of each set:

```
                         stem, median   stems over 240 chars
written papers 1-3          85 chars            0%
real past questions        152 chars           25%
```

The written questions are **easier**. They are mostly one or two steps from a
single formula, while a real JEE Main question routinely carries more data than
it needs, chains two or three ideas, and offers distractors that are each the
result of a specific plausible error. Papers 1-3 are worth sitting for pacing
and for coverage; papers 4-6 are the real standard.

## Solution PDFs, in site/solutions/

```
python3 src/build_test_pdfs.py [1..6]      # no argument: all six
```

One per paper: every question in full, its options with the right one marked,
the answer, the worked solution, the trap, and a citation. **Deliberately not
linked from index.html** &mdash; they are the answer key, and a student who can
reach them from the landing page will reach them during the paper.
`verify_tests.py` asserts the index carries no `.pdf` link at all, and that was
tested by adding one.

The citation differs by the kind of paper, and this is the part worth getting
right:

- **Papers 4-6 print the source**: `JEE Main 2023-01-31, Shift 2, Q3`. Exact,
  because the question is that paper's.
- **Papers 1-3 print where the type has been asked.** The questions are written
  for those papers, so there is no source to cite and the document does not
  invent one. `src/trace_sources.py` searches the corpus for real questions of
  the same type and prints them with the shared terms that made the match, so
  the claim can be checked; where nothing close was found it says so.

How a type match is made, and why each rule is there: same subject and chapter;
shared terms weighted by how rare they are in that subject; **at least three
distinctive words and at least two shared two-word phrases**, because one
shared rare word is a coincidence and a phrase is not; and the matched paper's
own text must read as prose, since a garbled scan will share a few words with
anything. 33, 30 and 26 of the 75 questions trace; the rest say so.

## 2019, 2020 and 2021 added (2026-10-10)

The collection now runs **2019 to 2026: 162 shifts, 524 PDFs, 486 subject
papers**, every shift complete in all three subjects and every file checked by
content.

```
python3 src/fetch_old_years.py --dry-run     # parse and report, fetch nothing
python3 src/fetch_old_years.py [2019 2020 2021]
python3 src/verify_papers.py                 # 486 subject PDFs, 0 problems
```

```
year    Phy  Chem  Math  shifts
2019     16    16    16      16   <- new
2020     16    16    16      16   <- new
2021     26    26    26      26   <- new
```

### Parse the table row, never the filename

eSaral's year pages are tables: a date cell reading "24th Feb 2021- Shift 1"
and a cell holding the three subject links. The **filename format changes every
year** and cannot be relied on:

```
2021   2402-Physics-Paper-With-Ans-Solution-Morning.pdf          (DDMM)
2020   07 jan shift 01-Physics-v3-Image.pdf                      (and "9 JAN SHIFT 2.pdf",
                                                                  with no subject at all)
2019   09-01-19-Morning-Physics-With-Solution (NXPowerLite Copy).pdf
```

The row gives date, sitting and subject reliably; the anchor text gives the
subject even where the filename omits it.

**The date is not always the first cell.** 2019's table opens with a
serial-number column, so the parser tries every cell until one yields a date.
Taking `cells[0]` returned zero rows for that year and looked like a page
structure change.

### Two papers hidden by a full stop

Two 2019 hrefs end in `.pdf.` &mdash; a stray full stop in eSaral's own markup.
A link pattern of `href="([^"]+\.pdf)"` requires the quote immediately after
`.pdf` and **silently skips them**, which is the worst kind of miss: the row
still shows three subject names, so the page looks complete. It cost
11 January 2019 its Physics (Shift 1) and Mathematics (Shift 2) papers on the
first pass. The pattern now allows and trims trailing punctuation.

### 2021 ran four sessions, not two

`SESSION` in `build_readme.py` mapped month &rarr; session number on the
assumption that NTA runs two sittings a year. 2021 ran **four** &mdash; February,
March, July and August&ndash;September, the third having been postponed from
April &mdash; so July is session 2 in 2022 and session 3 in 2021 and the month
alone does not name the session. It is now `SESSION_MONTHS`, keyed by year, with
2023-onward falling back to January/April. The README's two session columns
became one column that lists however many there were.

**Two 2021 days ran a single Paper 1 sitting** and are not gaps: 22 July
(afternoon only) and 1 September (morning only).

### Count letters, not characters

`verify_papers.py` decided a file was an image-only scan by its extracted
length. Two 2021 Chemistry papers extract **13,500 characters of which only
about 400 are letters** &mdash; the rest are private-use glyphs from a broken
font encoding. A raw-length test calls those readable and then reports them as
having no solutions, which is the wrong diagnosis: they need OCR like any scan.
The test is now on `[A-Za-z]` count, floor 2,000, and the two files classify
correctly.

### What these years are good for, and what they must not be used for

**They are a question source, not a weightage source.**

The 2024 syllabus reduction sits in the middle of the collection. 2019-2021 are
all **pre-reduction**, so they set questions on Communication Systems, Solid
State and Surface Chemistry, metallurgy, environmental chemistry and
Mathematical Reasoning &mdash; chapters a 2027 candidate will not be examined
on. Folding them into the weightage would drag the measurement backwards.

So:

- `corpus/weightage.json` stays measured on **2022-2026** for the revision
  decks and on **2025-2026** for the papers. Do not widen it.
- Questions mined from 2019-2021 must still pass the `DROPPED` filter in
  `paper_pyq.py` before they reach a paper.
- What they genuinely add is **supply**, and most of all in Mathematics, which
  is the subject the extraction yields least of and the one that ran out at
  exactly 75 quotable questions across three papers. 58 new shifts is a 56%
  increase in papers to mine.

**152 of the 486 subject papers are image-only scans**, and they cluster in the
older years. `pdftotext` returns noise for those, so any grep of the corpus
silently misses them until `src/ocr_corpus.sh` has been run over them.

### Every paper is asked to confirm its own date

Most of these PDFs print their sitting on page 1 &mdash; *"Held On Thursday
10th JANUARY, 2019"* &mdash; which is evidence independent of the table row that
a file is filed correctly. `verify_papers.py` now parses that line and compares
it with the filename: **424 of the 486 confirm themselves**, 61 print no such
line, and **one disagreed**.

That one is worth recording, because the resolution is not the obvious one.
eSaral's 11 January 2019 evening Mathematics paper carries the **10 January
header**. It is not a misfiled duplicate: the two files differ in MD5 and in
page count, and OCR of page 1 shows them opening with entirely different
questions &mdash; a complex-number problem against a 3-D plane problem. So they
are two different sittings and the header is a copy-paste error by the
publisher; the giveaway is that the same header also reads *"TIME: 2:30 **AM**
To 5:30 PM"*. The table row wins, and the file is listed in `HEADER_WRONG` with
that reasoning rather than quietly renamed.

The check was proved by swapping two papers' filenames, which fails the build.

**All 152 image-only scans pass `--ocr`**: every one carries its solutions.

## Every past question with its solution (added 2026-10-09)

Three pages, linked from the landing page:

```
site/pyq-physics.html     site/pyq-chemistry.html     site/pyq-maths.html
```

```
python3 src/build_filelist.py      # which papers read, which need OCR
sh      src/ocr_corpus.sh          # OCR the scans (skips what is done)
python3 src/build_corpus.py        # extract every question
python3 src/classify.py            # put each in a chapter
python3 src/ncert_file.py          # which chapters each draws on
python3 src/build_pyq_pages.py     # the three pages
python3 src/verify_pyq_pages.py --ui
```

**These are the papers' own solutions, not written ones.** Every paper in this
collection is a "TEST PAPER WITH SOLUTION" file that prints its working after
each question, so the job is extraction, not authorship. `src/qa_split.py`
takes a corpus entry apart into stem, options, printed answer and solution;
where a part did not survive, the entry says so rather than having a gap filled.

### What the corpus can actually yield, measured

Not everything can be shown, and the numbers are worth stating plainly:

```
87%  of questions carry a solution marker
79%  have a solution body after it
31%  score 70+ and read cleanly end to end
49%  score 50+, which is the floor for appearing on these pages
```

The gap is the damage recorded throughout this file: two-column interleaving,
a third of the collection being scans, and maths symbols that `pdftotext` drops.
A question below the floor is **left out and counted**, not shown half-eaten.

### The quality score, and three things it had to learn

A first version scored a clean algebra question at **zero**, so the scorer was
rebuilt around what actually goes wrong:

- **Stray single letters are not debris in these subjects.** "x", "n", "A" are
  variables. Penalising them per occurrence punished every maths question.
- **Lost symbols are a proportion, not a count.** A long correct solution drops
  more Greek letters into private-use glyphs than a short one; a per-character
  penalty punishes length rather than damage.
- **Structure is not coherence, and this is the one that mattered.** A
  column-merged entry still has a stem, four options, an answer and a solution,
  and still reads as prose &mdash; it is just two questions' prose. It passed
  every structural test. **28% of the entries scoring 70+ were merged**, and the
  first rendering put three of them in the opening screen. They are now caught
  by their marks: a second `Sol.`, a second question number, a third answer
  marker. Damage to the **options** is also penalised separately, because an
  option list reading `tan? (=`, `cos "| 7` is unusable however well the stem
  reads.

The lesson, which generalises: **render the output and look at it.** The merge
problem was invisible to every check and obvious in the first screenshot.

### Chapters run in NCERT order; the later-chapter rule does not

The brief had two parts. One is delivered and one could not be.

**Delivered:** `src/ncert_order.py` places all 74 chapters at the position of
the last NCERT chapter they cover &mdash; Class 11 first, then Class 12 &mdash;
and the pages are built and verified in that order. Where this project merges
two NCERT chapters ("Matrices and Determinants"), the merged chapter sits at the
position of its *last* constituent, for the same reason the rule gives.

**Not applied:** re-filing a multi-chapter question under the later chapter.
The rule is sound; identifying which questions genuinely need two chapters is
what fails. The only evidence available is the signature scores, and:

- ties occur at a top score of 2 or 3 out of a possible 11 &mdash; one or two
  keyword hits, not a second chapter's worth of content;
- in three thousand questions only **two** ties occur at a score of 6 or more,
  so there is no high-confidence subset to apply it to;
- applying it anyway moves 614 questions, and a **random sample of 14 of those
  moves contained only 2 or 3 right ones**: a stoichiometry question moved to
  Hydrocarbons for mentioning C15H30, a zero-order kinetics question moved to
  Biomolecules because the reactant is testosterone, a combinations question
  moved to Matrices. About 20%, against the classifier's measured 87%.

So the rule is applied as an **annotation** &mdash; where a second chapter ties
at the top, the page names it as one the question also draws on &mdash; and the
page says plainly that the move is not made. Shipping 600 questions under the
wrong heading to honour a rule would be worse than saying it cannot be honoured.

`corpus/ncert.json` is written beside `corpus/classified.json` rather than
replacing it, because `classified.json` is what `weightage.py` measures and the
weightage drives the decks and the mock papers. Re-filing questions would move
those numbers for a reason that has nothing to do with how often a chapter is
examined.

## The questions are shown as pictures of the page (added 2026-10-09)

**The brief:** *"Many problems and their solutions have garbage in place of
symbols. Can you re-check the problems and correct them, maybe you can try to
solve them instead of just scraping it out. Make sure the option selected is the
same. Most of the answers cannot be understood."* And: *"please pick questions
from last 5 years only. But if the question is not in latest JEEMAIN syllabus
then discard it."*

**The first of those cannot be fixed by parsing better, and it is worth being
precise about why.** A root sign, an integral, a fraction bar, a superscript, a
Greek letter: `pdftotext` emits nothing for some of these, a bare digit for
others, and a private-use glyph for the rest. `x2 + 3` might be *x*&sup2; + 3 or
2*x* + 3 and the text does not say which. **The information is not in the text
layer at all** &mdash; so no amount of cleverness applied to the text recovers
it, and "solving the question instead" would mean authoring 3,500 answers and
hoping they match what the paper printed.

It is in the page. So each question is **cut out of the rendered PDF as an
image** and shown as the paper set it &mdash; stem, options, the answer the
paper marked, and the paper's own worked solution, with every symbol, table and
diagram intact. The extracted text is kept underneath each one in a disclosure,
so the page is still searchable, but it is no longer what the reader reads.

That also settles *"make sure the option selected is the same"* outright: the
crop carries the paper's own `Ans. (3)` line, so there is no re-marking step to
get wrong.

```
python3 src/build_qimages.py            # cut every question out, write the manifest
python3 src/build_qimages.py -j 8       # N papers at once (default 6)
python3 src/build_qimages.py --check    # match rate only, renders nothing
python3 src/qimage.py <paper.pdf> --render   # try one paper, look at the crops
python3 src/build_pyq_pages.py          # the three pages
python3 src/verify_pyq_pages.py --ui
```

`src/qimage.py` finds the rectangles, `src/build_qimages.py` drives it over the
collection and writes `corpus/qimages.json` keyed `<subject>/<date>/<shift>/<qno>`
&mdash; exactly how the corpus keys a question &mdash; and the images go to
`site/qimg/<year>/<subject>/`. 150 dpi greyscale JPEG: enough to read a
subscript, and these are black on white so colour costs three times the size for
nothing. Papers are independent, so the work goes through a process pool &mdash;
in one process the collection takes about two hours, mostly rendering and OCRing
the scans a page at a time; at `-j 8` it is a few minutes.

### Finding the question on the page

`extract._gutter` looks for a blank vertical band and **on these papers usually
finds none** &mdash; a running header, a wide figure or a table fills the middle.
The question numbers are the better signal, and five things had to be got right,
each of which silently lost half the questions first:

- **Cluster the number positions over the whole document, not per page.** A page
  carries three or four question numbers, which is too few: one stray "79." in a
  line of working is then a third of the evidence. Over nine pages the two real
  edges are seen thirty times and the strays are obviously strays.
- **Take the leftmost two strong clusters, not the two most populous.** The right
  column usually carries one question more than the left, so ranking by count
  makes the right column "first" and then finds nothing to its right.
- **Score the best *pair*.** A numbered list inside a solution can cluster hard
  enough to pass any strength test &mdash; a 2026 Mathematics paper has five at
  x=160 &mdash; and taking the next strong bin along puts the gutter at a quarter
  of the page width. Requiring the gutter to land in the middle third and
  maximising the evidence behind it picks the real column with no special case.
- **Set the strength bar against the biggest cluster, not the total.** A
  Mathematics paper has three times as many stray markers as a Physics one, and a
  fraction-of-the-total threshold then rises above the right column's own count
  and declares the paper single-column.
- **Anchor the question numbers to the measured column edge, not to the leftmost
  word in the column.** One wide word straddling the gutter puts `min(x)` 70
  points left of where the numbers sit, every number then fails the
  "within 26 points of the edge" test, and the whole column is lost in silence.

### Cutting it out

- **A question runs from its own topmost glyph to its own lowest**, not from the
  question number's baseline. A stem opening with a stacked fraction has its
  numerator a line above the number, and cutting at the number beheads it: a 2023
  Mathematics question lost the two 1s over `tan 75&deg;` and `tan 105&deg;`,
  which is the whole difference between tan 75&deg; and 1/tan 75&deg;. Padding is
  clamped at the midpoint of the gap to the neighbour so two crops cannot overlap.
- **The crop stops short of the *next column's* left edge, not at the
  word-assignment boundary.** That boundary sits a little left of the right
  column's text so no word is mis-assigned, which is right for sorting words and
  wrong for cutting pictures &mdash; cropping there shaves the tail of every line
  of the left column into the right column's image.
- **The running footer has to be measured, not guessed.** A 2025 Chemistry page
  sets its page number 42 points from the bottom; a half-inch band left it in,
  which dragged the crop down over an advertising banner. 52 points.

### Question numbers: three publishers, three conventions, and a wrong corpus

Allen and Aakash write `26.` at the head of the column; eSaral writes `Q.61`. A
bare number is never accepted as a marker or every quantity in a solution starts
a question.

The corpus pushes Section B's numbers up by 1000 so they cannot collide with
Section A (`qsplit.py`), and the crops have to reproduce that decision from the
page geometry. Two traps:

- **A lone stray marker must be dropped, not believed.** OCR turns a 7 in a
  solution into "1." at the head of a column and a naive reading sees the
  numbering restart there. A number that breaks the run on its own, with the run
  resuming straight after, is noise.
- **A restart has to look like one** &mdash; a drop to a single digit followed by
  several increasing numbers. Accepting any drop filed a scanned 2022 Chemistry
  paper as three sections, two of which did not exist.

**And `qsplit`'s numbering is itself sometimes wrong**, which the join has to
survive rather than trust. On `2023/Chemistry/2023-01-30-Shift-1` it reads six
spurious restarts into a run that is plainly 31 to 60 and files most of the paper
as 1036, 1038, 1040. The regions, read off page geometry rather than text order,
get that paper exactly right. So a region offers **both** readings of its number,
with and without the thousand, takes whichever the corpus actually holds, and no
two regions may claim one corpus row. That lifted coverage from 77.5% to 83.2%,
and folding in the scans took it to **95.1%** &mdash; 6,985 of the 7,347 corpus
questions in the window.

### The scans are included, and they are the ones that needed it most

About a fifth of the collection is page images &mdash; most of 2022, some of 2023
and 2024 &mdash; and those are exactly the papers whose text is worst. They have
no word rectangles to find the boundaries with, so the page is rendered and read
with `tesseract --psm 6 tsv` for the **positions** of the question numbers, after
which the ordinary column and region finding applies unchanged. The OCR is never
shown to anyone; the crop is the page.

### What the checking is for now

The old risk was a stem that had lost its symbols. The new risk is a crop of the
**wrong question**, so `verify_pyq_pages.py` re-cuts a sample of papers from
scratch &mdash; it does not read the boxes back out of the manifest, or a bug in
the mapping would confirm itself &mdash; pulls the words that fall inside each
crop's own rectangle, and requires the crop's **opening** to be a run of the
question it is filed under. That is the comparison an off-by-one in the section
numbering would fail.

**It compares the opening, not the whole crop, and the reason is instructive.**
Comparing in full scores about 60%, and nearly every failure is the *corpus*
being wrong rather than the crop: on `2023/Chemistry/2023-01-30-Shift-1` the
extracted text of Q37 has Q35's options spliced into the middle of it, while the
crop of Q37 reads correctly end to end. The images exist to route around exactly
that, so scoring them against it measures the wrong thing. On the opening the
agreement is **92&ndash;95%**, and the residue is stacked fractions reading out
of order in the check's own word sort, not bad crops &mdash; every one looked at
by hand was the right question.

### Scope: the last five years, current syllabus only

`WINDOW = (2022, 2026)` in `build_pyq_pages.py` and `build_qimages.py`, and the
five chapters NTA removed in the 2024 cut are excluded through the `DROPPED` set
`paper_pyq.py` already carries. `weightage.py` now pins the same window **in
code**, so rebuilding the corpus cannot quietly drag deleted chapters back into
the measurement.

### What it came to

```
                  shown   as the page   as text   too damaged   chapters
pyq-physics        2339         2285         54            68         29
pyq-chemistry      2278         2263         15            58         24
pyq-maths          2348         2314         34           128         20
```

**6,965 questions, 98&ndash;99% of them shown as the printed page**, against
3,545 before. 241 MB of crops in `site/qimg/`, lazily loaded.

The near-doubling is the second consequence below, not more papers: the same
corpus now yields twice as many usable questions because the text no longer has
to be readable for the question to be.

```
python3 src/verify_pyq_pages.py --ui   # 5746 checks, 0 problems
python3 src/verify_site.py --ui        # 8508 checks, 0 problems
python3 src/verify_tests.py            # 5617 checks, 0 problems
```

### One consequence worth knowing

**The text-quality floor only applies where there is no image.** It was a
judgement about the *text*; once the question is shown as a picture of the page
it is the wrong test, and dropping a stem that extracted as rubble would throw
away a sound question for a defect the reader never sees. That one change is
what took the pages from 3,545 questions to 6,965. Chapter placement still comes
from the text, so a question the corpus does not hold at all still cannot be
shown &mdash; that, not crop quality, is what limits coverage now.

**What the difference actually looks like.** 2022-06-24 Shift 1 Q2 extracts as

```
The remainder when 32022 is divided by 5 is : ... Sol. 32022 = (10 - 1)1011
= 1011C (10)1010 (-1)1 + ..... + 1011C (10)0 (-1)1011 1011 1 1011C 1011C
(10)1011 (-1)0 + 0 (10)1 (-1)1010 + 1010 = 5k -1, where k \uf0ce I
```

&mdash; `32022` for 3&sup2;&#8304;&sup2;&sup2;, the binomial terms out of order
with their subscripts detached, and a private-use glyph for &isin;. The crop of
the same question reads correctly end to end, and that paper is a **scan**.

### "Make sure the option selected is the same", audited

With a crop there is nothing to re-mark: the paper's own `Ans. (3)` line is in
the picture. The question is only live for the 103 text-only entries, and of
those **13 mark an option from parsed text** &mdash; 0.19% of the 6,965 shown,
every one of them already carrying the *partly extracted* flag. Before this work
it was every entry on the page.

### What is still text, and why

The eSaral **memory-based** 2024 January files (12 papers) are reconstructions,
not the paper: no question numbers, no solutions, just `Question: &hellip;
Options: &hellip; Answer: (a)`. Nothing can be cut out of them. CLAUDE.md already
warns against this tier upstream; they are flagged here so the gap is not read as
a bug. The 2025 January Aakash files are also memory-based but **do** carry full
solutions and crop normally.

#New Prediction Task
There are some websites which claim to use to AI and predict JEE Mains questions. They claim to get 45% accuracy in 2026 and are already publishing for 2027. Can you check if this is actually possible and is based on PYQ which you have can you generate 3 set of questions for Physics , Maths and Chemistry which may serve as a prediction set. I do not need sample papers but a list of JEE Main like questions. You can consult NCERT, NCERT Exemplar all are which downloaded in the /home/sayantan/Ujaan/class12/ directory . You can check the ISC and CBSE Competency papers to if you think that can give you a lead. But at the end I need 3 problem sets in PDF. With separate answer sheet.
