#!/usr/bin/env python3
"""The shared shell for the mock test papers.

One stylesheet and one script, so three papers cannot drift apart.  Same house
rules as the revision decks: **no CDN, no maths library, light palette only**,
everything in one self-contained file that works offline.

The page is modelled on NTA's own exam interface, because sitting a mock in a
different interface from the real one wastes half of what a mock is for:

* an **instructions gate** before the clock starts;
* subject tabs (Physics / Chemistry / Mathematics) and, inside each, Section A
  (multiple choice) and Section B (numerical value);
* *Save & Next*, *Clear*, *Mark for Review & Next*, *Previous*;
* a **question palette** carrying NTA's five states and their colours --
  not visited, not answered, answered, marked for review, answered and marked;
* a countdown that **submits the paper itself** when it runs out.

**The attempt locks once started**, which is the point of the page.  The state
machine lives in localStorage: a stored state of `running` seen at load time
means the candidate left without submitting, so the attempt is finalised there
and then and the marked paper is shown.  The recovery is in the **load path,
not the teardown path**, because `beforeunload` and `pagehide` are unreliable --
on mobile especially -- while the next load always runs.  The clock re-reads
its deadline from storage on every tick rather than capturing it, so it cannot
drift and it stops if the attempt is finalised in another tab.
"""

