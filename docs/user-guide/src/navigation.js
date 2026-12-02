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
  // Keep each number outside its measured control at the actual display scale.
  // Shared shell panels and their first rows can have the very same top-left corner.
  function arrangePins(picture) {
    const bounds = picture.getBoundingClientRect();
    if (!bounds.width) return;
    const occupied = [];
    for (const box of picture.querySelectorAll(".pin-box")) {
      const button = box.querySelector("button");
      const height = button.offsetHeight;
      if (!height) continue;
      const target = box.getBoundingClientRect();
      const x = target.left - button.offsetWidth - 2;
      let top = Math.max(
        bounds.top,
        Math.min(target.top - height * 0.4, bounds.bottom - height),
      );
      const neighbors = occupied.filter(
        (b) => x < b.right + 2 && x + button.offsetWidth > b.left - 2,
      );
      const positions = [
        top,
        ...neighbors.flatMap((b) => [b.bottom + 3, b.top - height - 3]),
      ];
      positions.sort((a, b) => Math.abs(a - top) - Math.abs(b - top));
      top =
        positions.find(
          (y) =>
            y >= bounds.top &&
            y + height <= bounds.bottom &&
            neighbors.every(
              (b) => y >= b.bottom + 2 || y + height <= b.top - 2,
            ),
        ) ?? top;
      button.style.top = top - target.top + "px";
      occupied.push({
        left: x,
        right: x + button.offsetWidth,
        top,
        bottom: top + height,
      });
    }
  }
  const pinSizes = new ResizeObserver((entries) => {
    for (const item of entries) arrangePins(item.target);
  });
  for (const picture of all(".overview")) pinSizes.observe(picture);

  function openViewer(button) {
    opener = button;
    const src = button.dataset.zoom;
    const scene = button.closest(".scene");
    const previous = pan.querySelector(".viewer-picture");
    if (previous) pinSizes.unobserve(previous);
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
        btn.style.removeProperty("top");
        btn.dataset.returnPin = original.querySelector("button").id;
        picture.append(pin);
      }
    pan.append(picture);
    zoom(1);
    viewer.showModal();
    pinSizes.observe(picture);
    arrangePins(picture);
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
    if (!card.dataset.pin) return;
    revealScene(card.closest(".inspect"), card.dataset.capture);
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
    card.closest(".control-list").classList.remove("from-viewer");
    if (getComputedStyle(pin.parentElement).display !== "none") {
      pin.focus();
      return;
    }
    const button = pin.closest(".scene").querySelector("[data-zoom]");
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
        if (matchMedia("(max-width:767px)").matches)
          card.closest(".control-list").classList.add("from-viewer");
        opener = null;
        hideViewer();
        card.closest(".control-list").scrollIntoView({ block: "nearest" });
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
      if (location.hash === "#" + card.id)
        card.querySelector("summary").focus();
      else location.hash = card.id;
    }
    if (el.closest("#mobile-menu")) closeMenus();
    if (el.matches("[data-print]")) window.print();
  });
  for (const row of all(".control-list [data-pin]")) {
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
  function activate(section) {
    for (const link of all(".nav-links a,#mobile-menu a")) {
      if (link.hash === "#" + section)
        link.setAttribute("aria-current", "page");
      else link.removeAttribute("aria-current");
    }
  }
  function selectGroup(group) {
    for (const panel of all("[data-screen-group]"))
      panel.hidden = panel.dataset.screenGroup !== group;
    for (const link of all("[data-switch]")) {
      if (link.dataset.switch === group)
        link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    }
  }
  function revealScene(tour, file) {
    for (const scene of tour.querySelectorAll("[data-scene]"))
      scene.hidden = scene.dataset.scene !== file;
    const picker = tour.querySelector(".capture-picker select");
    if (picker) picker.value = file;
  }
  for (const picker of all(".capture-picker select"))
    picker.addEventListener("change", () =>
      revealScene(picker.closest(".inspect"), picker.value),
    );
  let filter = "all";
  function filterIssues() {
    const query = one("#fix-query").value.trim().toLowerCase();
    let count = 0;
    for (const card of all("[data-fix]")) {
      card.hidden =
        (filter !== "all" && filter !== card.dataset.fix) ||
        !card.textContent.toLowerCase().includes(query);
      if (!card.hidden) count++;
    }
    for (const section of all("[data-fix-step],[data-fix-group]"))
      section.hidden = !section.querySelector("[data-fix]:not([hidden])");
    one(".filter-count").textContent =
      count + (count === 1 ? " matching entry" : " matching entries");
    for (const btn of all("[data-filter]"))
      btn.setAttribute("aria-pressed", String(filter === btn.dataset.filter));
  }
  for (const chip of all("[data-filter]"))
    chip.addEventListener("click", () => {
      filter = chip.dataset.filter;
      filterIssues();
    });
  if (one("#fix-query")) {
    one("#fix-query").addEventListener("input", filterIssues);
    filterIssues();
  }
  for (const copy of all("[data-copy-fix]"))
    copy.addEventListener("click", async () => {
      const code = copy.parentElement.querySelector("code");
      try {
        await navigator.clipboard.writeText(code.textContent);
        copy.textContent = "Copied";
      } catch {
        const range = document.createRange();
        range.selectNodeContents(code);
        const selection = getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
        copy.textContent = "Selected · copy manually";
      }
      status.textContent = copy.textContent;
      setTimeout(() => (copy.textContent = "Copy"), 2000);
    });

  function show() {
    closeMenus();
    const hash = location.hash.slice(1);
    const target = byId(hash);
    if (!panels.length) {
      activate("labs");
      if (target?.id.startsWith("fix-")) {
        target.closest(".step-details").open = true;
        target.scrollIntoView({ block: "center" });
      }
      return;
    }
    if (hash === "main") return;
    const panel = target?.closest("[data-page]") || panels[0];
    panels.forEach((p) => (p.hidden = p !== panel));
    const section =
      panel.querySelector(".screen-layout") || panel.id === "captures"
        ? "screens"
        : panel.id;
    activate(section);
    if (panel.id === "screens")
      selectGroup(target?.dataset.screenGroup || "crud");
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
      else target.scrollIntoView({ block: "center" });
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
    expanded = all(
      "[data-page]:not([hidden]) details:not([open]), .step-details:not([open])",
    );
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
