#!/usr/bin/env python3
"""Build the mock test papers in site/.

    python3 src/build_tests.py [1|2|3]        (no argument: all of them)

One self-contained page per paper: the questions, the exam shell, the scoring,
the percentile curve and every solution travel inside the file, so a paper can
be sat offline.  The questions are emitted as a JSON blob the script reads
rather than as markup, because the review screen has to re-render each question
after the paper is marked.
"""
import html, importlib, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import test_kit
import percentile
from paper_lib import (MINUTES, PER_SUBJECT_A, PER_SUBJECT_B, SUBJECTS, TOTAL,
                       paper)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')

# `kind` says where a paper's questions come from: 'authored' means written to
# the measured blueprint and assembled from paper<n>_{phy,chem,math}.py;
# 'pyq' means every question was actually set in a JEE Main paper and is dealt
# out of the verified bank by paper_pyq.py, so each carries an exact citation.
PAPERS = {
    '1': dict(num=1, kind='authored', out='test-1.html', key='jee-mock-1-v1',
              name='Mock Test 1',
              blurb='A straight-down-the-middle paper on the measured '
                    'weightage: nothing exotic, every chapter in proportion. '
                    'Sit this one first.'),
    '2': dict(num=2, kind='authored', out='test-2.html', key='jee-mock-2-v1',
              name='Mock Test 2',
              blurb='Harder on the calculation. More multi-step numericals '
                    'and more questions whose data has to be converted before '
                    'it can be used.'),
    '3': dict(num=3, kind='authored', out='test-3.html', key='jee-mock-3-v1',
              name='Mock Test 3',
              blurb='The widest spread of chapters, and the most "which '
                    'statement is correct" questions &mdash; the kind that '
                    'cannot be brute-forced.'),
    '4': dict(num=4, kind='pyq', out='test-4.html', key='jee-mock-4-v1',
              name='PYQ Paper 1',
              blurb='Every question here was actually set in a JEE Main paper '
                    'between 2022 and 2026, reproduced as that paper set it. '
                    'This is the real standard, not an imitation of it.'),
    '5': dict(num=5, kind='pyq', out='test-5.html', key='jee-mock-5-v1',
              name='PYQ Paper 2',
              blurb='A second full paper of real past questions, with no '
                    'question shared with any other paper here.'),
    '6': dict(num=6, kind='pyq', out='test-6.html', key='jee-mock-6-v1',
              name='PYQ Paper 3',
              blurb='The third and last full paper the collection can supply: '
                    'Mathematics runs out at exactly 75 quotable questions '
                    'across the three.'),
}


def esc(s):
    return html.escape(s, quote=False)


def blueprint_table(qs):
    rows = []
    for sub in SUBJECTS:
        chs = {}
        for q in qs:
            if q['sub'] == sub:
                chs[q['ch']] = chs.get(q['ch'], 0) + 1
        names = ', '.join(f"{c} ({n})" if n > 1 else c
                          for c, n in sorted(chs.items(), key=lambda x: (-x[1], x[0])))
        rows.append(f"<tr><td><b>{sub}</b></td><td>{PER_SUBJECT_A}</td>"
                    f"<td>{PER_SUBJECT_B}</td><td>100</td></tr>"
                    f"<tr><td colspan='4' style='color:var(--muted);font-size:13.5px'>"
                    f"{esc(names)}</td></tr>")
    return ('<table class="bp"><tr><th>Subject</th><th>Section A</th>'
            '<th>Section B</th><th>Marks</th></tr>' + ''.join(rows) + '</table>')


def questions(cfg):
    """A paper's questions in exam order, whichever kind of paper it is."""
    if cfg['kind'] == 'pyq':
        import paper_pyq
        qs = paper_pyq.items_for(cfg['num'])
        # the bank spells a solution `work` and a caution `why`; the page calls
        # them `sol` and `trap`
        return [dict(q, sol=q['work'], trap=q.get('why') or '') for q in qs]
    mods = [importlib.import_module(f'paper{cfg["num"]}_{s}')
            for s in ('phy', 'chem', 'math')]
    items = [x for m in mods for x in m.ITEMS]
    return paper(cfg['name'], cfg['blurb'], items)['questions']


def build(key):
    cfg = PAPERS[key]
    qs = questions(cfg)

    # the bank the page's script works from; `chk` is a build-time check and
    # has no business being shipped to the browser
    bank = [dict(sub=q['sub'], ch=q['ch'], kind=q['kind'], q=q['q'],
                 opts=q['opts'], ans=q['ans'], tol=q['tol'], sol=q['sol'],
                 trap=q['trap'] or '', src=q.get('src', ''))
            for q in qs]

    doc = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>JEE Main {esc(cfg['name'])}</title>
<style>{test_kit.CSS}</style>
</head><body>

