"""Shared offline navigation and the guide's entry page."""

from html import escape

import views


def search_form(name, prompt, field):
    return (
        f'<form role="search" class="{name}" data-search-form><label class="sr-only" for="{field}">{prompt}</label>'
        f'<input id="{field}" name="q" type="search" placeholder="{prompt}" required>'
        '<button type="submit" class="outline-btn">Search</button></form>'
    )


def header(mark):
    links = '<a href="index.html#labs">Labs</a><a href="index.html#screens">Screens</a><a href="index.html#troubleshooting">Troubleshooting</a><a href="index.html#versions">Tested setups</a>'
    return (
        '<a class="skip" href="#main">Skip to content</a><header class="suite-head"><nav aria-label="Guide navigation">'
        f'<a class="wordmark" href="index.html#home">{mark}<span>Edge<em>Forge</em></span><small>Studio Guide</small></a>'
        f'<div class="nav-links">{links}</div>'
        + search_form("head-search", "Search guide", "q")
        + '<button type="button" class="nav-icon find-toggle" aria-label="Search the guide" aria-expanded="false" aria-controls="mobile-search"><i></i></button>'
        '<button type="button" class="nav-icon menu-toggle" aria-label="Guide menu" aria-expanded="false" aria-controls="mobile-menu"><i></i></button>'
        f'</nav><div hidden id="mobile-menu">{links}</div><div hidden id="mobile-search">{search_form("mobile-form", "Search the guide", "mq")}</div></header>'
    )


def footer():
    return (
        '<footer class="suite-foot"><div><a href="index.html#home">EdgeForge <strong>Studio Guide</strong></a>'
        '<span><a href="index.html#labs">Labs</a><a href="index.html#screens">Screens</a><a href="index.html#troubleshooting">Troubleshooting</a><a href="index.html#versions">Tested setups</a><button type="button" data-print>Print this page</button></span></div></footer>'
        '<div class="sr-only" role="status" id="guide-status"></div><div class="sr-only" role="status" id="announce"></div>'
        '<dialog id="viewer" aria-labelledby="viewer-title"><div class="viewer-bar"><strong id="viewer-title">Studio screenshot</strong>'
        '<button type="button" data-scale="-1" aria-label="Zoom out">−</button><button type="button" data-scale="1" aria-label="Zoom in">+</button>'
        '<button type="button" class="viewer-close">Close</button></div><div class="viewer-pan" tabindex="0" aria-label="Screenshot. Use arrow keys to pan, plus or minus to zoom."><img alt="Full Studio screenshot"></div></dialog>'
    )


HERO_GROUPS = [
    ("a", 1, 2, "Steps 1–2", "Bring your contract", "Import your OpenAPI contract."),
    ("b", 3, 7, "Steps 3–7", "Review every decision", "Model, map and check each field."),
    ("c", 8, 8, "Step 8", "Generate and run", "Get a standalone Spring Boot app."),
]


BASICS = (
    ("Bring", "Your API contract and sample request and response bodies."),
    ("Review", "The fields, mappings and rules in your package."),
    (
        "Run",
        "The Engine generates a standalone Spring Boot app without an LLM. You add the business logic.",
    ),
)


def hero_shot(art):
    """Annotate Studio's own step rail, measured in the capture, with the guide's three phases."""
    file = "shared-shell-workspace-1.webp"
    boxes = art.images[file]["boxes"]
    rx, ry, rw, rh = boxes["shell.step-rail"]
    _, _, _, sh = boxes["shell.step"]
    gap = (rh - 8 * sh) / 7
    art.css.append(f".hero-shot{{--rail-right:{(rx + rw + 5) / 14.4:.4f}%}}")
    marks, chips = [], []
    for key, first, last, rng, title, line in HERO_GROUPS:
        y0 = ry + (first - 1) * (sh + gap) - 5
        y1 = ry + (last - 1) * (sh + gap) + sh + 5
        art.css.append(
            f".rail-{key}{{left:{(rx - 5) / 14.4:.4f}%;top:{y0 / 9:.4f}%;width:{(rw + 10) / 14.4:.4f}%;height:{(y1 - y0) / 9:.4f}%}}"
            f".chip-{key}{{--at:{(y0 + y1) / 2 / 9:.4f}%}}"
        )
        marks.append(f'<span class="rail-mark rail-{key}" aria-hidden="true"></span>')
        chips.append(
            f'<li class="chip chip-{key}"><span class="chip-range">{rng}</span>'
            f'<strong>{escape(title)}</strong><span class="chip-line">{escape(line)}</span></li>'
        )
    return (
        '<figure class="hero-shot"><div class="shot-frame">'
        f'<img class="studio-overview" src="assets/screens/{file}" width="2880" height="1800" '
        'alt="Studio with the Account project open, its step rail on the left and project settings on the right.">'
        + "".join(marks)
        + '</div><ol class="hero-steps" aria-label="Studio’s step rail in three phases">'
        + "".join(chips)
        + "</ol></figure>"
    )


