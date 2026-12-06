#!/usr/bin/env python3
"""The shared slide-deck shell for the three revision decks.

One stylesheet and one navigation script, so the three decks cannot drift apart.
Following the house rules used by the other decks in this project:

* **no CDN and no maths library** -- the CSS is hand-built, so the pages work
  offline and under a strict content policy;
* **light palette only** -- the figures are drawn in fixed print colours, so a
  dark theme would strand them;
* each deck binds the script to its own localStorage key, because two decks on
  one origin sharing a key bleed their mark-done state and remembered slide into
  each other.
"""

CSS = r"""
:root{
  --ink:#14181d; --muted:#5d6672; --rule:#d7dde5; --paper:#ffffff;
  --wash:#f3f6fa; --wash2:#eef2f7;
  --hi:#8c2f16; --hi-bg:#fbeae3; --md:#8a6a12; --md-bg:#faf3dc;
  --lo:#4a5563; --lo-bg:#eef1f5;
  --ex:#31506e; --ex-bg:#f2f6fa; --pyq:#5a3a86; --pyq-bg:#f5f1fb;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{background:var(--wash);color:var(--ink);
  font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  -webkit-text-size-adjust:100%}
a{color:var(--hi)}
.bar{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.96);
  border-bottom:1px solid var(--rule);backdrop-filter:saturate(1.6) blur(6px)}
.bar-in{max-width:960px;margin:0 auto;padding:8px 16px;display:flex;gap:8px;
  align-items:center;flex-wrap:wrap}
#jump{max-width:340px;flex:1 1 200px;min-width:150px;overflow:hidden;
  text-overflow:ellipsis}
.brand{font-weight:700;letter-spacing:.2px;margin-right:auto;white-space:nowrap}
.brand small{font-weight:400;color:var(--muted);margin-left:8px}
button,select{font:inherit;color:inherit;background:#fff;border:1px solid var(--rule);
  border-radius:7px;padding:5px 11px;cursor:pointer}
button:hover,select:hover{border-color:#aab4c2}
button:disabled{opacity:.42;cursor:default}
.count{color:var(--muted);font-variant-numeric:tabular-nums;font-size:14px}
.prog{height:3px;background:var(--rule)}
.prog>i{display:block;height:100%;background:var(--hi);width:0;transition:width .18s}
main{max-width:960px;margin:0 auto;padding:18px 16px 80px;overflow-x:hidden}
.slide{display:none;scroll-margin-top:96px;background:var(--paper);border:1px solid var(--rule);
  border-radius:12px;padding:20px 22px 22px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.slide.on{display:block;animation:in .18s ease-out}
@keyframes in{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}
.crumb{display:flex;gap:9px;align-items:center;flex-wrap:wrap;
  color:var(--muted);font-size:13px;margin-bottom:3px}
.band{font-size:11px;font-weight:700;letter-spacing:.06em;padding:2px 8px;border-radius:999px;border:1px solid}
.band.HIGH{color:var(--hi);background:var(--hi-bg);border-color:var(--hi)}
.band.MEDIUM{color:var(--md);background:var(--md-bg);border-color:var(--md)}
.band.LOW{color:var(--lo);background:var(--lo-bg);border-color:var(--lo)}
h1.ch{font-size:15px;margin:0 0 2px;font-weight:700;color:var(--muted)}
.fx{font-family:"DejaVu Sans Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
  font-size:17px;line-height:1.5;background:var(--wash2);border:1px solid var(--rule);
  border-left:3px solid var(--hi);border-radius:8px;padding:11px 13px;margin:2px 0 12px;
  overflow-wrap:anywhere}
.slide.card h1.ch{color:var(--hi);letter-spacing:.09em;font-size:11.5px}
h2.title{font-size:23px;line-height:1.25;margin:2px 0 10px;letter-spacing:-.01em;
  overflow-wrap:break-word}
.body{font-size:16.5px;line-height:1.62;overflow-wrap:break-word}
.body i{font-style:italic}
figure{margin:16px 0 6px;text-align:center}
svg.fig{max-width:100%;height:auto;width:min(100%,620px)}
figcaption{color:var(--muted);font-size:13.5px;line-height:1.45;margin-top:6px;
  max-width:640px;margin-inline:auto;text-align:center}
.sec{margin-top:18px;border-top:1px solid var(--rule);padding-top:12px}
.sec>h3{margin:0 0 8px;font-size:12px;letter-spacing:.08em;text-transform:uppercase;
  color:var(--muted);font-weight:700}
/* a long monospace formula cannot break, so without its own scroller the
   table forces the whole page wider than a phone screen */
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch}
table.f{width:100%;border-collapse:collapse;font-size:14.5px}
table.f td{padding:5px 7px;vertical-align:top;border-bottom:1px solid var(--rule)}
table.f tr:last-child td{border-bottom:0}
table.f td.n{width:36%;color:var(--ink);background:var(--wash2)}
table.f td.v{font-family:"DejaVu Sans Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
  font-size:13.6px;overflow-wrap:anywhere}
table.f tr.hit td.n{font-weight:700;box-shadow:inset 3px 0 0 var(--hi)}
.box{border-radius:9px;padding:11px 13px;margin-top:10px;border:1px solid var(--rule)}
.box>.lbl{font-weight:700;font-size:14px;margin:0;
  text-transform:uppercase;letter-spacing:.06em}
.ex{background:var(--ex-bg);border-left:3px solid var(--ex)}
.ex>.lbl{color:var(--ex)}
.pyq{background:var(--pyq-bg);border-left:3px solid var(--pyq)}
.pyq>.lbl{color:var(--pyq)}
.q{margin:9px 0 0;font-size:15.6px;overflow-wrap:break-word}
.src{color:var(--muted);font-size:12.5px;margin-top:3px;font-style:italic}
ol.opts{margin:8px 0 0;padding-left:0;list-style:none;counter-reset:opt}
ol.opts li{counter-increment:opt;position:relative;padding-left:32px;
  margin-top:4px;font-size:15.2px;overflow-wrap:break-word}
ol.opts li::before{content:"(" counter(opt) ")";position:absolute;left:0;
  color:var(--muted);font-weight:700;font-size:14px}
ol.opts li.right{font-weight:700}
ol.opts li.right::after{content:" \2713";color:#2e7d52}
.work{margin:8px 0 0;font-size:15px}
.ans{margin-top:7px;font-weight:700}
.why{margin-top:7px;font-size:14.6px;color:#333b46}
.tags{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.tag{font-size:11.5px;color:var(--muted);border:1px solid var(--rule);
  border-radius:999px;padding:2px 9px;background:#fff}
.done .title::after{content:" \2713";color:#2e7d52}
.nav{max-width:960px;margin:14px auto 0;padding:0 16px;display:flex;gap:10px;align-items:center}
.nav .sp{margin-left:auto}
kbd{font:600 11.5px/1 ui-monospace,Menlo,Consolas,monospace;border:1px solid var(--rule);
  border-bottom-width:2px;border-radius:4px;padding:2px 5px;background:#fff;color:var(--muted)}
.help{max-width:960px;margin:14px auto 0;padding:0 16px;color:var(--muted);font-size:13px}
@media (max-width:640px){
  main{padding:12px 10px 70px} .slide{padding:15px 14px 18px;border-radius:10px}
  h2.title{font-size:20px} .body{font-size:16px} .fx{font-size:15px;padding:9px 10px}
  table.f td.n{width:44%} .bar-in{padding:7px 10px}
}
@media print{
  .bar,.nav,.help,.prog{display:none!important}
  body{background:#fff} main{max-width:none;padding:0}
  .slide{display:block!important;break-inside:avoid;page-break-inside:avoid;
    border:0;border-top:1px solid var(--rule);border-radius:0;box-shadow:none;
    padding:14px 0;animation:none}
  .box{break-inside:avoid}
}
"""

