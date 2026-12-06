#!/usr/bin/env python3
"""Build browsable HTML prediction sets for Physics, Chemistry and Mathematics.

    python3 src/build_pred_html.py [phy|chem|math ...]   (no arg: all three)

Writes:
    site/predict/predict-physics.html
    site/predict/predict-chemistry.html
    site/predict/predict-maths.html
    site/predict/index.html
"""
import html as htmlmod
import importlib
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT  = os.path.join(ROOT, 'site', 'predict')

SUBJ = {
    'phy':  ('Physics',     'pred_phy',  'predict-physics.html'),
    'chem': ('Chemistry',   'pred_chem', 'predict-chemistry.html'),
    'math': ('Mathematics', 'pred_math', 'predict-maths.html'),
}
QUOTA = json.load(open(os.path.join(HERE, 'pred_quota.json')))
BT    = json.load(open(os.path.join(HERE, 'pred_backtest.json')))

# colour scheme per tier
TIER_CLS  = {'A': 'tier-a', 'B': 'tier-b', 'C': 'tier-c'}
TIER_LABEL = {'A': 'Tier A — Highest priority', 'B': 'Tier B — Medium priority', 'C': 'Tier C — Lower priority'}

# ------------------------------------------------------------------ helpers --
def plain(s):
    return re.sub(r'\s+', ' ',
           htmlmod.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def load(sub):
    name, mod, _ = SUBJ[sub]
    sys.path.insert(0, HERE)
    items = list(importlib.import_module(mod).ITEMS)
    q = QUOTA[name]
    order = {c: i for i, c in enumerate(q)}
    seen = Counter()
    for it in items:
        c = it['ch']
        it['tier'] = q[c]['tiers'][min(seen[c], q[c]['total'] - 1)] if c in q else 'C'
        seen[c] += 1
    items.sort(key=lambda it: ('ABC'.index(it['tier']), order.get(it['ch'], 99)))
    return name, items


# ------------------------------------------------------------------ CSS/JS --
CSS = """
:root{
  --ink:#14181d;--muted:#5a6270;--rule:#d7dde5;--paper:#fff;
  --wash:#f3f6fa;--wash2:#eaf0f8;
  --ta:#b3261e;--ta-bg:#fbeae3;
  --tb:#b26a00;--tb-bg:#fdf5e0;
  --tc:#4a5563;--tc-bg:#eef1f5;
  --sol:#1b4f72;--sol-bg:#eaf4fb;
  --trap:#7b3f00;--trap-bg:#fdf0e0;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:var(--wash);color:var(--ink);
  font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  -webkit-text-size-adjust:100%}
a{color:#1a5276}

/* ---- sticky bar ---- */
.bar{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.97);
  border-bottom:1px solid var(--rule);backdrop-filter:blur(6px)}
.bar-in{max-width:900px;margin:0 auto;padding:9px 16px;display:flex;
  gap:8px;align-items:center;flex-wrap:wrap}
.brand{font-weight:700;font-size:15px;margin-right:auto}
.brand small{font-weight:400;color:var(--muted);font-size:13px;margin-left:6px}
button,select{font:inherit;color:inherit;background:#fff;
  border:1px solid var(--rule);border-radius:7px;padding:5px 12px;cursor:pointer}
button:hover,select:hover{border-color:#8c9bab}

/* ---- counters ---- */
.prog{height:3px;background:var(--rule)}
.prog>i{display:block;height:100%;background:var(--ta);transition:width .2s}
.count-line{font-size:13px;color:var(--muted);padding:4px 16px 6px;
  max-width:900px;margin:0 auto}

/* ---- main layout ---- */
main{max-width:900px;margin:0 auto;padding:18px 14px 100px}

/* ---- tier heading ---- */
.tier-heading{margin:28px 0 10px;font-weight:700;font-size:17px;
  display:flex;align-items:center;gap:10px;color:var(--ink)}
.tier-a .tier-badge{background:var(--ta-bg);color:var(--ta);border:1px solid var(--ta)}
.tier-b .tier-badge{background:var(--tb-bg);color:var(--tb);border:1px solid var(--tb)}
.tier-c .tier-badge{background:var(--tc-bg);color:var(--tc);border:1px solid var(--tc)}
.tier-badge{font-size:12px;font-weight:700;padding:2px 8px;border-radius:5px}

/* ---- question card ---- */
.qcard{background:var(--paper);border:1px solid var(--rule);border-radius:11px;
  padding:16px 18px 14px;margin-bottom:12px;box-shadow:0 1px 3px rgba(0,0,0,.04)}
.qcard.done{opacity:.55}
.qmeta{font-size:12px;color:var(--muted);margin-bottom:6px;display:flex;
  gap:8px;flex-wrap:wrap;align-items:center}
.qno{font-weight:700;font-size:13px;color:var(--ink)}
.qlabel{font-size:11px;font-weight:700;padding:2px 7px;border-radius:4px}
.tier-a .qlabel{background:var(--ta-bg);color:var(--ta)}
.tier-b .qlabel{background:var(--tb-bg);color:var(--tb)}
.tier-c .qlabel{background:var(--tc-bg);color:var(--tc)}
.qkind{color:var(--muted)}
.qstem{font-size:15px;line-height:1.65;margin:4px 0 10px}
.opts{list-style:none;padding:0;margin:0 0 10px}
.opts li{padding:4px 0;font-size:14.5px}
.opts .opt-mark{display:inline-block;width:22px;font-weight:600;
  color:var(--muted)}
.numlabel{font-size:13px;color:var(--muted);font-style:italic;margin-bottom:10px}

/* ---- show/hide button ---- */
.show-btn{font-size:13px;padding:4px 12px;border-radius:6px;
  background:#f0f4f8;border:1px solid #c8d4e0;cursor:pointer;color:var(--sol)}
.show-btn:hover{background:#e3edf8}
.done-btn{font-size:13px;padding:4px 12px;border-radius:6px;
  background:#f0f4f8;border:1px solid #c8d4e0;cursor:pointer;color:var(--muted)}
.done-btn.marked{background:#e8f8ef;color:#1a7a44;border-color:#a8d8ba}
.qbtns{display:flex;gap:8px;margin-bottom:0}

/* ---- answer panel ---- */
.ans-panel{display:none;margin-top:12px;border-top:1px solid var(--rule);padding-top:12px}
.ans-panel.open{display:block}
.ans-line{font-weight:700;font-size:14.5px;color:#1a7a44;margin-bottom:8px}
.sol-box{background:var(--sol-bg);border-left:3px solid var(--sol);
  border-radius:6px;padding:10px 13px;font-size:14px;line-height:1.65;margin-bottom:8px}
.sol-box .sol-label{font-size:11px;font-weight:700;color:var(--sol);letter-spacing:.5px;margin-bottom:4px}
.trap-box{background:var(--trap-bg);border-left:3px solid var(--trap);
  border-radius:6px;padding:8px 13px;font-size:13.5px;line-height:1.6;margin-bottom:8px}
.trap-box .trap-label{font-size:11px;font-weight:700;color:var(--trap);letter-spacing:.5px;margin-bottom:3px}
.lead-line{font-size:12.5px;color:var(--muted)}
.src-line{font-size:12px;color:var(--muted)}

/* ---- chapter filter ---- */
#ch-filter{max-width:280px}

/* ---- cover section ---- */
.cover{background:var(--paper);border:1px solid var(--rule);border-radius:12px;
  padding:20px 22px;margin-bottom:22px}
.cover h2{margin:0 0 8px;font-size:19px}
.cover p{margin:5px 0;font-size:14px;color:var(--muted)}
.bt-table{width:100%;border-collapse:collapse;font-size:12.5px;margin-top:8px}
.bt-table th{background:var(--ink);color:#fff;padding:5px 8px;text-align:left}
.bt-table td{padding:4px 8px;border:1px solid var(--rule)}

/* ---- done filter toggle ---- */
.hide-done .qcard.done{display:none}

/* ---- print ---- */
@media print{
  .bar,.prog,.count-line,.qbtns,#filter-bar{display:none!important}
  .ans-panel{display:block!important}
  .qcard{break-inside:avoid;page-break-inside:avoid;border:none;padding:8px 0;
    border-bottom:1px solid var(--rule);border-radius:0;box-shadow:none}
  main{padding:0}
}
"""

JS = r"""
(function(){
  var KEY = 'jee-pred-2027-' + SUBJ_KEY;
  var state = {};
  try{ state = JSON.parse(localStorage.getItem(KEY)||'{}'); }catch(e){}
  var total = 0, answered = 0;

  function save(){ try{localStorage.setItem(KEY, JSON.stringify(state))}catch(e){} }

  function countAnswered(){
    answered = Object.values(state).filter(function(v){return v.shown}).length;
    var el = document.getElementById('ans-count');
    if(el) el.textContent = answered + ' / ' + total + ' answered';
    var prog = document.querySelector('.prog>i');
    if(prog) prog.style.width = (total ? answered/total*100 : 0) + '%';
  }

  function restoreState(){
    document.querySelectorAll('.qcard').forEach(function(card){
      var id = card.dataset.id;
      if(!id) return;
      total++;
      if(state[id] && state[id].shown){
        var panel = card.querySelector('.ans-panel');
        var btn   = card.querySelector('.show-btn');
        if(panel) panel.classList.add('open');
        if(btn)   btn.textContent = 'Hide answer';
      }
      if(state[id] && state[id].done){
        card.classList.add('done');
        var dbtn = card.querySelector('.done-btn');
        if(dbtn){ dbtn.textContent = 'Done ✓'; dbtn.classList.add('marked'); }
      }
    });
    countAnswered();
  }

  window.toggleAnswer = function(id){
    var card  = document.getElementById('qcard-'+id);
    var panel = card.querySelector('.ans-panel');
    var btn   = card.querySelector('.show-btn');
    if(panel.classList.toggle('open')){
      btn.textContent = 'Hide answer';
      if(!state[id]) state[id] = {};
      state[id].shown = true;
    } else {
      btn.textContent = 'Show answer';
    }
    save(); countAnswered();
  };

  window.toggleDone = function(id){
    var card = document.getElementById('qcard-'+id);
    var dbtn = card.querySelector('.done-btn');
    if(!state[id]) state[id] = {};
    state[id].done = !state[id].done;
    card.classList.toggle('done', state[id].done);
    dbtn.textContent = state[id].done ? 'Done ✓' : 'Mark done';
    dbtn.classList.toggle('marked', state[id].done);
    save();
  };

  window.revealAll = function(){
    document.querySelectorAll('.qcard').forEach(function(card){
      var id    = card.dataset.id;
      var panel = card.querySelector('.ans-panel');
      var btn   = card.querySelector('.show-btn');
      if(panel && !panel.classList.contains('open')){
        panel.classList.add('open');
        if(btn) btn.textContent = 'Hide answer';
        if(id){ if(!state[id]) state[id]={}; state[id].shown=true; }
      }
    });
    save(); countAnswered();
  };

  window.hideAll = function(){
    document.querySelectorAll('.qcard').forEach(function(card){
      var id    = card.dataset.id;
      var panel = card.querySelector('.ans-panel');
      var btn   = card.querySelector('.show-btn');
      if(panel){ panel.classList.remove('open'); if(btn) btn.textContent = 'Show answer'; }
    });
    save(); countAnswered();
  };

  window.filterChapter = function(val){
    document.querySelectorAll('.qcard,.tier-heading').forEach(function(el){
      if(!val){ el.style.display=''; return; }
      if(el.classList.contains('tier-heading')){ el.style.display=''; return; }
      el.style.display = (el.dataset.ch === val) ? '' : 'none';
    });
  };

  window.toggleHideDone = function(btn){
    document.querySelector('main').classList.toggle('hide-done');
    btn.textContent = document.querySelector('main').classList.contains('hide-done')
      ? 'Show done' : 'Hide done';
  };

  document.addEventListener('DOMContentLoaded', restoreState);
})();
"""

# ------------------------------------------------------------------ HTML pieces --
def esc(s):
    return s  # content is already HTML from the banks

def bt_row(name):
    v = BT.get('2026', {}).get(name, {})
    if not v:
        return ''
    return f"""<table class="bt-table">
<tr><th>Test on 2026, trained 2022-25</th><th>Top-10 chapter overlap</th>
<th>2026 Qs in top 10</th><th>in top 15</th><th>Close match (≥70%)</th></tr>
<tr><td>{name}</td><td>{v.get('top10_overlap','?')} of 10</td>
<td>{v.get('cov10',0):.0%}</td><td>{v.get('cov15',0):.0%}</td>
<td>{v.get('sim70',0):.0%}</td></tr>
</table>"""


def chapter_options(items):
    seen = []
    for it in items:
        if it['ch'] not in seen:
            seen.append(it['ch'])
    opts = ['<option value="">All chapters</option>']
    for c in seen:
        opts.append(f'<option value="{htmlmod.escape(c)}">{htmlmod.escape(c)}</option>')
    return '\n'.join(opts)


def render_opts(opts, ans_key):
    """opts is a list of HTML strings; ans_key is 1-based int."""
    li = []
    for i, o in enumerate(opts, 1):
        mark = ' style="color:#1a7a44;font-weight:700"' if i == ans_key else ''
        tick = ' ✓' if i == ans_key else ''
        li.append(f'<li><span class="opt-mark">({i})</span>'
                  f'<span{mark}>{o}{tick}</span></li>')
    return '\n'.join(li)


def qcard_html(n, it, card_class):
    cid = str(n)
    kind_label = 'Multiple choice' if it['kind'] == 'mcq' else 'Numerical value'
    tier_cls   = TIER_CLS.get(it['tier'], 'tier-c')
    ql_cls     = tier_cls

    # answer line
    if it['kind'] == 'mcq':
        ans_html = f"Answer: ({it['ans']}) {it['opts'][it['ans']-1]}"
        opts_block = f'<ul class="opts">\n{render_opts(it["opts"], it["ans"])}\n</ul>'
    else:
        tol = it.get('tol', 0)
        ans_html = f"Answer: {it['ans']}" + (f" (±{tol})" if tol else "")
        opts_block = f'<p class="numlabel"><em>Numerical-value question — write your answer.</em></p>'

    sol_html = ''
    if it.get('sol'):
        sol_html = f'''<div class="sol-box">
<div class="sol-label">SOLUTION</div>
{it["sol"]}
</div>'''

    trap_html = ''
    if it.get('trap'):
        trap_html = f'''<div class="trap-box">
<div class="trap-label">TRAP</div>
{it["trap"]}
</div>'''

    lead_html = ''
    if it.get('lead'):
        lead_html = f'<p class="lead-line"><strong>Lead:</strong> {htmlmod.escape(it["lead"])}</p>'

    return f'''<div id="qcard-{cid}" class="qcard {ql_cls}" data-id="{cid}" data-ch="{htmlmod.escape(it['ch'])}">
  <div class="qmeta">
    <span class="qno">Q{n}</span>
    <span class="qlabel">{it['tier']}</span>
    <span class="qkind">{kind_label}</span>
    <span class="qkind">· {htmlmod.escape(it['ch'])}</span>
  </div>
  <div class="qstem">{it['q']}</div>
  {opts_block}
  <div class="qbtns">
    <button class="show-btn" onclick="toggleAnswer('{cid}')">Show answer</button>
    <button class="done-btn" onclick="toggleDone('{cid}')">Mark done</button>
  </div>
  <div class="ans-panel">
    <p class="ans-line">{ans_html}</p>
    {sol_html}
    {trap_html}
    {lead_html}
  </div>
</div>'''


def build_subject_html(sub):
    name, mod, fname = SUBJ[sub]
    _, items = load(sub)
    q = QUOTA[name]
    total_mcq = sum(1 for i in items if i['kind'] == 'mcq')
    total_num = sum(1 for i in items if i['kind'] == 'num')
    tier_counts = Counter(i['tier'] for i in items)
    pdf_q  = f"JEE-Main-2027-Prediction-{name}-Questions.pdf"
    pdf_a  = f"JEE-Main-2027-Prediction-{name}-Answers.pdf"
    subj_key = sub  # for localStorage

    # build body content
    cards = []
    cur_tier = None
    for n, it in enumerate(items, 1):
        if it['tier'] != cur_tier:
            cur_tier = it['tier']
            lbl = TIER_LABEL.get(cur_tier, f'Tier {cur_tier}')
            tier_cls = TIER_CLS.get(cur_tier, 'tier-c')
            cards.append(f'<div class="tier-heading {tier_cls}">'
                          f'<span class="tier-badge">{cur_tier}</span>'
                          f'<span>{lbl} ({tier_counts[cur_tier]} questions)</span></div>')
        tier_cls = TIER_CLS.get(it['tier'], 'tier-c')
        cards.append(qcard_html(n, it, tier_cls))

    chapter_opt_html = chapter_options(items)

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>JEE Main 2027 Prediction — {name}</title>
<style>{CSS}</style>
<script>var SUBJ_KEY='{subj_key}';</script>
<script>{JS}</script>
</head>
<body>
<nav class="bar">
  <div class="bar-in">
    <span class="brand">JEE Main 2027 Prediction <small>{name}</small></span>
    <button onclick="revealAll()">Reveal all</button>
    <button onclick="hideAll()">Hide all</button>
    <button onclick="toggleHideDone(this)">Hide done</button>
    <select id="ch-filter" onchange="filterChapter(this.value)">{chapter_opt_html}</select>
    <a href="index.html" style="font-size:13px;text-decoration:none;color:var(--muted)">← Index</a>
  </div>
  <div class="prog"><i id="prog-bar" style="width:0"></i></div>
  <div class="count-line"><span id="ans-count">0 / {len(items)} answered</span>
    &nbsp;·&nbsp; {total_mcq} MCQ &nbsp;·&nbsp; {total_num} Numerical
    &nbsp;·&nbsp;
    <a href="{pdf_q}" target="_blank">📄 Questions PDF</a>
    &nbsp;·&nbsp;
    <a href="{pdf_a}" target="_blank">📄 Answers PDF</a>
  </div>
</nav>
<main>
  <div class="cover">
    <h2>JEE Main 2027 — {name} Prediction Set</h2>
    <p>{len(items)} questions ({total_mcq} multiple choice + {total_num} numerical value).
       Tier A questions cover the highest-weight chapters and most recurrent types — do these first.</p>
    <p><strong>How chosen:</strong> Chapter mix is 70% 2025–26 share + 30% 2022–24 share.
       Within each chapter, types that recur across 2022–2026 come first, then leads from
       NCERT, NCERT Exemplar and competency papers. Every answer was recomputed independently.</p>
    <p><strong>Disclaimer:</strong> This is a probability-weighted practice list, not a forecast.
       NTA publishes nothing in advance; no exact question can be predicted.</p>
    <p><strong>Back-test on 2026 (trained on 2022–25):</strong></p>
    {bt_row(name)}
  </div>

{chr(10).join(cards)}
</main>
</body>
</html>"""

    out_path = os.path.join(OUT, fname)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(page)
    print(f"  {fname}  ({len(items)} questions)")
    return fname


def build_index():
    rows = []
    subjects = [
        ('Physics',     'predict-physics.html',   'pred_phy',  'phy'),
        ('Chemistry',   'predict-chemistry.html',  'pred_chem', 'chem'),
        ('Mathematics', 'predict-maths.html',      'pred_math', 'math'),
    ]
    for name, fname, mod, sub in subjects:
        pdf_q = f"JEE-Main-2027-Prediction-{name}-Questions.pdf"
        pdf_a = f"JEE-Main-2027-Prediction-{name}-Answers.pdf"
        rows.append(f"""  <div class="subj-card">
    <h2>{name}</h2>
    <p>150 questions · 120 MCQ + 30 Numerical</p>
    <div class="links">
      <a class="btn-browse" href="{fname}">Browse &amp; Solve →</a>
      <a class="btn-pdf" href="{pdf_q}" target="_blank">Questions PDF</a>
      <a class="btn-pdf" href="{pdf_a}" target="_blank">Answers PDF</a>
    </div>
  </div>""")

    idx_css = """
:root{--ink:#14181d;--muted:#5a6270;--rule:#d7dde5;--paper:#fff;--wash:#f3f6fa}
*{box-sizing:border-box}html,body{margin:0;padding:0}
body{background:var(--wash);color:var(--ink);
  font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
header{background:#14181d;color:#fff;padding:28px 24px}
header h1{margin:0;font-size:24px}header p{margin:6px 0 0;opacity:.7;font-size:14px}
main{max-width:860px;margin:0 auto;padding:28px 16px 80px}
.intro{background:#fff;border:1px solid var(--rule);border-radius:11px;
  padding:18px 20px;margin-bottom:26px;font-size:14.5px;line-height:1.65}
.intro h2{margin:0 0 8px;font-size:17px}
.intro strong{color:#b3261e}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.subj-card{background:#fff;border:1px solid var(--rule);border-radius:11px;
  padding:20px;box-shadow:0 1px 3px rgba(0,0,0,.04)}
.subj-card h2{margin:0 0 6px;font-size:18px}
.subj-card p{margin:0 0 14px;font-size:13.5px;color:var(--muted)}
.links{display:flex;flex-direction:column;gap:8px}
.btn-browse{background:#14181d;color:#fff!important;text-decoration:none;
  padding:8px 14px;border-radius:7px;font-size:14px;font-weight:600;text-align:center}
.btn-browse:hover{background:#2c3540}
.btn-pdf{background:#f0f4f8;color:#1a5276!important;text-decoration:none;
  padding:6px 12px;border-radius:7px;font-size:13px;text-align:center;
  border:1px solid #c8d4e0}
.btn-pdf:hover{background:#e3edf8}
.disclaimer{font-size:12.5px;color:var(--muted);margin-top:20px;padding-top:14px;
  border-top:1px solid var(--rule)}
"""

    idx = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>JEE Main 2027 — Prediction Sets</title>
<style>{idx_css}</style>
</head>
<body>
<header>
  <h1>JEE Main 2027 — Prediction Sets</h1>
  <p>Probability-weighted practice questions for Physics, Chemistry and Mathematics</p>
</header>
<main>
  <div class="intro">
    <h2>What this is</h2>
    <p>Three sets of 150 questions each, chosen as the problem types most likely to recur based on
    a measurement of 2022–2026 JEE Main papers. <strong>This is a practice list, not a forecast.</strong>
    NTA publishes nothing in advance; no exact question can be predicted. What can be measured is
    chapter-level recurrence — the back-test shows ~60–70% of 2026 questions fell in the top 10
    chapters ranked from earlier years. Practise the <em>types</em>.</p>
    <p><strong>Tiers:</strong> <strong style="color:#b3261e">A</strong> = highest-weight chapters and
    most recurrent types (do these first) ·
    <strong style="color:#b26a00">B</strong> = medium ·
    <strong style="color:#4a5563">C</strong> = lower weight and book leads.
    Every MCQ has four options; numericals are integers or short decimals.
    Answers are hidden — click "Show answer" or "Reveal all" in each deck.</p>
  </div>
  <div class="cards">
{chr(10).join(rows)}
  </div>
  <p class="disclaimer">Questions are freshly authored for recurring types; every answer was
  recomputed by an independent route. The back-test figures measure chapter-level
  overlap, not question-level match. See the PDF covers for the full methodology.</p>
</main>
</body>
</html>"""

    out_path = os.path.join(OUT, 'index.html')
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(idx)
    print(f"  index.html")


if __name__ == '__main__':
    subs = [a for a in sys.argv[1:] if a in SUBJ] or list(SUBJ)
    os.makedirs(OUT, exist_ok=True)
    for sub in subs:
        build_subject_html(sub)
    build_index()
    print("Done. Open site/predict/index.html")