def home(pages, art, docs, pointers, glossary):
    cards = []
    for number, item in enumerate(pointers, 2):
        photo = art.spotlight(item["file"], item["anchor"], item["region"])
        cards.append(
            f'<li>{photo}<div><span class="overline">Step {number}</span>'
            f'<h3><a href="#{views.slug(item["screen"])}">{escape(item["title"])}&nbsp;→</a></h3>'
            f"<p>{escape(item['description'])}</p></div></li>"
        )
    terms = "".join(
        f"<dt>{escape(t['label'])}</dt><dd>{escape(t['definition'])}</dd>" for t in glossary
    )
    paths = "".join(
        f'<a href="{target + ".html" if target.startswith("lab-") else "#" + target}">{escape(title)} →</a>'
        for title, target, _ in pages["paths"][1:]
    )
    return (
        '<div class="guide-hero quiet-hero"><div class="home-stage"><div class="home-intro">'
        '<h1 tabindex="-1">From reviewed contracts to a <em>running Spring Boot app.</em></h1>'
        "<p>Review an Account project in Studio, then use the Engine to generate an app you can run on your own.</p>"
        '<div class="hero-actions"><a class="primary-btn" href="lab-1.html">Start Lab 1: run the sample →</a>'
        '<a class="secondary-btn" href="#screens">Take the screen tour</a></div>'
        '<p class="prereq">Python 3.11 · JDK 17 · Maven 3.9+ · <span class="platforms">macOS or Linux</span></p></div>'
        + hero_shot(art)
        + "</div></div>"
        '<section class="seven"><h2>Studio in seven steps</h2><p>The numbers match Studio’s step rail. Step 1, Project Setup, is the screen above.</p><ol start="2">'
        + "".join(cards)
        + "</ol></section>"
        '<section class="basics"><h2>Studio in 60 seconds</h2>'
        + "<dl>"
        + "".join(
            f"<dt>{name} · {group[3]}</dt><dd>{line}</dd>"
            for group, (name, line) in zip(HERO_GROUPS, BASICS, strict=True)
        )
        + "</dl>"
        + '<details class="glossary"><summary>Glossary</summary><dl>'
        + terms
        + "</dl></details></section>"
        '<div class="home-resources"><section><h2>Keep exploring</h2><p>' + paths + "</p></section>"
        "<section><h2>Already in Studio? Find a control.</h2>"
        + search_form("lookup-form", "Try “output path”", "lookup-q")
        + '</section><details class="doc-links"><summary>Related documents and accessibility</summary>'
        + docs
        + '<a href="#versions">Tested setups and accessibility →</a></details></div>'
    )


def lab_nav(steps, lab):
    groups = {1: "Prepare", 5: "Start Studio", 9: "Generate & call", 11: "Clean up"}
    if lab["number"] == 2:
        groups = {1: "Author the project", 6: "Rules and review", 8: "Generate and call"}
    name = f"Lab {lab['number']} · {escape(lab['title'])}"
    rows = []
    for n, step in enumerate(steps, 1):
        if n in groups:
            rows.append(f'<p class="kicker ink">{groups[n]}</p>')
        title = escape(step["title"].replace(chr(96), "").replace("**", ""))
        rows.append(f'<a href="#step-{n}" data-jump="{n}"><span>{n:02}</span>{title}</a>')
    return (
        f'<nav class="lab-side" aria-label="Lab steps"><strong>{name}</strong>'
        + "".join(rows)
        + '<label><input type="checkbox" data-collapse> Collapse steps marked as seen</label></nav>'
    )


def lab_context(steps, lab):
    opts = "".join(
        f'<option value="{n}">Step {n} of {len(steps)} · {escape(step["title"])}</option>'
        for n, step in enumerate(steps, 1)
    )
    return (
        f'<div class="lab-context"><div><strong>Lab {lab["number"]} · {escape(lab["title"])}</strong><span class="step-position"></span>'
        f'<label class="step-picker"><span>Jump to step</span><select aria-label="Jump to lab step">{opts}</select></label>'
        '<span class="prog-text sr-only"></span><a class="resume" href="#step-1" hidden>Resume at step 1</a>'
        f'<progress value="0" max="{len(steps)}" aria-label="Steps marked as seen"></progress></div></div>'
    )
