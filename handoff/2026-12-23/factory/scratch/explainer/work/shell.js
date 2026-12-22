/* ===== Shell: window.FX, navigation, progress, persistence ===== */
(function () {
  'use strict';
  var CH = __CHAPTER_JSON__;   /* [{id, title}] in order */
  function lsGet(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function lsSet(k, v) { try { localStorage.setItem(k, v); } catch (e) { } }
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function reduced() { try { return window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) { return false; } }

  var active = null;   /* chapter id in view, or null on the cover */
  var inside = {};     /* id -> bool, from the observer */
  var onEnterFns = {}, onLeaveFns = {};

  /* which chapter is calling FX.get / FX.set: its script tag, else the event target, else the chapter in view */
  function callerSection() {
    try {
      var cs = document.currentScript;
      if (cs && cs.closest) { var w = cs.closest('.ch-shell'); if (w) return w.getAttribute('data-ch'); }
    } catch (e) { }
    try {
      var ev = window.event;
      if (ev && ev.target && ev.target.closest) { var w2 = ev.target.closest('.ch-shell'); if (w2) return w2.getAttribute('data-ch'); }
    } catch (e) { }
    return active || 'shared';
  }
  function key(sid, k) { return 'fx.' + sid + '.' + k; }
  function fire(map, id) {
    var list = map[id]; if (!list) return;
    list.slice().forEach(function (fn) { try { fn(); } catch (e) { } });
  }

  var FX = {
    onEnter: function (id, fn) {
      if (typeof fn !== 'function') return;
      (onEnterFns[id] = onEnterFns[id] || []).push(fn);
      if (inside[id]) { setTimeout(function () { try { fn(); } catch (e) { } }, 0); }
    },
    onLeave: function (id, fn) {
      if (typeof fn !== 'function') return;
      (onLeaveFns[id] = onLeaveFns[id] || []).push(fn);
    },
    get: function (k, fallback, sid) {
      var raw = lsGet(key(sid || callerSection(), k));
      if (raw === null) return fallback;
      try { return JSON.parse(raw); } catch (e) { return fallback; }
    },
    set: function (k, v, sid) {
      try { lsSet(key(sid || callerSection(), k), JSON.stringify(v)); } catch (e) { }
    },
    reducedMotion: function () { return reduced(); },
    fmt: function (n, digits) {
      n = Number(n);
      if (!isFinite(n)) return '\u2013';
      var d = (digits === undefined || digits === null) ? 0 : Math.max(0, Math.min(20, digits | 0));
      var s = Math.abs(n).toFixed(d);
      var parts = s.split('.');
      parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ',');
      var neg = (n < 0 && /[1-9]/.test(s)) ? '-' : '';
      return neg + parts.join('.');
    },
    rng: function (seed) {
      var a = (Number(seed) || 0) >>> 0;
      return function () {          /* mulberry32: float in [0, 1) */
        a = (a + 0x6D2B79F5) >>> 0;
        var t = a;
        t = Math.imul(t ^ (t >>> 15), t | 1);
        t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
      };
    }
  };
  Object.freeze(FX);
  window.FX = FX;

  /* ---- understood ticks ---- */
  var DONE_KEY = 'fx.shell.done';
  var done = {};
  try { done = JSON.parse(lsGet(DONE_KEY) || '{}') || {}; } catch (e) { done = {}; }
  function saveDone() { lsSet(DONE_KEY, JSON.stringify(done)); }
  function paintDone() {
    var n = 0;
    CH.forEach(function (c) {
      var on = !!done[c.id]; if (on) n++;
      $$('#fx-toc a[data-ch="' + c.id + '"], .cover-grid a[data-ch="' + c.id + '"]').forEach(function (el) {
        el.classList.toggle('done', on);
        var ck = $('.ck', el); if (ck) ck.textContent = on ? '\u2713' : '';
      });
      $$('.mark-btn[data-ch="' + c.id + '"]').forEach(function (b) {
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
        b.textContent = on ? '\u2713 Marked as understood' : 'Mark as understood';
      });
    });
    var a = $('#fx-done-count'), b = $('#fx-cover-count'), bar = $('#fx-cover-bar');
    if (a) a.textContent = n;
    if (b) b.textContent = n;
    if (bar) bar.style.width = (CH.length ? (100 * n / CH.length) : 0) + '%';
  }
  function toggleDone(id) { if (!id) return; if (done[id]) delete done[id]; else done[id] = true; saveDone(); paintDone(); }

  /* ---- theme ---- */
  var rootEl = document.documentElement;
  function setTheme(t, persist) {
    rootEl.setAttribute('data-theme', t);
    var b = $('#fx-theme'); if (b) b.setAttribute('aria-pressed', t === 'dark' ? 'true' : 'false');
    var ic = $('#fx-theme-ic'); if (ic) ic.innerHTML = t === 'dark' ? '&#9728;' : '&#9790;';
    if (persist) lsSet('fx.shell.theme', t);
  }
  function toggleTheme() { setTheme(rootEl.getAttribute('data-theme') === 'dark' ? 'light' : 'dark', true); }

  /* ---- navigation ---- */
  function wrapOf(id) { return id === 'cover' ? $('#fx-cover') : $('.ch-shell[data-ch="' + id + '"]'); }
  function idxOf(id) { for (var i = 0; i < CH.length; i++) if (CH[i].id === id) return i; return -1; }
  function goto(id, instant) {
    var el = wrapOf(id); if (!el) return;
    try { el.scrollIntoView({ behavior: (reduced() || instant) ? 'auto' : 'smooth', block: 'start' }); } catch (e) { el.scrollIntoView(); }
    try { history.replaceState(null, '', id === 'cover' ? '#fx-cover' : '#' + id); } catch (e) { }
    closeToc();
  }
  function step(dir) {
    var i = active ? idxOf(active) : -1;
    var j = Math.max(-1, i + dir);
    if (j >= CH.length) { var end = $('.the-end'); if (end) end.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'end' }); return; }
    goto(j === -1 ? 'cover' : CH[j].id);
  }
  function openToc() { document.body.classList.add('fx-toc-open'); var m = $('#fx-menu'); if (m) m.setAttribute('aria-expanded', 'true'); }
  function closeToc() { document.body.classList.remove('fx-toc-open'); var m = $('#fx-menu'); if (m) m.setAttribute('aria-expanded', 'false'); }
  function toggleToc() { if (document.body.classList.contains('fx-toc-open')) closeToc(); else openToc(); }

  /* ---- scroll: progress bar, active chapter ---- */
  var ticking = false;
  function onScroll() { if (ticking) return; ticking = true; requestAnimationFrame(update); }
  function update() {
    ticking = false;
    var h = document.documentElement;
    var max = Math.max(1, h.scrollHeight - window.innerHeight);
    var pct = Math.min(100, Math.max(0, 100 * window.pageYOffset / max));
    var bar = $('#fx-progress');
    if (bar) { bar.firstElementChild.style.width = pct + '%'; bar.setAttribute('aria-valuenow', String(Math.round(pct))); }
    var line = window.innerHeight * 0.3, cur = null;
    for (var i = 0; i < CH.length; i++) {
      var w = wrapOf(CH[i].id); if (!w) continue;
      if (w.getBoundingClientRect().top <= line) cur = CH[i].id; else break;
    }
    if (cur === active) return;
    active = cur;
    $$('#fx-toc a').forEach(function (a) {
      var on = a.getAttribute('data-ch') === (cur || 'cover');
      a.classList.toggle('is-active', on);
      if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
    });
    var t = $('#fx-title');
    if (t) {
      t.textContent = '';
      var s = document.createElement('strong');
      if (cur) { var k = idxOf(cur); s.textContent = 'Chapter ' + (k + 1) + ' of ' + CH.length; t.appendChild(s); t.appendChild(document.createTextNode(' \u00b7 ' + CH[k].title)); }
      else { s.textContent = 'The Factory'; t.appendChild(s); }
    }
    if (cur) lsSet('fx.shell.last', cur);
    try {
      var ta = $('#fx-toc a.is-active'), box = $('#fx-toc');
      if (ta && box) { var r = ta.getBoundingClientRect(), rb = box.getBoundingClientRect(); if (r.top < rb.top || r.bottom > rb.bottom) box.scrollTop += (r.top - rb.top) - rb.height / 3; }
    } catch (e) { }
  }

  /* ---- chapter enter/leave ---- */
  function observe() {
    if (!('IntersectionObserver' in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        var id = en.target.id;
        if (en.isIntersecting && !inside[id]) { inside[id] = true; fire(onEnterFns, id); }
        else if (!en.isIntersecting && inside[id]) { inside[id] = false; fire(onLeaveFns, id); }
      });
    }, { threshold: 0 });
    $$('section.chapter').forEach(function (s) { io.observe(s); });
  }

  /* ---- step-reveal enhancement (all steps visible without JS and in print) ---- */
  function stepReveal() {
    $$('ol.step-reveal').forEach(function (ol) {
      try {
        var steps = $$('li.step', ol).filter(function (s) { return s.parentNode === ol; });
        if (steps.length < 2 || ol.classList.contains('js-sr')) return;
        ol.classList.add('js-sr');
        var shown = 1;
        steps.forEach(function (s, i) { if (i > 0) s.classList.add('step-hidden'); });
        var ctl = document.createElement('div'); ctl.className = 'sr-ctl';
        var nb = document.createElement('button'); nb.type = 'button'; nb.className = 'fx-btn fx-btn-main';
        var ab = document.createElement('button'); ab.type = 'button'; ab.className = 'fx-btn'; ab.textContent = 'Show all';
        var ct = document.createElement('span'); ct.className = 'count'; ct.setAttribute('aria-live', 'polite');
        var paint = function () {
          ct.textContent = 'Step ' + shown + ' of ' + steps.length;
          nb.textContent = shown >= steps.length ? 'Start over' : 'Next step';
          ab.hidden = shown >= steps.length;
        };
        nb.addEventListener('click', function () {
          if (shown >= steps.length) { shown = 1; steps.forEach(function (s, i) { s.classList.toggle('step-hidden', i > 0); s.classList.remove('step-new'); }); }
          else { var s = steps[shown]; s.classList.remove('step-hidden'); s.classList.add('step-new'); shown++; }
          paint();
        });
        ab.addEventListener('click', function () { steps.forEach(function (s) { s.classList.remove('step-hidden'); }); shown = steps.length; paint(); });
        ctl.appendChild(nb); ctl.appendChild(ab); ctl.appendChild(ct);
        ol.parentNode.insertBefore(ctl, ol.nextSibling);
        paint();
      } catch (e) { }
    });
  }

  /* ---- key terms link to the glossary entry when one exists ---- */
  function keyTerms() {
    $$('.key-term').forEach(function (k) {
      try {
        var term = k.getAttribute('data-term') || '';
        var target = term ? document.getElementById('ch18-t-' + term) : null;
        if (!target) return;
        k.setAttribute('tabindex', '0');
        k.setAttribute('title', 'Key term. Press Enter to open it in the glossary.');
        var go = function () {
          var p = target.parentNode;
          while (p && p !== document.body) { if (p.tagName === 'DETAILS') p.open = true; p = p.parentNode; }
          target.scrollIntoView({ behavior: reduced() ? 'auto' : 'smooth', block: 'center' });
        };
        k.addEventListener('click', go);
        k.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); go(); } });
      } catch (e) { }
    });
  }

  /* ---- keyboard ---- */
  function typing(t) {
    if (!t || !t.tagName) return false;
    var n = t.tagName;
    return n === 'INPUT' || n === 'TEXTAREA' || n === 'SELECT' || t.isContentEditable;
  }
  function outsideChapters(t) {
    if (!t || t === document.body || t === document.documentElement || t === document) return true;
    return !(t.closest && t.closest('.chapter'));
  }
  document.addEventListener('keydown', function (e) {
    if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target;
    if (typing(t)) return;
    var k = e.key;
    if (k === 'Escape') { closeToc(); }
    else if (k === 'j') { e.preventDefault(); step(1); }
    else if (k === 'k') { e.preventDefault(); step(-1); }
    else if ((k === 'ArrowRight' || k === 'ArrowLeft') && outsideChapters(t)) { e.preventDefault(); step(k === 'ArrowRight' ? 1 : -1); }
    else if (k === 't') { toggleTheme(); }
    else if (k === 'c') { toggleToc(); }
    else if (k === 'm') { if (active) toggleDone(active); }
  });

  /* ---- boot ---- */
  function boot() {
    setTheme(rootEl.getAttribute('data-theme') || 'light', false);
    paintDone();
    $$('.mark-btn').forEach(function (b) { b.addEventListener('click', function () { toggleDone(b.getAttribute('data-ch')); }); });
    $$('#fx-toc a, .cover-grid a, #fx-start').forEach(function (a) {
      a.addEventListener('click', function (e) {
        var id = a.getAttribute('data-ch') || (a.getAttribute('href') || '').replace('#', '');
        if (id === 'fx-cover') id = 'cover';
        if (id === 'cover' || idxOf(id) >= 0) { e.preventDefault(); goto(id); }
      });
    });
    $$('.go-prev, .go-next').forEach(function (b) { b.addEventListener('click', function () { goto(b.getAttribute('data-to')); }); });
    var m = $('#fx-menu'); if (m) m.addEventListener('click', toggleToc);
    var sc = $('#fx-scrim'); if (sc) sc.addEventListener('click', closeToc);
    $('#fx-prev').addEventListener('click', function () { step(-1); });
    $('#fx-next').addEventListener('click', function () { step(1); });
    $('#fx-theme').addEventListener('click', toggleTheme);
    $('#fx-top').addEventListener('click', function () { goto('cover'); });
    $('#fx-reset').addEventListener('click', function () {
      done = {}; saveDone(); paintDone();
      try { var rm = [], i, kk; for (i = 0; i < localStorage.length; i++) { kk = localStorage.key(i); if (kk && kk.indexOf('fx.') === 0) rm.push(kk); } rm.forEach(function (x) { localStorage.removeItem(x); }); } catch (e) { }
      var dark = false; try { dark = window.matchMedia('(prefers-color-scheme: dark)').matches; } catch (e) { }
      setTheme(dark ? 'dark' : 'light', false);
      var rs0 = $('#fx-resume'); if (rs0) rs0.hidden = true;
    });
    var last = lsGet('fx.shell.last'), rs = $('#fx-resume');
    if (last && idxOf(last) > 0 && rs) {
      rs.hidden = false; rs.textContent = 'Continue at chapter ' + (idxOf(last) + 1);
      rs.addEventListener('click', function (e) { e.preventDefault(); goto(last); });
    }
    stepReveal(); keyTerms(); observe();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    window.addEventListener('beforeprint', function () { $$('details.deep-dive').forEach(function (d) { d.setAttribute('data-was-open', d.open ? '1' : '0'); d.open = true; }); });
    window.addEventListener('afterprint', function () { $$('details.deep-dive').forEach(function (d) { if (d.getAttribute('data-was-open') === '0') d.open = false; d.removeAttribute('data-was-open'); }); });
    var h = (location.hash || '').replace('#', '');
    if (h && idxOf(h) >= 0) { setTimeout(function () { goto(h, true); }, 50); }
    update();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
}());
