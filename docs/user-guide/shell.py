"""Shared offline navigation and the guide's entry page."""

from html import escape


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
        '<span><a href="index.html#versions">Versions &amp; test status</a><button type="button" data-print>Print this page</button></span></div></footer>'
        '<div class="sr-only" role="status" id="guide-status"></div><div class="sr-only" role="status" id="announce"></div>'
        '<dialog id="viewer" aria-labelledby="viewer-title"><div class="viewer-bar"><strong id="viewer-title">Studio screenshot</strong>'
        '<button type="button" data-scale="-1" aria-label="Zoom out">−</button><button type="button" data-scale="1" aria-label="Zoom in">+</button>'
        '<button type="button" class="viewer-close">Close</button></div><div class="viewer-pan" tabindex="0" aria-label="Screenshot. Use arrow keys to pan, plus or minus to zoom."><img alt="Full Studio screenshot"></div></dialog>'
    )


def home(pages, art, docs):
    shot = art.crop(
        "crud-export-build-run-running-1.webp",
        [(1, "export-build-run.address")],
        compact=True,
        badges=False,
    )
    cards = []
    for title, target, body in pages["paths"][1:]:
        url = target + ".html" if target.startswith("lab-") else "#" + target
        cards.append(
            f'<a href="{url}"><strong>{escape(title)} <span aria-hidden="true">↗</span></strong><p>{escape(body)}</p></a>'
        )
    return (
        '<div class="guide-hero"><div class="hero-inner"><div class="hero-type"><p class="kicker">Studio user guide</p>'
        '<h1 tabindex="-1">Learn Studio<br><em>by running it.</em></h1><p class="hero-lead">Open the Account sample, build a local app and make your first request.</p>'
        '<a class="primary-btn" href="lab-1.html">Start Lab 1: run the sample <span aria-hidden="true">→</span></a>'
        '<p class="prereq">Python 3.11 · JDK 17 · Maven 3.9+ · macOS or Linux</p></div>'
        '<figure class="outcome"><figcaption class="kicker">What you’ll have at the end</figcaption>'
        '<div class="outcome-head"><span class="light-dot"></span><strong>A running Account app</strong></div>'
        + shot
        + "<p>Create an account at the local address, then read it back.</p></figure></div></div>"
        '<ol class="journey-strip"><li><b>01</b> Set up</li><li><b>02</b> Open the sample</li><li><b>03</b> Generate and call it</li></ol>'
        '<div class="lookup"><div><p class="kicker ink">Screen reference</p><h2>Already in Studio? Find a control.</h2></div>'
        + search_form("lookup-form", "Try “output path”", "lookup-q")
        + '</div><div class="next-paths">'
        + "".join(cards)
        + "</div>"
        '<div class="doc-links"><h2>Related documents</h2>'
        + docs
        + '</div><p class="access-link"><a href="#versions">Accessibility notes and test status →</a></p>'
    )


def lab_nav(steps):
    groups = {1: "Prepare", 5: "Start Studio", 9: "Generate & call", 11: "Clean up"}
    rows = []
    options = []
    for n, step in enumerate(steps, 1):
        if n in groups:
            rows.append(f'<p class="kicker ink">{groups[n]}</p>')
        title = escape(step["title"].replace(chr(96), "").replace("**", ""))
        rows.append(f'<a href="#step-{n}" data-jump="{n}"><span>{n:02}</span>{title}</a>')
        options.append(f'<option value="{n}">Step {n} of {len(steps)} · {title}</option>')
    return (
        '<nav class="lab-side" aria-label="Lab steps"><strong>In this lab</strong>'
        + "".join(rows)
        + '<label><input type="checkbox" data-collapse> Collapse steps marked as seen</label></nav>'
        '<label class="step-picker">Jump to step<select aria-label="Jump to lab step">'
        + "".join(options)
        + "</select></label>"
    )
