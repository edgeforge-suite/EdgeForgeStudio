(() => {
  "use strict";
  const one = (s) => document.querySelector(s);
  const all = (s) => [...document.querySelectorAll(s)];
  const panels = all("[data-page]");
  const entries = JSON.parse(one("#search-index").textContent);
  const query = new URLSearchParams(location.search);
  const status = one("#guide-status");
  const byId = (id) => document.getElementById(id);
  for (const form of all("[data-search-form]")) {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      location.href =
        "index.html?q=" +
        encodeURIComponent(form.elements.q.value.trim()) +
        "#search";
    });
  }
  const navControls = all(".nav-icon");
  function closeMenus() {
    for (const ctl of navControls) {
      ctl.setAttribute("aria-expanded", "false");
      byId(ctl.getAttribute("aria-controls")).hidden = true;
    }
  }
  for (const ctl of navControls)
    ctl.addEventListener("click", () => {
      const open = ctl.getAttribute("aria-expanded") === "true";
      closeMenus();
      if (open) return;
      const target = byId(ctl.getAttribute("aria-controls"));
      ctl.setAttribute("aria-expanded", "true");
      target.hidden = false;
      target.querySelector("input,a").focus();
    });
  function tidy(text) {
    return text
      .replace(/\{\{STATE_DIR\}\}/g, "your state folder")
      .replace(/\{\{[A-Z_]+\}\}/g, "your saved value")
      .replaceAll("**", "")
      .replaceAll(String.fromCharCode(96), "")
      .replace(/\s+/g, " ")
      .trim();
  }
  function search() {
    const text = (query.get("q") || "").trim();
    const target = one("#results");
    for (const form of all("[data-search-form]")) form.elements.q.value = text;
    target.replaceChildren();
    const phrase = text.toLowerCase(),
      matches = phrase
        ? entries.filter((e) => tidy(e.text).toLowerCase().includes(phrase))
        : [];
    one("#result-count").textContent = text
      ? matches.length + " results for “" + text + "”"
      : "Enter a control name or a question.";
    status.textContent = one("#result-count").textContent;
    for (const group of [
      "Lab steps",
      "Screens & controls",
      "Troubleshooting",
    ]) {
      const subset = matches.filter((e) => e.group === group);
      if (!subset.length) continue;
      const section = document.createElement("section"),
        h = document.createElement("h2"),
        ul = document.createElement("ul");
      section.className = "search-group";
      h.textContent = group;
      section.append(h, ul);
      for (const item of subset) {
        const li = document.createElement("li"),
          a = document.createElement("a"),
          p = document.createElement("p"),
          mark = document.createElement("mark");
        const href = new URL(item.href, location.href);
        href.searchParams.set("match", "1");
        a.href = href.href;
        a.textContent = tidy(item.label);
        const str = tidy(item.text),
          start = str.toLowerCase().indexOf(phrase),
          left = Math.max(0, start - 36),
          right = start + phrase.length;
        mark.textContent = str.slice(start, right);
        p.append(
          (left ? "…" : "") + str.slice(left, start),
          mark,
          str.slice(right, right + 110) + (right + 110 < str.length ? "…" : ""),
        );
        li.append(a, p);
        ul.append(li);
      }
      target.append(section);
    }
  }
  const viewer = one("#viewer"),
    pan = one(".viewer-pan");
  let opener = null,
    lastPin = null;
  function hideViewer() {
    viewer.close();
  }
  function zoom(level) {
    pan.dataset.level = String(Math.max(0, Math.min(3, level)));
  }
  function openViewer(button) {
    opener = button;
    const src = button.dataset.zoom;
    const scene = button.closest(".scene");
    pan.replaceChildren();
    const picture = document.createElement("div");
    picture.className = "viewer-picture";
    const img = document.createElement("img");
    img.src = src;
    img.alt =
      scene?.querySelector("img")?.alt || "Studio screenshot at full size";
    picture.append(img);
    if (scene)
      for (const original of scene.querySelectorAll(".pin-box")) {
        const pin = original.cloneNode(true),
          btn = pin.querySelector("button");
        pin.removeAttribute("id");
        btn.removeAttribute("id");
        pin.classList.add("viewer-pin", original.id);
        btn.dataset.returnPin = original.querySelector("button").id;
        picture.append(pin);
      }
    pan.append(picture);
    zoom(1);
    viewer.showModal();
    pan.focus();
  }
  one(".viewer-close").addEventListener("click", hideViewer);
  viewer.addEventListener("close", () => {
    if (opener?.isConnected) opener.focus({ preventScroll: true });
  });
  for (const btn of all("[data-scale]"))
    btn.addEventListener("click", () =>
      zoom(Number(pan.dataset.level) + Number(btn.dataset.scale)),
    );
  viewer.addEventListener("keydown", (e) => {
    if (e.key === "+" || e.key === "=" || e.key === "-") {
      e.preventDefault();
      zoom(Number(pan.dataset.level) + (e.key === "-" ? -1 : 1));
    }
    const offset = {
      ArrowLeft: [-100, 0],
      ArrowRight: [100, 0],
      ArrowUp: [0, -100],
      ArrowDown: [0, 100],
    }[e.key];
    if (offset) {
      e.preventDefault();
      pan.scrollBy(...offset);
    }
  });
  function highlightPin(card) {
    for (const box of all(".overview .pin-box"))
      box.classList.toggle(
        "active",
        box.querySelector("button").dataset.control === card.id,
      );
  }
  function inspect(card, button) {
    lastPin = button;
    const list = card.closest(".control-list");
    for (const other of list.querySelectorAll("details[open]"))
      if (other !== card) other.open = false;
    card.open = true;
    highlightPin(card);
    const row = card.getBoundingClientRect(),
      frame = list.getBoundingClientRect();
    if (
      list.scrollHeight > list.clientHeight &&
      getComputedStyle(list).overflowY === "auto"
    )
      list.scrollTop += row.top - frame.top;
    card.querySelector("summary").focus({ preventScroll: true });
  }
  function back(card) {
    const pin = byId(card.dataset.pin);
    if (getComputedStyle(pin.parentElement).display !== "none") {
      pin.focus();
      return;
    }
    const button = card.closest(".inspect").querySelector("[data-zoom]");
    if (lastPin?.dataset.returnPin) {
      openViewer(button);
      pan.querySelector('[data-return-pin="' + pin.id + '"]').focus();
    } else button.focus();
  }
  document.addEventListener("click", (event) => {
    const el = event.target.closest("button,a");
    if (!el) return;
    if (el.dataset.zoom) {
      openViewer(el);
      return;
    }
    if (el.dataset.control) {
      const card = byId(el.dataset.control);
      if (viewer.open) {
        opener = null;
        hideViewer();
        card.scrollIntoView({ block: "nearest" });
      }
      inspect(card, el);
      return;
    }
    if (el.matches(".back-shot")) {
      back(el.closest("details"));
      return;
    }
    if (el.matches("[data-card]")) {
      const card = byId(el.dataset.card);
      card.open = true;
      if (location.hash === "#" + card.id) card.querySelector("summary").focus();
      else location.hash = card.id;
    }
    if (el.closest("#mobile-menu")) closeMenus();
    if (el.matches("[data-print]")) window.print();
  });
  for (const row of all(".control-list details")) {
    for (const type of ["pointerenter", "focusin"])
      row.addEventListener(type, () => highlightPin(row));
  }
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape" || viewer.open) return;
    const navOpen = navControls.find(
      (c) => c.getAttribute("aria-expanded") === "true",
    );
    if (navOpen) {
      closeMenus();
      navOpen.focus();
      return;
    }
    const card = e.target.closest("[data-pin]");
    if (card) {
      e.preventDefault();
      back(card);
    }
  });
  function show() {
    closeMenus();
    const hash = location.hash.slice(1);
    const target = byId(hash);
    if (!panels.length) {
      if (target?.id.startsWith("fix-")) {
        const block = target.closest(".ifnot");
        block.hidden = false;
        byId("step-" + target.id.split("-")[1])
          .querySelector(".btn-else")
          .setAttribute("aria-expanded", "true");
      }
      return;
    }
    if (hash === "main") return;
    const panel = target?.closest("[data-page]") || panels[0];
    panels.forEach((p) => (p.hidden = p !== panel));
    const h = panel.querySelector("h1");
    document.title =
      h.innerText.replace(/\s+/g, " ").trim() + " · EdgeForge Studio Guide";
    if (panel.id === "search") search();
    const from = /^(lab-[12])-step-(\d{1,2})$/.exec(query.get("from") || "");
    let rtn = panel.querySelector(".lab-return");
    if (from && panel.id !== "home" && panel.id !== "search") {
      if (!rtn) {
        rtn = document.createElement("a");
        rtn.className = "lab-return";
        panel.prepend(rtn);
      }
      rtn.href = from[1] + ".html#step-" + from[2];
      rtn.textContent =
        "← Back to Lab " + from[1].slice(-1) + " · Step " + from[2];
      rtn.hidden = false;
    }
    if (target?.matches("details")) {
      target.open = true;
      target.querySelector("summary").focus();
      if (target.dataset.pin) highlightPin(target);
      else target.scrollIntoView({block: "center"});
    } else if (hash) {
      h.focus({ preventScroll: true });
      window.scrollTo({ top: 0, behavior: "instant" });
    }
  }
  function highlightMatch() {
    const target = byId(location.hash.slice(1));
    if (!target || !query.has("match")) return;
    target.classList.add("found-target");
    setTimeout(() => target.classList.remove("found-target"), 2200);
  }
  let expanded = [];
  window.addEventListener("beforeprint", () => {
    expanded = all("[data-page]:not([hidden]) details:not([open])");
    expanded.forEach((d) => (d.open = true));
  });
  window.addEventListener("afterprint", () => {
    expanded.forEach((d) => (d.open = false));
    expanded = [];
  });
  window.addEventListener("hashchange", () => {
    show();
    highlightMatch();
  });
  window.addEventListener("load", () => {
    show();
    highlightMatch();
  });
  show();
})();
