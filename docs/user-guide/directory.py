"""Render guide directories and recorded evidence from the same sources as the labs."""

import re
from datetime import date
from html import escape

import views

GROUPS = {
    "crud": "CRUD · Account sample",
    "passthrough-router": "Router · Claims Intake",
    "kafka-integration": "Kafka · reference only",
}
SHORT = {
    "crud": "CRUD",
    "passthrough-router": "Router",
    "kafka-integration": "Kafka reference",
    "shared": "Shared workspace",
}
PURPOSES = {
    "labs": "Follow the Account sample from a reviewed contract to a running app.",
    "screens": "Find a Studio step, see its controls and learn what each one changes.",
    "troubleshooting": "Find the symptom you see and return to the step with a fix.",
    "versions": "Explore the maintainers’ recorded lab runs and the checks still ahead.",
    "captures": "Browse the Studio screenshots used in the guide, grouped by screen and state.",
    "search": "Find a lab step, Studio control or fix.",
}
PATH_NOTE = "Paths in screenshots come from our capture. Use the values shown in this step."


def crumbs(items):
    links = [views.link("Guide home", "index.html#home")]
    links.extend(
        views.link(name, url) if url else f'<span aria-current="page">{escape(name)}</span>'
        for name, url in items
    )
    return (
        '<nav class="crumbs" aria-label="Breadcrumb">'
        + '<i aria-hidden="true">/</i>'.join(links)
        + "</nav>"
    )


def heading(title, purpose, parents=()):
    return (
        '<header class="page-heading">'
        + crumbs([*parents, (title, None)])
        + f'<h1 tabindex="-1">{escape(title)}</h1><p>{escape(purpose)}</p></header>'
    )


def first_img(images, key):
    return next(image for image in images if image["screen"] == key)


def preview(file, alt):
    return f'<div class="catalog-image"><img src="assets/screens/{escape(file)}" alt="{escape(alt)}" width="2880" height="1800"></div>'


def group_switch(current, as_links=False):
    items = []
    for group, name in GROUPS.items():
        selected = ' aria-current="true"' if group == current else ""
        switch = "" if as_links else f' data-switch="{group}"'
        items.append(f'<a href="#screens-{group}"{switch}{selected}>{name}</a>')
    return '<nav class="segments" aria-label="App type">' + "".join(items) + "</nav>"


def screens_index(screens, images, pages):
    out = [group_switch("crud")]
    for group in GROUPS:
        cards = []
        for key, s in screens.items():
            if not key.startswith(group + "/"):
                continue
            n = step_number(s, key)
            title = s["title"].split(": ", 1)[-1]
            badge = (
                '<span class="ref-badge">Reference only · not lab-tested</span>'
                if group == "kafka-integration"
                else ""
            )
            cards.append(
                f'<a class="screen-card" href="#{views.slug(key)}">'
                + preview(first_img(images, key)["file"], title)
                + f'<div class="card-pad"><p class="overline">Step {n} · {len(s["tour"])} controls</p><h3>{escape(title)} <span>→</span></h3><p>{escape(s["purpose"])}</p>{badge}</div></a>'
            )
        out.append(
            f'<section id="screens-{group}" data-screen-group="{group}"'
            + (" hidden" if group != "crud" else "")
            + f'><h2>{GROUPS[group]}</h2><div class="screen-cards">{"".join(cards)}</div></section>'
        )
    out.append(
        '<h2>Other Studio screens</h2><div class="small-cards"><article><h3><a href="#shared-shell">Studio workspace →</a></h3><p>The step rail, project file and data-handling menu on every screen.</p></article>'
    )
    out.extend(
        f"<article><h3>{escape(title)}</h3><p>{escape(desc)}</p></article>"
        for title, desc in pages["untoured"]
    )
    out.append('</div><p><a href="#captures">Browse the capture inventory →</a></p>')
    return "".join(out)


def step_number(screen, key):
    if key.endswith("kafka-transform-mappings"):
        return 4
    return int(screen["title"].split(":")[0].split()[-1])