CSS = r"""
:root{
  --ink:#14181d; --muted:#5d6672; --rule:#d7dde5; --paper:#ffffff;
  --wash:#f3f6fa; --wash2:#eef2f7;
  --hi:#8c2f16; --hi-bg:#fbeae3;
  --ok:#17633c; --ok-bg:#e7f4ec; --bad:#9c2b2b; --bad-bg:#fbeced;
  --mark:#6b3fa0; --mark-bg:#f3edfb; --warn:#8a6a12;
  --ex:#31506e; --ex-bg:#f2f6fa;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:var(--wash);color:var(--ink);
  font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  -webkit-text-size-adjust:100%}
a{color:var(--hi)}
[hidden]{display:none!important}

/* ---- top bar ---------------------------------------------------------- */
.bar{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.97);
  border-bottom:1px solid var(--rule);backdrop-filter:saturate(1.6) blur(6px)}
.bar-in{max-width:1120px;margin:0 auto;padding:8px 16px;display:flex;gap:10px;
  align-items:center;flex-wrap:wrap}
.brand{font-weight:700;margin-right:auto;white-space:nowrap}
.brand small{font-weight:400;color:var(--muted);margin-left:8px}
.clock{font-variant-numeric:tabular-nums;font-weight:700;font-size:18px;
  padding:3px 10px;border-radius:7px;background:var(--wash2);border:1px solid var(--rule)}
.clock.low{background:var(--bad-bg);border-color:#e2b5b5;color:var(--bad)}
.pcount{color:var(--muted);font-size:14px;font-variant-numeric:tabular-nums}
button{font:inherit;color:inherit;background:#fff;border:1px solid var(--rule);
  border-radius:7px;padding:6px 12px;cursor:pointer}
button:hover:not(:disabled){border-color:#aab4c2}
button:disabled{opacity:.45;cursor:default}
button.primary{background:var(--hi);color:#fff;border-color:var(--hi);font-weight:600}
button.primary:hover:not(:disabled){filter:brightness(1.08)}

/* ---- layout ----------------------------------------------------------- */
main{max-width:1120px;margin:0 auto;padding:16px;overflow-x:hidden}
.wrap{display:grid;gap:16px;grid-template-columns:minmax(0,1fr) 280px;align-items:start}
.card{background:var(--paper);border:1px solid var(--rule);border-radius:12px;
  padding:18px 20px 20px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:12px}
.tabs button{border-radius:999px;padding:5px 14px;font-size:14.5px}
.tabs button[aria-selected="true"]{background:var(--hi);color:#fff;border-color:var(--hi);font-weight:600}
.sec{display:flex;gap:6px;flex-wrap:wrap;margin:0 0 14px}
.sec button{font-size:13.5px;padding:4px 11px}
.sec button[aria-selected="true"]{background:var(--wash2);border-color:#aab4c2;font-weight:600}

/* ---- the question ----------------------------------------------------- */
.qhead{display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;margin-bottom:8px}
.qno{font-weight:700;font-size:17px}
.chip{font-size:11.5px;color:var(--muted);border:1px solid var(--rule);
  border-radius:999px;padding:2px 9px;background:var(--wash)}
.qbody{font-size:16.5px;margin:6px 0 2px;overflow-wrap:break-word}
.qbody p{margin:.5em 0}
ol.opts{list-style:none;margin:14px 0 0;padding:0;counter-reset:opt}
ol.opts li{counter-increment:opt;margin-top:8px}
ol.opts label{display:flex;gap:10px;align-items:flex-start;cursor:pointer;
  border:1px solid var(--rule);border-radius:9px;padding:9px 12px;background:#fff}
ol.opts label:hover{border-color:#aab4c2;background:var(--wash)}
ol.opts input{margin:4px 0 0}
ol.opts label .n{font-weight:700;color:var(--muted);min-width:1.6em}
.numin{margin-top:14px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.numin input{font:inherit;padding:8px 12px;border:1px solid var(--rule);border-radius:9px;
  width:190px;background:#fff}
.numin .hint{color:var(--muted);font-size:13.5px}
.acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px;
  padding-top:14px;border-top:1px solid var(--rule)}
.acts .sp{margin-left:auto}

/* ---- palette ---------------------------------------------------------- */
.pal{position:sticky;top:64px}
.pal h3{margin:0 0 10px;font-size:14px;letter-spacing:.06em;text-transform:uppercase;
  color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(5,1fr);gap:7px}
.grid button{padding:0;height:36px;border-radius:7px;font-size:14px;font-weight:600;
  font-variant-numeric:tabular-nums}
.grid button[data-s="na"]{background:#fff}
.grid button[data-s="ans"]{background:var(--ok-bg);border-color:#9ccfb3;color:var(--ok)}
.grid button[data-s="mk"]{background:var(--mark-bg);border-color:#c3aee0;color:var(--mark)}
.grid button[data-s="amk"]{background:var(--mark-bg);border-color:#c3aee0;color:var(--mark);
  box-shadow:inset 0 -4px 0 var(--ok)}
.grid button[data-s="nv"]{background:var(--wash2);color:var(--muted)}
.grid button.cur{outline:2px solid var(--hi);outline-offset:1px}
.key{margin-top:14px;font-size:12.5px;color:var(--muted);line-height:1.9}
.key i{display:inline-block;width:13px;height:13px;border-radius:4px;vertical-align:-2px;
  margin-right:6px;border:1px solid var(--rule)}
.pal .subt{margin-top:14px;font-size:13px;color:var(--muted)}

/* ---- gate / instructions ---------------------------------------------- */
.gate{max-width:820px;margin:24px auto}
.gate h1{font-size:28px;margin:0 0 6px;letter-spacing:-.02em}
.gate .lede{color:var(--muted);margin:0 0 16px}
.gate ul{padding-left:20px;line-height:1.8}
.gate .go{margin-top:18px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.gate label{font-size:14.5px}
table.bp{border-collapse:collapse;width:100%;font-size:14.5px;margin:10px 0}
table.bp th,table.bp td{border:1px solid var(--rule);padding:6px 9px;text-align:left}
table.bp th{background:var(--wash2);font-weight:600}

/* ---- result ----------------------------------------------------------- */
.score{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));
  margin:4px 0 6px}
.score .box{border:1px solid var(--rule);border-radius:11px;padding:14px 16px;background:var(--wash)}
.score .big{font-size:30px;font-weight:700;letter-spacing:-.02em;line-height:1.15}
.score .lab{font-size:12.5px;color:var(--muted);text-transform:uppercase;letter-spacing:.06em}
.score .sub{font-size:13.5px;color:var(--muted);margin-top:3px}
.caveat{font-size:13.5px;color:var(--muted);margin:10px 0 0}
.rev{margin-top:18px}
.rev .q{border:1px solid var(--rule);border-radius:11px;padding:14px 16px;margin-top:12px;
  background:#fff}
.rev .q.right{border-left:4px solid var(--ok)}
.rev .q.wrong{border-left:4px solid var(--bad)}
.rev .q.skip{border-left:4px solid var(--rule)}
.verdict{font-size:12.5px;font-weight:700;text-transform:uppercase;letter-spacing:.06em}
.right .verdict{color:var(--ok)} .wrong .verdict{color:var(--bad)} .skip .verdict{color:var(--muted)}
.rev ol.opts li{margin-top:5px}
.rev ol.opts .o{display:flex;gap:10px;border:1px solid var(--rule);border-radius:9px;
  padding:7px 11px;background:#fff}
.rev ol.opts .o.ok{background:var(--ok-bg);border-color:#9ccfb3;font-weight:600}
.rev ol.opts .o.no{background:var(--bad-bg);border-color:#e2b5b5}
.rev .src{color:var(--muted);font-size:12.8px;margin:4px 0 0;font-style:italic}
.rev .sol{margin-top:11px;background:var(--ex-bg);border-left:3px solid var(--ex);
  border-radius:9px;padding:11px 13px;font-size:15.3px}
.rev .sol b.t{color:var(--ex);text-transform:uppercase;letter-spacing:.06em;font-size:12.5px}
.rev .trap{margin-top:8px;color:#333b46;font-size:14.6px}
.rev .ansline{margin-top:9px;font-weight:700}
.tw{overflow-x:auto}

@media (max-width:860px){
  /* one column, and the QUESTION comes first.  Putting the palette on top --
     which is what a sticky sidebar collapses to by default -- buries the
     question under 75 buttons on a phone, so you scroll before you can read
     anything. */
  .wrap{grid-template-columns:minmax(0,1fr)}
  .pal{position:static;order:2}
  .wrap>.card:first-child{order:1}
  .grid{grid-template-columns:repeat(10,1fr)}
}
@media (max-width:560px){
  main{padding:10px} .card{padding:14px 14px 16px}
  .grid{grid-template-columns:repeat(6,1fr)}
  .numin input{width:100%}
}
@media print{
  .bar,.pal,.acts,.tabs,.sec{display:none!important}
  body{background:#fff} .card{border:0;box-shadow:none;padding:0}
}
"""


