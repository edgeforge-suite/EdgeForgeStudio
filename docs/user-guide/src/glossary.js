// First mentions in reading text open an inline definition. Commands and link labels keep their original behavior.
(() => {
  const terms = JSON.parse(
    document.querySelector("#guide-glossary").textContent,
  );
  const byForm = new Map(terms.flatMap((t) => t.forms.map((f) => [f, t])));
  const words = [...byForm.keys()].sort((a, b) => b.length - a.length);
  const pattern = new RegExp(
    "\\b(" +
      words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")).join("|") +
      ")\\b",
    "gi",
  );
  const note = document.createElement("div");
  note.id = "term-definition";
  note.className = "term-definition";
  note.setAttribute("popover", "auto");
  document.body.append(note);
  let active;
  function position() {
    if (!active || !note.matches(":popover-open")) return;
    const box = active.getBoundingClientRect();
    note.style.left =
      Math.max(8, Math.min(innerWidth - note.offsetWidth - 8, box.left)) + "px";
    const below = box.bottom + 8;
    note.style.top =
      (below + note.offsetHeight < innerHeight
        ? below
        : Math.max(8, box.top - note.offsetHeight - 8)) + "px";
  }
  note.addEventListener("toggle", () => {
    if (!note.matches(":popover-open") && active) {
      active.setAttribute("aria-expanded", "false");
      active.removeAttribute("aria-describedby");
      active = null;
    }
  });
  document.addEventListener("click", (event) => {
    const button = event.target.closest(".term");
    if (!button) return;
    event.preventDefault();
    if (active === button && note.matches(":popover-open")) {
      note.hidePopover();
      return;
    }
    active?.setAttribute("aria-expanded", "false");
    active?.removeAttribute("aria-describedby");
    active = button;
    note.textContent = byForm.get(button.textContent.toLowerCase()).definition;
    note.showPopover();
    active.setAttribute("aria-expanded", "true");
    active.setAttribute("aria-describedby", note.id);
    position();
  });
  window.addEventListener("resize", position);
  window.addEventListener("scroll", position, { capture: true, passive: true });
  function annotate() {
    if (note.matches(":popover-open")) note.hidePopover();
    const root =
      document.querySelector("[data-page]:not([hidden])") ||
      document.querySelector("main");
    if (!root) return;
    const used = new Set(
      [...root.querySelectorAll(".term")].map(
        (b) => byForm.get(b.textContent.toLowerCase()).label,
      ),
    );
    const walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const nodes = [];
    while (walk.nextNode()) {
      const el = walk.currentNode.parentElement;
      if (
        el.closest(
          "a,button,input,select,textarea,summary,nav,label,pre,code,script,style,.glossary,.sr-only,[data-ph],.look-value,.overline,.lab-flow,.lab-context",
        )
      )
        continue;
      if (el.closest("details:not([open]), [hidden]") || !el.checkVisibility())
        continue;
      if (!el.closest("h1,h2,h3,h4,p,li,dd,dt,td,th")) continue;
      nodes.push(walk.currentNode);
    }
    for (const node of nodes) {
      const text = node.textContent;
      let start = 0;
      const fragment = document.createDocumentFragment();
      for (const match of text.matchAll(pattern)) {
        const entry = byForm.get(match[0].toLowerCase());
        if (used.has(entry.label)) continue;
        used.add(entry.label);
        fragment.append(text.slice(start, match.index));
        const button = document.createElement("button");
        button.type = "button";
        button.popoverTargetElement = note;
        button.className = "term";
        button.textContent = match[0];
        button.setAttribute("aria-controls", note.id);
        button.setAttribute("aria-expanded", "false");
        fragment.append(button);
        start = match.index + match[0].length;
      }
      if (start) {
        fragment.append(text.slice(start));
        node.replaceWith(fragment);
      }
    }
  }
  annotate();
  window.addEventListener("hashchange", annotate);
  window.addEventListener("load", annotate);
  document.addEventListener(
    "toggle",
    (event) => {
      if (event.target.matches("details[open]")) annotate();
    },
    true,
  );
})();
