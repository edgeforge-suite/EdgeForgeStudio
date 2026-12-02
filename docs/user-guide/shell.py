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
    links = '<a href="index.html#labs">Labs</a><a href="index.html#screens">Screens</a><a href="index.html#troubleshooting">Troubleshooting</a><a href="index.html#versions">Test status</a>'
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


def home(pages, art, docs, pointers, revision):
    image = art.images["shared-shell-workspace-1.webp"]
    first = image["boxes"]["shell.step"]
    rail = image["boxes"]["shell.step-rail"]
    gap = (rail[3] - first[3]) / 7
    chips, dots, lines = [], [], []
    # A 1000 × 420 drawing spans a 22% / 56% / 22% grid. The screenshot keeps its 16:10 aspect.
    for i, pointer in enumerate(pointers, 1):
        x = 220 + (first[0] + 12) / 1440 * 560
        y = 35 + (first[1] + first[3] / 2 + i * gap) / 900 * 350
        url = "#" + pointer["screen"].replace("/", "-")
        lane = (i - 1) // 2
        source_x = 212 if i % 2 else 788
        source_y = (lane + 0.5) * 105 if i % 2 else (lane + 0.5) * 140
        joint = 217 if i % 2 else 783
        lines.append(f'<path d="M{source_x} {source_y} H{joint} L{x:.2f} {y:.2f}"/>')
        chips.append(
            f'<a href="{url}" class="show-chip chip-{i}"><span>{i:02}</span><div><strong>{escape(pointer["title"])}</strong><small>{escape(pointer["description"])}</small></div></a>'
        )
        dots.append(
            f'<a class="show-dot dot-{i}" aria-label="{i}. {escape(pointer["title"])}" href="{url}">{i}</a>'
        )
        art.css.append(f".dot-{i}{{left:{(x - 220) / 5.6:.3f}%;top:{(y - 35) / 3.5:.3f}%}}")
    references = views.bullet(
        [views.link(p["title"], views.doc_url(p["source"], revision)) for p in pointers], True
    )
    cards = []
    for title, target, body in pages["paths"][1:]:
        url = target + ".html" if target.startswith("lab-") else "#" + target
        cards.append(
            f'<a href="{url}"><strong>{escape(title)} <span aria-hidden="true">→</span></strong><p>{escape(body)}</p></a>'
        )
    return (
        '<div class="guide-hero new-hero"><div class="show-inner"><div class="hero-intro"><div><p class="kicker">Studio user guide</p>'
        '<h1 tabindex="-1">From reviewed contracts to a <em>running Spring Boot app.</em></h1></div><div class="hero-start">'
        "<p>Studio walks you through eight steps. The Engine generates the same app from the same reviewed package, with no LLM involved. You add the business logic.</p>"
        '<div class="hero-actions"><a class="primary-btn" href="lab-1.html">Start Lab 1: run the sample →</a><a class="secondary-btn" href="#screens">Take the screen tour</a></div>'
        '<p class="prereq">Python 3.11 · JDK 17 · Maven 3.9+ · macOS or Linux</p></div></div>'
        '<div class="showcase"><div class="show-browser"><div class="browser-bar"><i></i><i></i><i></i><span>EdgeForge Studio · Account sample</span></div><div class="show-photo">'
        f'<img src="assets/screens/{image["file"]}" alt="Studio showing the Account project, its eight-step rail, and project settings." width="2880" height="1800">{"".join(dots)}</div></div>'
        f'<svg class="show-lines" viewBox="0 0 1000 420" aria-hidden="true" preserveAspectRatio="none">{"".join(lines)}</svg>{"".join(chips)}</div>'
        '<p class="standalone">The generated app is standalone. It runs without Studio or EdgeForge.</p></div></div>'
        '<ol class="journey-strip"><li>Contracts in <span>→</span></li><li>Reviewed package <span>→</span></li><li>Generated Spring Boot app</li></ol>'
        '<div class="next-paths">'
        + "".join(cards)
        + '</div><div class="lookup"><h2>Already in Studio? Find a control.</h2>'
        + search_form("lookup-form", "Try “output path”", "lookup-q")
        + "</div>"
        '<div class="doc-links"><h2>Related documents</h2>'
        + docs
        + '<details class="tour-sources"><summary>Sources for the seven tour pointers</summary>'
        + references
        + "</details>"
        + '</div><p class="access-link"><a href="#versions">Accessibility notes and test status →</a></p>'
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
        f'<progress value="0" max="{len(steps)}" aria-label="Steps marked as seen"></progress></div></div>'
    )