def js(key, minutes, pct_table):
    """The exam script, bound to its own localStorage key.

    Two papers sharing a key would bleed one attempt's answers into the other,
    so every paper gets its own.
    """
    return (_JS.replace('__KEY__', key)
               .replace('__MINUTES__', str(minutes))
               .replace('__PCT__', pct_table))


_JS = r"""
(function(){
  var KEY = '__KEY__', MINUTES = __MINUTES__, PCT = __PCT__;
  var Q = window.PAPER.questions, NAME = window.PAPER.name;
  var SUBS = ['Physics','Chemistry','Mathematics'];
  var gate = document.getElementById('gate'), exam = document.getElementById('exam'),
      result = document.getElementById('result');

  function load(){ try { return JSON.parse(localStorage.getItem(KEY) || 'null'); }
                   catch(e){ return null; } }
  function save(s){ try { localStorage.setItem(KEY, JSON.stringify(s)); } catch(e){} }

  var S = load();
  if (!S || S.state !== 'running'){          // nothing running: hide the clock
    document.getElementById('clock').hidden = true;
    document.getElementById('submitbtn').hidden = true;
  }

  // ---- scoring ---------------------------------------------------------
  function graded(st){
    var g = [], tot = 0, per = {};
    SUBS.forEach(function(s){ per[s] = {c:0,w:0,s:0,m:0}; });
    for (var i=0;i<Q.length;i++){
      var q = Q[i], a = st.ans[i], v;
      if (a === null || a === undefined || a === ''){ v = 'skip'; }
      else if (q.kind === 'mcq'){ v = (Number(a) === q.ans) ? 'right' : 'wrong'; }
      else {
        var x = parseFloat(a);
        v = (isFinite(x) && Math.abs(x - q.ans) <= (q.tol || 0)) ? 'right' : 'wrong';
      }
      var mk = v === 'right' ? 4 : (v === 'wrong' ? -1 : 0);
      tot += mk; g.push(v);
      var p = per[q.sub];
      p.m += mk; if (v==='right') p.c++; else if (v==='wrong') p.w++; else p.s++;
    }
    return {g:g, total:tot, per:per};
  }

  // Interpolate the published marks-against-percentile curve.  Negative totals
  // are possible on this paper and are reported as zero -- the real exam's
  // curve does not extend below zero either.
  function percentile(marks){
    marks = Math.max(0, Math.min(300, marks));
    for (var i=0;i<PCT.length-1;i++){
      var hi = PCT[i], lo = PCT[i+1];
      if (marks <= hi[0] && marks >= lo[0]){
        var f = hi[0]===lo[0] ? 0 : (marks-lo[0])/(hi[0]-lo[0]);
        return {p: lo[1] + f*(hi[1]-lo[1]), r: Math.round(lo[2] + f*(hi[2]-lo[2]))};
      }
    }
    return {p:0, r:PCT[PCT.length-1][2]};
  }
  function spread(p){ return p>=99.9?0.02 : p>=99?0.08 : p>=97?0.20 : p>=90?0.50 : 1.20; }

  // ---- the exam --------------------------------------------------------
  var cur = 0, tick = null;

  function fresh(){
    return {state:'running', started:Date.now(),
            deadline: Date.now() + MINUTES*60000,
            ans: Q.map(function(){ return null; }),
            seen: Q.map(function(){ return false; }),
            mark: Q.map(function(){ return false; })};
  }

  function start(){
    S = fresh(); save(S);
    document.getElementById('clock').hidden = false;
    document.getElementById('submitbtn').hidden = false;
    document.getElementById('pcount').hidden = false;
    gate.hidden = true; exam.hidden = false;
    cur = 0; render(); startClock();
  }

  function fmt(ms){
    if (ms < 0) ms = 0;
    var t = Math.floor(ms/1000), h = Math.floor(t/3600),
        m = Math.floor((t%3600)/60), s = t%60;
    function p2(n){ return (n<10?'0':'')+n; }
    return h + ':' + p2(m) + ':' + p2(s);
  }

  function startClock(){
    var el = document.getElementById('clock');
    if (tick) clearInterval(tick);
    tick = setInterval(function(){
      var st = load();                       // re-read: never capture the deadline
      if (!st || st.state !== 'running'){ clearInterval(tick); return; }
      var left = st.deadline - Date.now();
      el.textContent = fmt(left);
      el.classList.toggle('low', left < 10*60000);
      if (left <= 0){ clearInterval(tick); finish(true); }
    }, 250);
  }

  function statusOf(i){
    if (S.mark[i]) return (S.ans[i]!==null && S.ans[i]!=='') ? 'amk' : 'mk';
    if (S.ans[i]!==null && S.ans[i]!=='') return 'ans';
    return S.seen[i] ? 'na' : 'nv';
  }

  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  function render(){
    S.seen[cur] = true; save(S);
    var q = Q[cur];
    document.getElementById('qno').textContent = 'Question ' + (cur+1) + ' of ' + Q.length;
    document.getElementById('qsub').textContent = q.sub;
    document.getElementById('qsec').textContent =
      q.kind === 'mcq' ? 'Section A · multiple choice' : 'Section B · numerical value';
    document.getElementById('qmark').textContent = '+4 / −1';
    document.getElementById('qbody').innerHTML = q.q;
    var box = document.getElementById('qans');
    if (q.kind === 'mcq'){
      box.innerHTML = '<ol class="opts">' + q.opts.map(function(o,k){
        var on = Number(S.ans[cur]) === k+1 ? ' checked' : '';
        return '<li><label><input type="radio" name="opt" value="'+(k+1)+'"'+on+
               '><span class="n">('+(k+1)+')</span><span>'+o+'</span></label></li>';
      }).join('') + '</ol>';
      [].forEach.call(box.querySelectorAll('input'), function(r){
        r.onchange = function(){ S.ans[cur] = Number(r.value); save(S); paint(); };
      });
    } else {
      var v = (S.ans[cur]===null||S.ans[cur]===undefined) ? '' : S.ans[cur];
      box.innerHTML = '<div class="numin"><input id="numv" type="text" inputmode="decimal" ' +
        'autocomplete="off" placeholder="your answer" value="'+esc(v)+'">' +
        '<span class="hint">a number — round as the question asks</span></div>';
      var inp = document.getElementById('numv');
      inp.oninput = function(){
        S.ans[cur] = inp.value.trim() === '' ? null : inp.value.trim(); save(S); paint();
      };
    }
    document.getElementById('markbtn').textContent =
      S.mark[cur] ? 'Unmark & Next' : 'Mark for Review & Next';
    paint();
  }

  function paint(){
    var g = document.getElementById('palette');
    g.innerHTML = SUBS.map(function(s){
      var items = '';
      for (var i=0;i<Q.length;i++) if (Q[i].sub === s)
        items += '<button data-i="'+i+'" data-s="'+statusOf(i)+'"'+
                 (i===cur?' class="cur"':'')+'>'+(i+1)+'</button>';
      return '<div class="subt">'+s+'</div><div class="grid">'+items+'</div>';
    }).join('');
    [].forEach.call(g.querySelectorAll('button'), function(b){
      b.onclick = function(){ cur = Number(b.dataset.i); render(); };
    });
    var n = S.ans.filter(function(a){ return a!==null && a!==''; }).length;
    document.getElementById('pcount').textContent = n + ' of ' + Q.length + ' answered';
  }

  function go(d){ var n = cur + d; if (n>=0 && n<Q.length){ cur = n; render(); } }

  function finish(auto){
    var st = load() || S;
    if (st.state === 'done'){ showResult(st); return; }
    st.state = 'done'; st.ended = Date.now(); st.auto = !!auto;
    save(st); S = st;
    if (tick) clearInterval(tick);
    showResult(st);
  }

  function showResult(st){
    gate.hidden = true; exam.hidden = true; result.hidden = false;
    // the clock and the Submit button have nothing left to do once the paper
    // is marked, and leaving a live-looking clock on a finished paper is
    // simply misleading
    document.getElementById('clock').hidden = true;
    document.getElementById('submitbtn').hidden = true;
    document.getElementById('pcount').hidden = true;
    var r = graded(st), pe = percentile(r.total), sp = spread(pe.p);
    var lo = Math.max(0, pe.p - sp).toFixed(pe.p>=99 ? 3 : 2),
        hi = Math.min(100, pe.p + sp).toFixed(pe.p>=99 ? 3 : 2);
    var att = r.g.filter(function(v){ return v!=='skip'; }).length;
    var acc = att ? Math.round(100*r.g.filter(function(v){return v==='right';}).length/att) : 0;
    var used = st.ended - st.started;
    document.getElementById('scorebox').innerHTML =
      '<div class="box"><div class="lab">Score</div><div class="big">' + r.total +
        ' <span style="font-size:17px;color:var(--muted)">/ 300</span></div>' +
        '<div class="sub">' + att + ' attempted · ' + acc + '% of those right</div></div>' +
      '<div class="box"><div class="lab">Percentile estimate</div><div class="big">' +
        pe.p.toFixed(pe.p>=99 ? 3 : 2) + '</div>' +
        '<div class="sub">roughly ' + lo + ' – ' + hi + '</div></div>' +
      '<div class="box"><div class="lab">All-India rank, about</div><div class="big">' +
        pe.r.toLocaleString('en-IN') + '</div>' +
        '<div class="sub">on a 2025-sized cohort</div></div>' +
      '<div class="box"><div class="lab">Time taken</div><div class="big">' + fmt(used) +
        '</div><div class="sub">of ' + MINUTES + ' minutes' +
        (st.auto ? ' · time ran out' : '') + '</div></div>';

    document.getElementById('bysub').innerHTML =
      '<table class="bp"><tr><th>Subject</th><th>Right</th><th>Wrong</th>' +
      '<th>Left</th><th>Marks</th></tr>' +
      SUBS.map(function(s){ var p = r.per[s];
        return '<tr><td>'+s+'</td><td>'+p.c+'</td><td>'+p.w+'</td><td>'+p.s+
               '</td><td><b>'+p.m+'</b> / 100</td></tr>'; }).join('') + '</table>';

    document.getElementById('review').innerHTML = Q.map(function(q,i){
      var v = r.g[i], a = st.ans[i];
      var head = '<div class="qhead"><span class="qno">Q'+(i+1)+'</span>' +
        '<span class="chip">'+q.sub+'</span><span class="chip">'+esc(q.ch)+'</span>' +
        '<span class="chip">'+(q.kind==='mcq'?'Section A':'Section B')+'</span>' +
        '<span class="verdict">'+(v==='right'?'correct ✓':v==='wrong'?'wrong ✗':'not attempted')+
        '</span></div>';
      var body = '<div class="qbody">'+q.q+'</div>' +
        (q.src ? '<p class="src">'+esc(q.src)+'</p>' : '');
      var ansblock;
      if (q.kind === 'mcq'){
        ansblock = '<ol class="opts">' + q.opts.map(function(o,k){
          var cls = (k+1 === q.ans) ? ' ok' : (Number(a) === k+1 ? ' no' : '');
          return '<li><div class="o'+cls+'"><span class="n">('+(k+1)+')</span><span>'+o+'</span></div></li>';
        }).join('') + '</ol>' +
        '<p class="ansline">Answer: (' + q.ans + ')' +
          (a ? ' · you chose (' + a + ')' : ' · you left this blank') + '</p>';
      } else {
        ansblock = '<p class="ansline">Answer: ' + q.ans +
          (q.tol ? ' (within ±' + q.tol + ')' : '') +
          ((a!==null && a!=='') ? ' · you wrote ' + esc(a) : ' · you left this blank') + '</p>';
      }
      var sol = '<div class="sol"><b class="t">Solution</b><div>'+q.sol+'</div></div>';
      var trap = q.trap ? '<p class="trap"><b>Trap.</b> '+q.trap+'</p>' : '';
      return '<div class="q '+v+'">'+head+body+ansblock+sol+trap+'</div>';
    }).join('');
    window.scrollTo(0,0);
  }

  // ---- wiring ----------------------------------------------------------
  document.getElementById('startbtn').onclick = start;
  document.getElementById('prevbtn').onclick = function(){ go(-1); };
  document.getElementById('savebtn').onclick = function(){ go(1); };
  document.getElementById('clearbtn').onclick = function(){
    S.ans[cur] = null; save(S); render(); };
  document.getElementById('markbtn').onclick = function(){
    S.mark[cur] = !S.mark[cur]; save(S); go(1); if (cur===Q.length-1) render(); };
  document.getElementById('submitbtn').onclick = function(){
    var blank = S.ans.filter(function(a){ return a===null||a===''; }).length;
    var msg = blank ? ('You have left ' + blank + ' question' + (blank>1?'s':'') +
                       ' unanswered. Submit anyway?')
                    : 'Submit the paper?';
    if (window.confirm(msg)) finish(false);
  };
  document.getElementById('againbtn').onclick = function(){
    if (window.confirm('Clear this attempt and start again? Your answers will be lost.')){
      try { localStorage.removeItem(KEY); } catch(e){}
      location.reload();
    }
  };

  // The attempt is finalised in the LOAD path, not on teardown: beforeunload and
  // pagehide are unreliable, while the next load always runs.  So leaving the
  // page mid-paper and coming back submits what was there, as the real exam
  // would.
  if (S && S.state === 'running'){
    if (Date.now() >= S.deadline){ finish(true); }
    else {
      var resume = window.confirm(
        'You left this paper without submitting. The clock kept running.\n\n' +
        'OK to carry on with the time that is left, or Cancel to submit it now.');
      if (resume){ gate.hidden = true; exam.hidden = false; cur = 0; render(); startClock(); }
      else { finish(false); }
    }
  } else if (S && S.state === 'done'){
    showResult(S);
  }
})();
"""

