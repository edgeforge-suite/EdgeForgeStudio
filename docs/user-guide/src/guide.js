// EdgeForge Guide prototype (Phase 0.1.1): enhances the static Lab 1 page in place.
// No network, no tracking. Values and notes stay in this browser (localStorage), or only in memory when storage is blocked.
(function () {
  'use strict';
  var doc = document, root = doc.documentElement;
  root.classList.add('js');
  if (!doc.getElementById('guide-config')) return;
  var cfg = JSON.parse(doc.getElementById('guide-config').textContent);
  var STORE_KEY = 'edgeforge-studio-guide:' + cfg.lab, NSTEPS = cfg.titles.length;
  // a fresh expression for every use: a shared global one keeps its position between calls.
  // Phase 0.1.1: the pattern comes from the build (labcheck.TOKEN), so the page accepts exactly the names the checks accept.
  function tokens() { return new RegExp(cfg.token, 'g'); }
  var $$ = function (sel, el) { return Array.prototype.slice.call((el || doc).querySelectorAll(sel)); };

  // ---- announcements for screen readers (one polite region)
  var live = doc.getElementById('announce');
  function announce(msg) { live.textContent = ''; setTimeout(function () { live.textContent = msg; }, 60); }

  // ---- setup definitions
  var SETUP = {}, LABEL = {}, NOUN = {};
  cfg.setup.forEach(function (s) { SETUP[s.key] = s; LABEL[s.key] = s.label; NOUN[s.key] = s.noun; });
  function isPath(key) { return cfg.derived.hasOwnProperty(key) || (SETUP[key] && SETUP[key].kind === 'path'); }

  function validate(key, raw) {
    var s = SETUP[key], v = String(raw == null ? '' : raw);
    if (s.kind === 'choice') return s.options.some(function (o) { return o[0] === v; }) ? { ok: true, v: v } : { ok: false, msg: 'Choose one of the options.' };
    if (/[\u0000-\u001f\u007f]/.test(v)) return { ok: false, msg: 'Remove line breaks and control characters.' };
    v = v.trim();
    if (v === '') return { ok: true, v: '' };
    if (s.kind === 'port') {
      if (!/^\d{1,5}$/.test(v) || +v < 1024 || +v > 65535) return { ok: false, msg: 'Use a port number from 1024 to 65535.' };
      return { ok: true, v: String(+v) };
    }
    if (s.kind === 'folder') {
      return v !== '.' && v !== '..' && !/[\\/]/.test(v) && v.length <= 255
        ? {ok:true,v:v} : {ok:false,msg:'Paste one folder name, without a slash.'};
    }
    if (!(v.startsWith('/') || v.startsWith('~/') || v.startsWith('$HOME/')))
      return {ok:false,msg:'Use a full path beginning with / or ~/.'};
    if (v.length > 300) return { ok: false, msg: 'This path is too long.' };
    if (v.startsWith('/')) v = v.replace(/\/+$/, '') || '/';
    else if (v !== '~/' && v !== '$HOME/') v = v.replace(/\/+$/, '');
    return { ok: true, v: v };
  }

  // ---- storage: may throw (opened from disk, private window, blocked site data). ?storage=off simulates that.
  var forcedOff = /[?&]storage=off(&|$)/.test(location.search);
  var store = null;
  if (!forcedOff) {
    try { var ls = window.localStorage; ls.setItem(STORE_KEY + ':probe', '1'); ls.removeItem(STORE_KEY + ':probe'); store = ls; } catch (e) { store = null; }
  }
  var saved = null;
  if (store) { try { saved = JSON.parse(store.getItem(STORE_KEY) || 'null'); } catch (e) { saved = null; } }
  if (!saved || saved.v !== 2) saved = null;

  // A second project can reuse the checkout location. State folders and ports belong to one session.
  let previousWorkdir;
  if (store && cfg.lab === 'lab-2' && !saved) {
    try { previousWorkdir = JSON.parse(store.getItem('edgeforge-studio-guide:lab-1'))?.values?.WORKDIR; } catch { /* Start with the default. */ }
  }
  var state = { values: {}, marks: {} };
  cfg.setup.forEach(function (s) {
    var want = saved && saved.values && saved.values.hasOwnProperty(s.key) ? saved.values[s.key] : s['default'];
    if (s.key === 'WORKDIR' && previousWorkdir) want = previousWorkdir;
    var r = validate(s.key, want);
    state.values[s.key] = r.ok ? r.v : validate(s.key, s['default']).v;
  });
  if (saved && saved.marks) Object.keys(saved.marks).forEach(function (n) { if (saved.marks[n] === true && +n >= 1 && +n <= NSTEPS) state.marks[n] = true; });

  function persist() {
    if (!store) return;
    try { store.setItem(STORE_KEY, JSON.stringify({ v: 2, values: state.values, marks: state.marks })); }
    catch (e) { store = null; showStore(); announce('Saving stopped working. Your values stay on this page until you close it.'); }
  }
  var storeEl = doc.getElementById('store-status');
  function showStore() {
    if (store) {
      storeEl.className = 'store';
      storeEl.textContent = 'Your values and notes are kept in this browser only. Reset clears them.';
    } else {
      storeEl.className = 'store blocked';
      storeEl.textContent = 'This browser blocked saving for this page, which can happen when a page is opened from disk. ' +
        'Everything still works, but your values and notes will be gone when you close the page.' + (forcedOff ? ' (Simulated with ?storage=off.)' : '');
    }
  }

  // ---- values and commands
  function resolve(key, seen) {
    if (cfg.derived.hasOwnProperty(key)) {
      var missing = false, out = cfg.derived[key].replace(tokens(), function (_, k) { var v = resolve(k); if (!v) missing = true; return v; });
      return missing ? '' : out;
    }
    return state.values[key] || '';
  }
  function baseKeys(key) {
    if (!cfg.derived.hasOwnProperty(key)) return [key];
    var out = [], m, re = tokens();
    while ((m = re.exec(cfg.derived[key]))) baseKeys(m[1]).forEach(function (b) { if (out.indexOf(b) < 0) out.push(b); });
    return out;
  }
  function shq(v) { return /^[A-Za-z0-9_@%+=:,.\/-]+$/.test(v) ? v : "'" + v.replace(/'/g, "'\\''") + "'"; }

  function pathText(v, shell) {
    if (v.startsWith('~/') || v.startsWith('$HOME/')) {
      var typedHome=v.startsWith('~/'), tail=v.slice(typedHome ? 2 : 6);
      if (!shell) return '~/'+tail;
      var escaped="'"+tail.replace(/'/g,"'\\''")+"'";
      return '"$HOME"/'+(typedHome ? escaped : shq(tail));
    }
    return shell ? shq(v) : v;
  }
  function fillCommand(pre) {
    var tpl = pre.getAttribute('data-tpl'), shell = pre.getAttribute('data-mode') === 'shell';
    var code = pre.querySelector('code'), missing = [], last = 0, m, re = tokens();
    while (code.firstChild) code.removeChild(code.firstChild);
    while ((m = re.exec(tpl))) {
      code.appendChild(doc.createTextNode(tpl.slice(last, m.index)));
      var v = resolve(m[1]), span = doc.createElement('span');
      if (v) { span.className = 'val'; span.textContent = isPath(m[1]) ? pathText(v,shell) : v; }
      else { span.className = 'ph'; span.textContent = m[1]; if (missing.indexOf(m[1]) < 0) missing.push(m[1]); }
      code.appendChild(span);
      last = re.lastIndex;
    }
    code.appendChild(doc.createTextNode(tpl.slice(last)));
    pre.setAttribute('data-missing', missing.join(' '));
    $$('button[data-copy="'+pre.id+'"]').forEach(button=>button.disabled=missing.length>0);
    var note = pre.parentNode.querySelector('.unset-note');
    if (missing.length) {
      if (!note) { note = doc.createElement('p'); note.className = 'unset-note'; pre.parentNode.appendChild(note); }
      var need = [];
      missing.forEach(key => {
        baseKeys(key).forEach(base => {
          if (!state.values[base] && !need.includes(base)) need.push(base);
        });
      });
      note.replaceChildren('Enter ');
      need.forEach((key, index) => {
        if (index) note.append(' and ');
        const field = doc.querySelector('#inline-' + key) || doc.getElementById('setup-' + key);
        const link = doc.createElement('a');
        link.href = '#' + field.id;
        const step = field.closest('[data-step]');
        link.textContent = LABEL[key] + (step ? ' in step ' + step.dataset.step : ' in Your values');
        link.addEventListener('click', () => {
          const disclosure = field.closest('details');
          if (disclosure) disclosure.open = true;
          field.focus();
        });
        note.append(link);
      });
      note.append('.');
    } else if (note) note.parentNode.removeChild(note);
  }
  function fillAll() {
    $$('pre[data-tpl]').forEach(fillCommand);
    $$('span[data-ph]').forEach(function (s) {
      if (s.closest('pre')) return;
      var v = resolve(s.getAttribute('data-ph'));
      s.textContent = v ? pathText(v,false) : s.getAttribute('data-ph');
      s.className = v ? 'ph set' : 'ph';
    });
    $$('[data-bind]').forEach(function(el) {
      if(el===doc.activeElement)return;
      var key=el.dataset.bind, value=state.values[key] || '';
      el.value=key==='APP_PORT' && value ? 'http://127.0.0.1:'+value : value;
    });
    $$('[data-derived]').forEach(function(box) {
      const value=resolve(box.dataset.derived), code=box.querySelector('code');
      code.hidden=!value;code.textContent=value?pathText(value,false):'';
      box.querySelector('button').hidden=!value;
      if(box.querySelector('a'))box.querySelector('a').hidden=!!value;
    });
    var plat = state.values.PLATFORM;
    $$('.plat').forEach(function (p) { p.hidden = p.getAttribute('data-plat') !== plat; });
  }

  // ---- copy: clipboard API, then the older copy command, then select the text for a manual copy
  function copy(btn) {
    var pre = doc.getElementById(btn.getAttribute('data-copy'));
    var text = pre.textContent, missing = pre.getAttribute('data-missing');
    var label = doc.getElementById(pre.id + '-label').textContent;
    var warn = missing ? ' It still contains ' + missing.split(' ').join(', ') + '; set it in Setup first.' : '';
    function done() {
      btn.textContent = 'Copied'; btn.classList.add('done');
      announce('Copied the ' + label + ' command.' + warn);
      setTimeout(function () { btn.textContent = 'Copy'; btn.classList.remove('done'); }, 2000);
    }
    function manual() {
      var visibleValue = btn.closest('.look-value');
      var source = visibleValue ? visibleValue.querySelector('code') : pre.querySelector('code');
      var r = doc.createRange();
      r.selectNodeContents(source);
      var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r);
      var keys = state.values.PLATFORM === 'mac' ? 'Command-C' : 'Ctrl+C';
      btn.textContent = 'Press ' + keys;
      announce('This browser blocked copying. The command is selected: press ' + keys + ' to copy it.' + warn);
      setTimeout(function () { btn.textContent = 'Copy'; }, 4000);
    }
    function legacy() {
      var ta = doc.createElement('textarea'), ok = false;
      ta.value = text; ta.setAttribute('readonly', ''); ta.className = 'sr-only';
      doc.body.appendChild(ta); ta.select();
      try { ok = doc.execCommand('copy'); } catch (e) { ok = false; }
      doc.body.removeChild(ta); btn.focus();
      if (ok) done(); else manual();
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, legacy);
    else legacy();
  }

  // ---- steps, checkpoints and progress
  var steps = $$('.step');
  function stepParts(li) {
    return { n: li.getAttribute('data-step'), seen: li.querySelector('.btn-seen'),
      badge: li.querySelector('.seen-badge'), cleared: li.querySelector('.cleared'),
      title: li.querySelector('h3') };
  }
  function paintStep(li) {
    var p = stepParts(li), on = !!state.marks[p.n];
    li.classList.toggle('is-seen', on);
    p.seen.setAttribute('aria-pressed', on ? 'true' : 'false');
    p.badge.hidden = !on;
    var jump=doc.querySelector('[data-jump="'+p.n+'"]');
    if(jump)jump.classList.toggle('seen',on);
    li.toggleAttribute('data-folded',on && !!doc.querySelector('[data-collapse]:checked'));
  }
  var progText = doc.querySelector('.prog-text'), resume = doc.querySelector('.resume');
  function paintProgress() {
    var n = Object.keys(state.marks).length;
    const progress=doc.querySelector(".lab-context progress");
    if(progress)progress.value=n;
    progText.textContent = 'Your notes: ' + n + ' of ' + NSTEPS + ' steps marked as seen. Not verified: the guide can\'t see your machine.';
    var next = steps.filter(function (li) { return !state.marks[li.getAttribute('data-step')]; })[0];
    resume.hidden = !n || !next;
    if (next) { resume.href = '#' + next.id; resume.textContent = 'Resume at step ' + next.getAttribute('data-step'); }
  }
  function goToStep(li) {
    li.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    li.querySelector('h3').focus({ preventScroll: true });
  }

  steps.forEach(function (li) {
    var p = stepParts(li);
    li.querySelector('.check').hidden = false;
    p.seen.addEventListener('click', function () {
      if (state.marks[p.n]) { delete state.marks[p.n]; announce('Step ' + p.n + ': your note removed.'); }
      else { state.marks[p.n] = true; p.cleared.hidden = true; announce('Step ' + p.n + ' marked as seen. This is your own note, not a verified result.'); }
      persist(); paintStep(li); paintProgress();
    });
    paintStep(li);
  });
  $$('button[data-copy]').forEach(function (b) { b.hidden = false; b.addEventListener('click', function () { copy(b); }); });
  $$('button.goto').forEach(function (b) {
    b.hidden = false;
    b.addEventListener('click', function () {
      var key = b.getAttribute('data-goto');
      const input = doc.getElementById('inline-' + key) || doc.getElementById('setup-' + key);
      const disclosure = input.closest('details');
      if (disclosure) disclosure.open = true;
      input.scrollIntoView({block:'center'});
      input.focus();
      input.select();
      announce('Change ' + LABEL[key] + ' here. Changing it clears your notes on the steps that use it or build on one that does.');
    });
  });
  resume.addEventListener('click', function (e) {
    var li = doc.querySelector(resume.getAttribute('href'));
    if (!li) return;
    e.preventDefault(); goToStep(li);
  });

  // ---- setup form: apply a value on change; clear the notes that relied on the old value.
  // cfg.clears comes from the build: for each Setup value, the steps that use it (via 0) or that need an
  // earlier affected step (via = that step), following each step's declared "needs". A note is the user's own
  // record, never proof, so a change clears it rather than guessing that the run still holds.
  var form = doc.querySelector('form.fields');
  form.hidden = false;
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  function setError(key, msg) {
    var input = doc.getElementById('setup-' + key), err = doc.getElementById('setup-' + key + '-err');
    if (!input || !err) return;
    err.textContent = msg || ''; err.hidden = !msg;
    if (msg) input.setAttribute('aria-invalid', 'true'); else input.removeAttribute('aria-invalid');
  }
  function apply(key, raw) {
    var r = validate(key, raw);
    if (!r.ok) { setError(key, r.msg); announce(LABEL[key] + ': ' + r.msg); return; }
    setError(key, '');
    var input = doc.getElementById('setup-' + key);
    if (input && input.type === 'text') input.value = r.v;
    if (state.values[key] === r.v) return;
    state.values[key] = r.v;
    if(key==='STATE_DIR' && SETUP.WORKSPACE_NAME) {
      state.values.WORKSPACE_NAME='';
      doc.getElementById('setup-WORKSPACE_NAME').value='';
    }
    var cleared = [];
    (cfg.clears[key] || []).forEach(function (hit) {
      var n = String(hit[0]), via = hit[1], li = doc.getElementById('step-' + n);
      if (!li || !state.marks[n]) return;
      var p = stepParts(li);
      delete state.marks[n];
      p.cleared.textContent = 'Your note on this step was cleared because ' + NOUN[key] + ' changed. ' + (via
        ? 'This step builds on step ' + via + ' (' + cfg.titles[via - 1] + '), which relies on that value. Run it again after step ' + via + '.'
        : 'This step uses it. Run it again with the new value.');
      p.cleared.hidden = false;
      cleared.push(n);
      paintStep(li);
    });
    persist(); fillAll(); paintProgress();
    var msg = LABEL[key] + (r.v ? ' set.' : ' cleared.');
    if (cleared.length) msg += ' Cleared your notes on step' + (cleared.length > 1 ? 's ' : ' ') + cleared.join(', ') + ': they used the old value or build on a step that did.';
    announce(msg);
  }
  cfg.setup.forEach(function (s) {
    if (s.kind === 'choice') {
      $$('input[name="setup-' + s.key + '"]').forEach(function (rb) {
        rb.checked = rb.value === state.values[s.key];
        rb.addEventListener('change', function () { if (rb.checked) apply(s.key, rb.value); });
      });
    } else {
      var input = doc.getElementById('setup-' + s.key);
      input.value = state.values[s.key];
      input.addEventListener('change', function () { apply(s.key, input.value); });
      input.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); apply(s.key, input.value); } });
    }
  });

  function portFromAddress(raw) {
    if(!raw.trim())return '';
    if(/[\u0000-\u0020\u007f]/.test(raw))return null;
    try {
      const url=new URL(raw);
      if(!['http:','https:'].includes(url.protocol) || !['127.0.0.1','localhost','[::1]'].includes(url.hostname) || url.username || url.password || url.search || url.hash)return null;
      const proxy=/^\/export\/generated-app\/(\d{1,5})\/?$/.exec(url.pathname);
      return proxy ? proxy[1] : (url.pathname==='/' && url.port ? url.port : null);
    } catch {return null;}
  }
  $$('[data-bind]').forEach(function(el) {
    const key=el.dataset.bind, error=doc.getElementById('err-'+key);
    function update() {
      const raw=key==='APP_PORT'?portFromAddress(el.value):el.value;
      const result=raw===null ? {ok:false,msg:'Paste the full local app address, including its port.'} : validate(key,raw);
      el.setAttribute('aria-invalid',String(!result.ok));
      error.textContent=result.ok?'':result.msg;
      if(result.ok)apply(key,result.v);
    }
    el.addEventListener('input',update);
    el.addEventListener('change',update);
    el.addEventListener('keydown',event=>{if(event.key==='Enter'){event.preventDefault();update();}});
  });
  const picker=doc.querySelector('.step-picker select');
  if(picker) {
    const jumps=$$('[data-jump]');
    function track() {
      let active=steps[0];
      for(const step of steps)if(step.getBoundingClientRect().top <= 170)active=step;
      picker.value=active.dataset.step;
      doc.querySelector('.step-position').textContent='Step '+picker.value+' of '+steps.length+' · '+cfg.titles[Number(picker.value)-1];
      jumps.forEach(a=>{if(a.dataset.jump===picker.value)a.setAttribute('aria-current','step');else a.removeAttribute('aria-current');});
    }
    picker.addEventListener('change',()=>{location.hash='step-'+picker.value;});
    doc.querySelector('[data-collapse]').addEventListener('change',()=>steps.forEach(paintStep));
    window.addEventListener('scroll',track,{passive:true});
    track();
  }
  // ---- reset
  var wrap = doc.querySelector('.reset-wrap'), resetBtn = doc.querySelector('.reset'), confirmBox = doc.querySelector('.reset-confirm');
  wrap.hidden = false;
  function closeConfirm() { confirmBox.hidden = true; resetBtn.hidden = false; resetBtn.focus(); }
  resetBtn.addEventListener('click', function () { resetBtn.hidden = true; confirmBox.hidden = false; doc.querySelector('.reset-yes').focus(); });
  doc.querySelector('.reset-no').addEventListener('click', closeConfirm);
  confirmBox.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeConfirm(); });
  doc.querySelector('.reset-yes').addEventListener('click', function () {
    cfg.setup.forEach(function (s) { state.values[s.key] = validate(s.key, s['default']).v; setError(s.key, ''); });
    state.marks = {};
    if (store) { try { store.removeItem(STORE_KEY); } catch (e) { /* nothing saved */ } }
    cfg.setup.forEach(function (s) {
      if (s.kind === 'choice') $$('input[name="setup-' + s.key + '"]').forEach(function (rb) { rb.checked = rb.value === state.values[s.key]; });
      else doc.getElementById('setup-' + s.key).value = state.values[s.key];
    });
    steps.forEach(function (li) { stepParts(li).cleared.hidden = true; paintStep(li); });
    fillAll(); paintProgress(); closeConfirm();
    announce('Cleared your values and notes.');
  });

  showStore(); fillAll(); paintProgress();
})();