def screen_navigation(key, screens):
    group = key.split("/")[0]
    entries = [(k, s) for k, s in screens.items() if k.startswith(group + "/")]
    if group in ("passthrough-router", "kafka-integration"):
        entries.insert(0, ("crud/project-setup", screens["crud/project-setup"]))
    links = []
    options = []
    for k, s in entries:
        title = s["title"]
        if k.endswith("kafka-transform-mappings"):
            title = "Step 4: Transform Mappings"
        links.append(
            f'<a href="#{views.slug(k)}"'
            + (' aria-current="step"' if k == key else "")
            + f">{escape(title)}</a>"
        )
        options.append(
            f'<option value="{views.slug(k)}"'
            + (" selected" if k == key else "")
            + f">{escape(title)}</option>"
        )
    idx = [k for k, s in entries].index(key)
    prev = entries[idx - 1][0] if idx else None
    nxt = screens[key]["next"]
    pager = (
        '<nav class="page-pager" aria-label="Adjacent screens">'
        + views.link(
            "← " + (screens[prev]["title"] if prev else "Studio screens"),
            views.screen_url(prev, True) if prev else "#screens",
        )
        + views.link(
            (screens[nxt]["title"] if nxt else "Studio screens") + " →",
            views.screen_url(nxt, True) if nxt else "#screens",
        )
        + "</nav>"
    )
    rail = (
        '<aside class="screen-side"><strong>Studio screens</strong>'
        + group_switch(group, True)
        + f'<nav aria-label="{SHORT[group]} steps">{"".join(links)}</nav></aside>'
    )
    mobile = f'<label class="screen-jump">Studio screens · {SHORT[group]}<select aria-label="Jump to Studio screen">{"".join(options)}</select></label>'
    return rail, mobile, pager


def labs_index(labs, art):
    cards = []
    for key, lab in labs.items():
        number = lab["lab"]["number"]
        title = lab["lab"]["title"]
        goal = lab["lab"]["goal"]
        file, anchor = (
            ("crud-export-build-run-running-1.webp", "export-build-run.address")
            if number == 1
            else ("crud-upstream-ingest-before-1.webp", "upstream-ingest.classify")
        )
        controls = (
            [(1, anchor)] if number == 1 else [(1, "upstream-ingest.source-file"), (2, anchor)]
        )
        shot = art.crop(file, controls, compact=True, badges=False)
        cards.append(
            f'<article class="lab-card"><div class="lab-preview">{shot}</div><div class="card-pad"><div class="meta"><span class="overline">Lab {number} · {len(lab["steps"])} steps</span><a class="badge-pass" href="#versions">Tested by the maintainers</a></div><h2>{escape(title)}</h2><p>{escape(goal)}</p><p class="requirements">{("Python 3.11 · JDK 17 · Maven 3.9+" if number == 1 else "Lab 1 setup · Account contracts · JDK 17")}</p><a class="primary-btn" href="{key}.html">Start Lab {number} →</a></div></article>'
        )
    return (
        '<div class="lab-cards">'
        + "".join(cards)
        + '</div><p class="cross-link">Need a specific control? <a href="#screens">Browse the Studio screens →</a></p>'
    )


def reader_text(text):
    names = {
        "STUDIO_PORT": "your Studio port (8080 unless you changed it)",
        "STATE_DIR": "your Studio state folder",
        "ENGINE_DIR": "your Engine checkout",
        "APP_PORT": "your generated app’s port",
        "WORKDIR": "your checkouts folder",
        "STUDIO_DIR": "your Studio checkout",
        "SAMPLE_PROJECT": "the Account project file",
        "WORKSPACE_NAME": "your session folder name",
        "OUTPUT_DIR": "your calculated Output Path",
        "ACCOUNT_PACK": "your Account sample pack",
    }
    text = text.replace(
        "http://127.0.0.1:{{STUDIO_PORT}}", "http://127.0.0.1:8080 (use your selected Studio port)"
    )
    text = re.sub(r"\bport (?=\{\{(?:APP_PORT|STUDIO_PORT)\}\})", "", text)
    return re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: names[m[1]], text)


