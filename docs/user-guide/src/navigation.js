(() => {
  'use strict';
  const panels = [...document.querySelectorAll('[data-page]')];
  const entries = JSON.parse(document.getElementById('search-index').textContent);
  const form = document.querySelector('#search-form');
  const input = form.querySelector('input');
  const status = document.querySelector('#guide-status');
  function search() {
    const target = document.querySelector('#results');
    if (!target) return;
    const words = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    target.replaceChildren();
    const matches = words.length ? entries.filter(item => words.every(word => item.text.toLowerCase().includes(word))) : [];
    for (const item of matches) {
      const li = document.createElement('li');
      const a = document.createElement('a');
      a.href = item.href;
      a.textContent = item.label;
      li.append(a);
      target.append(li);
    }
    status.textContent = words.length ? matches.length + ' search results.' : 'Enter a word to search.';
    document.querySelector('#result-count').textContent = status.textContent;
  }
  function show() {
    if (!panels.length) return;
    const hash = location.hash.slice(1) || 'home';
    if (hash === 'main') return;
    const element = document.getElementById(hash);
    const panel = element?.closest('[data-page]') || panels[0];
    for (const p of panels) p.hidden = p !== panel;
    document.title = panel.querySelector('h1').textContent + ' · EdgeForge Studio Guide';
    if (panel.id === 'search') {
      input.value = new URLSearchParams(location.search).get('q') || '';
      search();
    }
    if (element?.matches('details')) {
      element.open = true;
      element.querySelector('summary').focus();
      element.scrollIntoView({block:'center'});
    } else if (location.hash) {
      const h = panel.querySelector('h1');
      h.focus({preventScroll:true});
      window.scrollTo(0,0);
    }
  }
  form.addEventListener('submit', event => {
    event.preventDefault();
    location.href = 'index.html?q=' + encodeURIComponent(input.value) + '#search';
  });
  document.addEventListener('click', event => {
    const button = event.target.closest('button[data-card]');
    if (button) {
      const card = document.getElementById(button.dataset.card);
      card.open = true;
      if (location.hash === '#' + card.id) card.querySelector('summary').focus();
      else location.hash = card.id;
    }
  });
  for (const btn of document.querySelectorAll('[data-print]')) btn.addEventListener('click', () => window.print());
  let expandedForPrint = [];
  window.addEventListener('beforeprint', () => {
    expandedForPrint = [...document.querySelectorAll('[data-page]:not([hidden]) details:not([open])')];
    expandedForPrint.forEach(card => { card.open = true; });
  });
  window.addEventListener('afterprint', () => {
    expandedForPrint.forEach(card => { card.open = false; });
    expandedForPrint = [];
  });
  window.addEventListener('hashchange',show);
  show();
})();