def js(key):
    return r"""
(function(){
  var KEY = "%s";
  var slides = [].slice.call(document.querySelectorAll('.slide'));
  var n = slides.length, cur = 0;
  var fill = document.querySelector('.prog>i');
  var count = document.getElementById('count');
  var jump = document.getElementById('jump');
  var prev = [].slice.call(document.querySelectorAll('[data-prev]'));
  var next = [].slice.call(document.querySelectorAll('[data-next]'));
  var doneBtn = document.getElementById('donebtn');

  function store(o){ try{ localStorage.setItem(KEY, JSON.stringify(o)); }catch(e){} }
  function load(){ try{ return JSON.parse(localStorage.getItem(KEY)) || {}; }catch(e){ return {}; } }
  var state = load();
  state.done = state.done || {};

  function show(i, push){
    i = Math.max(0, Math.min(n-1, i));
    slides[cur].classList.remove('on');
    cur = i;
    var s = slides[cur];
    s.classList.add('on');
    s.classList.toggle('done', !!state.done[s.id]);
    fill.style.width = ((cur+1)/n*100) + '%%';
    count.textContent = (cur+1) + ' / ' + n;
    if (jump) jump.value = s.dataset.ch;
    prev.forEach(function(b){ b.disabled = cur===0; });
    next.forEach(function(b){ b.disabled = cur===n-1; });
    doneBtn.textContent = state.done[s.id] ? 'Done ✓' : 'Mark done';
    state.at = cur; store(state);
    if (push !== false && location.hash !== '#'+s.id) history.replaceState(null,'','#'+s.id);
    // the browser performs its own scroll to the fragment after this runs, so
    // ours has to come one frame later or the sticky bar hides the heading
    requestAnimationFrame(function(){ window.scrollTo(0,0); });
  }
  function byId(id){ for (var i=0;i<n;i++) if (slides[i].id===id) return i; return -1; }

  prev.forEach(function(b){ b.onclick = function(){ show(cur-1); }; });
  next.forEach(function(b){ b.onclick = function(){ show(cur+1); }; });
  doneBtn.onclick = function(){
    var id = slides[cur].id;
    state.done[id] = !state.done[id];
    show(cur);
  };
  if (jump) jump.onchange = function(){
    for (var i=0;i<n;i++) if (slides[i].dataset.ch === jump.value){ show(i); return; }
  };
  document.addEventListener('keydown', function(e){
    if (/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)) return;
    var k = e.key;
    if (k==='ArrowRight'||k===' '||k==='PageDown'){ e.preventDefault(); show(cur+1); }
    else if (k==='ArrowLeft'||k==='PageUp'){ e.preventDefault(); show(cur-1); }
    else if (k==='Home'){ e.preventDefault(); show(0); }
    else if (k==='End'){ e.preventDefault(); show(n-1); }
    else if (k==='d'||k==='D'){ doneBtn.click(); }
    else if (k==='s'||k==='S'){
      var b = slides[cur].querySelector('.box.pyq') || slides[cur].querySelector('.box');
      if (b) b.scrollIntoView({block:'start'});
    }
  });
  var x0=null, y0=null;
  document.addEventListener('touchstart', function(e){
    x0 = e.changedTouches[0].clientX; y0 = e.changedTouches[0].clientY; }, {passive:true});
  document.addEventListener('touchend', function(e){
    if (x0===null) return;
    var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
    if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy)*1.6) show(cur + (dx<0?1:-1));
    x0 = null;
  }, {passive:true});
  window.addEventListener('hashchange', function(){
    var i = byId(location.hash.slice(1));
    if (i >= 0 && i !== cur) show(i, false);
  });

  var start = 0;
  var fromHash = byId(location.hash.slice(1));
  if (fromHash >= 0) start = fromHash;
  else if (typeof state.at === 'number') start = state.at;
  slides[0].classList.add('on');
  show(start);
})();
""" % key