def fix_text(text):
    parts = reader_text(text).split(chr(96))
    out = []
    commands = []
    for i, part in enumerate(parts):
        if i % 2 and (part.startswith("export ") or part.startswith("git -C ")):
            out.append("the command below")
            commands.append(
                '<div class="fix-command"><pre><code>'
                + escape(part)
                + '</code></pre><button type="button" class="outline-btn" data-copy-fix>Copy</button></div>'
            )
        elif i % 2:
            out.append("<code>" + escape(part) + "</code>")
        else:
            out.append(re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", escape(part)))
    prose = "".join(out).replace("the command below and the command below", "the commands below")
    return "<p>" + prose + "</p>" + "".join(commands)


def troubleshooting(labs, screens):
    chips = "".join(
        f'<button type="button" data-filter="{key}" aria-pressed="{str(key == "all").lower()}">{name}</button>'
        for key, name in [
            ("all", "All"),
            ("lab-1", "Lab 1"),
            ("lab-2", "Lab 2"),
            ("screens", "Screens"),
        ]
    )
    parts = [
        '<div class="filter-strip"><div class="segments" aria-label="Troubleshooting filters">'
        + chips
        + '</div><label>Filter symptoms <input type="search" id="fix-query" placeholder="Search symptoms or fixes"></label></div><p class="filter-count" role="status"></p>'
    ]

    def card(group, title, fix, btn, url):
        return f'<article class="fix-card" data-fix="{group}"><h4>{escape(reader_text(title).replace(chr(96), ""))}</h4><div class="fix-body">{fix}</div>{views.link(btn, url)}</article>'

    for key, lab in labs.items():
        num = lab["lab"]["number"]
        parts.append(f"<section data-fix-group><h2>Lab {num} · {escape(lab['lab']['title'])}</h2>")
        for n, st in enumerate(lab["steps"], 1):
            parts.append(
                f'<section data-fix-step><h3 class="group-label">Step {n} · {escape(st["title"])}</h3><div class="fix-grid">'
            )
            for issue in st["ifnot"]:
                fix = issue["fix"]
                fix = (
                    "".join(
                        '<div class="platform-fix"><strong>'
                        + ("macOS" if p == "mac" else "Linux")
                        + "</strong> "
                        + fix_text(t)
                        + "</div>"
                        for p, t in fix.items()
                    )
                    if isinstance(fix, dict)
                    else fix_text(fix)
                )
                parts.append(
                    card(
                        key,
                        issue["symptom"],
                        fix,
                        f"Go to Lab {num} · Step {n} →",
                        f"{key}.html#step-{n}",
                    )
                )
            parts.append("</div></section>")
        parts.append("</section>")
    parts.append("<section data-fix-group><h2>Studio screens</h2>")
    for key, s in screens.items():
        cards = [
            card(
                "screens",
                er["message"],
                fix_text(er["fix"]),
                e.get("name", e["label"]) + " →",
                "#" + views.slug(key) + "--" + e["id"],
            )
            for e in s["elements"]
            for er in e["errors"]
        ]
        if cards:
            parts.append(
                f'<section data-fix-step><h3 class="group-label">{escape(s["title"])}</h3><div class="fix-grid">{"".join(cards)}</div></section>'
            )
    return "".join(parts) + "</section>"


def friendly_date(value):
    d = date.fromisoformat(value)
    return f"{d.day} {d.strftime('%b %Y')}"


def platform_name(value):
    name = value.split(" (")[0].split(",")[0].replace("Debian GNU/Linux", "Debian")
    return name + (" in Docker" if ", Docker," in value else "")


def tested(status, pages):
    intro = (
        '<p class="evidence-note">These are runs recorded by the EdgeForge maintainers on '
        + escape(friendly_date(status["runs"][0]["date"]))
        + ". The guide reads test-status.json when it is built. Running a lab yourself does not update these results. Your notes are separate and stay in your browser.</p>"
    )
    cards = []
    for rec in status["runs"]:
        platform = platform_name(rec["platform"])
        num = rec["lab"].split("-")[1]
        rows = [
            ("Platform", rec["platform"]),
            ("Architecture", rec["architecture"]),
            ("Python", rec["python"]),
            ("JDK", rec["jdk"]),
            ("Maven", rec["maven"]),
            ("Browser", rec["browser"]),
            ("Profile", rec["profile"]),
        ]
        details = "".join(f"<dt>{k}</dt><dd>{escape(v)}</dd>" for k, v in rows)
        calls = "".join(
            f"<li>{label} <strong>{code}</strong></li>"
            for label, (_, _, code) in zip(("Create", "Read", "Missing"), rec["calls"], strict=True)
        )
        stop = (
            "<li>Stop <strong>✓</strong></li>"
            if any("stop" in a.lower() for a in rec["actions"])
            else ""
        )
        cards.append(
            f'<article class="run-card"><div class="meta"><span class="overline">Lab {num} · {friendly_date(rec["date"])}</span><span class="badge-pass">✓ {escape(rec["result"])}</span></div><h2>{escape(platform)}</h2><ul class="http-results">{calls}{stop}</ul><dl>{details}</dl><details><summary>Exact revisions and run evidence</summary><p>Studio <code>{rec["studio"]}</code><br>Engine <code>{rec["engine"]}</code></p>'
            + views.bullet([escape(a) for a in rec["actions"]], True)
            + views.table(
                ["Method", "Path", "HTTP"],
                [[escape(m), escape(p), str(c)] for m, p, c in rec["calls"]],
                True,
            )
            + "</details></article>"
        )
    extra = "".join(views.browser_evidence(status, True))
    return (
        intro
        + '<div class="run-grid">'
        + "".join(cards)
        + "</div><h2>Still to test</h2>"
        + views.bullet(status["pending"], True)
        + "<p>"
        + escape(pages["a11y"])
        + '</p><details class="evidence-note"><summary>Screen revisions and browser checks</summary>'
        + extra
        + "</details>"
    )