<header class="bar"><div class="bar-in">
  <span class="brand">JEE Main {esc(cfg['name'])}<small>mock paper</small></span>
  <span class="pcount" id="pcount"></span>
  <span class="clock" id="clock">{MINUTES // 60}:00:00</span>
  <button class="primary" id="submitbtn">Submit</button>
</div></header>

<main>

<!-- ------------------------------------------------ the instructions gate -->
<section class="gate card" id="gate">
  <h1>{esc(cfg['name'])}</h1>
  <p class="lede">{cfg['blurb']}</p>

  <h3>The paper</h3>
  <ul>
    <li><b>{MINUTES} minutes</b>, {len(bank)} questions, <b>{TOTAL} marks</b>.</li>
    <li>Three subjects. Each has <b>Section A</b> &mdash; {PER_SUBJECT_A}
        multiple-choice questions with one correct option &mdash; and
        <b>Section B</b> &mdash; {PER_SUBJECT_B} numerical-value questions where
        you type a number.</li>
    <li><b>+4</b> for a correct answer, <b>&minus;1</b> for a wrong one, 0 for
        one left blank. Section B carries the same penalty as Section A, and
        all five of its questions are compulsory &mdash; that is the pattern in
        force since the 2025 session.</li>
    <li>You may move between questions freely and change any answer until you
        submit. Nothing is marked until then.</li>
  </ul>

  <h3>What this paper is built from</h3>
  <p>The chapter mix is <b>measured, not guessed</b>: it follows the share each
     chapter took of the 2025 and 2026 papers held in this collection, which is
     the syllabus as NTA has actually examined it since the 2024 reduction.
     Chapters NTA dropped &mdash; Communication Systems in Physics, Surface
     Chemistry and metallurgy in Chemistry, Mathematical Reasoning in
     Mathematics &mdash; are absent, because they are absent from the 2025 and
     2026 papers.</p>
  {blueprint_table(bank)}

  <h3>Once you start</h3>
  <ul>
    <li>The clock starts when you press the button and <b>does not stop</b>. If
        you close the page the clock keeps running; coming back offers you the
        time that is left, or submits what you had.</li>
    <li>When the time runs out the paper submits itself.</li>
    <li>After submitting you get your score, a percentile estimate, and
        <b>every question worked through</b> &mdash; right or wrong.</li>
  </ul>

  <div class="go">
    <button class="primary" id="startbtn">Start the paper</button>
    <a href="index.html">Back to all subjects</a>
  </div>
</section>

<!-- --------------------------------------------------------- the exam ---- -->
<section id="exam" hidden>
 <div class="wrap">
  <div class="card">
    <div class="qhead">
      <span class="qno" id="qno"></span>
      <span class="chip" id="qsub"></span>
      <span class="chip" id="qsec"></span>
      <span class="chip" id="qmark"></span>
    </div>
    <div class="qbody" id="qbody"></div>
    <div id="qans"></div>
    <div class="acts">
      <button id="prevbtn">&larr; Previous</button>
      <button id="clearbtn">Clear</button>
      <button id="markbtn">Mark for Review &amp; Next</button>
      <span class="sp"></span>
      <button class="primary" id="savebtn">Save &amp; Next &rarr;</button>
    </div>
  </div>
  <aside class="card pal">
    <h3>Questions</h3>
    <div id="palette"></div>
    <div class="key">
      <div><i style="background:#e7f4ec;border-color:#9ccfb3"></i>answered</div>
      <div><i style="background:#fff"></i>seen, not answered</div>
      <div><i style="background:#eef2f7"></i>not visited</div>
      <div><i style="background:#f3edfb;border-color:#c3aee0"></i>marked for review</div>
    </div>
  </aside>
 </div>
</section>

<!-- -------------------------------------------------------- the result --- -->
<section id="result" hidden>
  <div class="card">
    <h1 style="margin:0 0 4px;font-size:26px">Your paper</h1>
    <div class="score" id="scorebox"></div>
    <div id="bysub"></div>
    <p class="caveat"><b>About the percentile.</b> It is read off the published
      marks-against-percentile tables for JEE Main 2025, interpolated between
      their rows, and shown as a band because the real curve moves by a few
      hundredths between shifts. It assumes a cohort the size of 2025's. It is
      an <i>estimate from a mock</i>, not a prediction: no mock is calibrated
      against a real cohort, and an easy or hard shift moves everyone together.
      Read the band, not the digits.</p>
    <div class="go" style="margin-top:14px;display:flex;gap:10px;flex-wrap:wrap">
      <button id="againbtn">Clear and sit it again</button>
      <a href="index.html">Back to all subjects</a>
    </div>
  </div>
  <div class="rev card" style="margin-top:16px">
    <h2 style="margin:0;font-size:20px">Every question, worked through</h2>
    <div id="review"></div>
  </div>
</section>

</main>
<script>window.PAPER = {json.dumps(dict(name=cfg['name'], questions=bank))};</script>
<script>{test_kit.js(cfg['key'], MINUTES, percentile.js_table())}</script>
</body></html>"""

    os.makedirs(SITE, exist_ok=True)
    path = os.path.join(SITE, cfg['out'])
    open(path, 'w', encoding='utf-8').write(doc)
    cited = sum(1 for q in bank if q['src'])
    print(f"{cfg['out']}  {len(bank)} questions, {TOTAL} marks, "
          f"{cited} with an exact citation, {os.path.getsize(path)/1024:.0f} KB")
    return qs


if __name__ == '__main__':
    want = sys.argv[1:] or sorted(PAPERS)
    for k in want:
        build(k)
