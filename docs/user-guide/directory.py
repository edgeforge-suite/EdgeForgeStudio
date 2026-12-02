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
    "versions": "See who ran each lab, how, on which setup, and what is still to test.",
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
                '<article class="screen-card">'
                + preview(first_img(images, key)["file"], title)
                + f'<div class="card-pad"><p class="overline">Step {n}</p><h3><a href="#{views.slug(key)}">{escape(title)} <span>→</span></a></h3><p>{escape(s["purpose"])}</p>{badge}</div></article>'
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
    for k, s in entries:
        title = (
            "Step 4: Transform Mappings" if k.endswith("kafka-transform-mappings") else s["title"]
        )
        links.append(
            f'<a href="#{views.slug(k)}"'
            + (' aria-current="step"' if k == key else "")
            + f">{escape(title)}</a>"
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
    menu = (
        f'<details class="screen-menu"><summary>Studio screens · {SHORT[group]}</summary>'
        + group_switch(group, True)
        + f'<nav aria-label="{SHORT[group]} steps">{"".join(links)}</nav></details>'
    )
    return menu, pager


def labs_index(labs, descriptions, html):
    cards = []
    for key, lab in labs.items():
        number = lab["lab"]["number"]
        content = descriptions[key]
        stages, skills, prereq = content["stages"], content["learn"], content["before"]
        if not html:
            cards.extend(
                [
                    views.heading(f"Lab {number} · {lab['lab']['title']}", 2, False),
                    " → ".join(stages),
                    f"{len(lab['steps'])} steps",
                    "**You’ll learn**",
                    views.bullet(skills, False),
                    "**Before you start** " + prereq,
                    views.mdlink(f"Start Lab {number} →", key + ".md"),
                ]
            )
            continue
        diagram = '<span aria-hidden="true">→</span>'.join(f"<b>{escape(s)}</b>" for s in stages)
        cards.append(
            f'<article class="lab-card"><div class="lab-flow flow-{number}">{diagram}</div>'
            f'<div class="card-pad"><span class="overline">Lab {number} · {len(lab["steps"])} steps</span>'
            f"<h2>{escape(lab['lab']['title'])}</h2><h3>You’ll learn</h3>"
            + views.bullet(list(skills), True)
            + f'<p class="requirements"><strong>Before you start</strong><br>{escape(prereq)}</p>'
            f'<a class="primary-btn" href="{key}.html">Start Lab {number} →</a></div></article>'
        )
    if not html:
        return "\n\n".join(
            [
                *cards,
                "[How these labs were tested](versions.md) · [Find a specific control in the screen tour](screens.md)",
            ]
        )
    return (
        '<div class="lab-cards">' + "".join(cards) + '</div><p class="cross-link">'
        '<a href="#versions">How these labs were tested&nbsp;→</a>'
        '<a href="#screens">Find a specific control in the screen tour&nbsp;→</a></p>'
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


def run_method(run):
    return "Followed this guide" if run["guide_revision"] else "Scripted from the walkthrough"


def platform_name(value):
    name = value.split(" (")[0].split(",")[0].replace("Debian GNU/Linux", "Debian")
    return name + (" in Docker" if ", Docker," in value else "")


def tested(status, pages, pointers, html):
    runs = status["runs"]
    # Different versions on the same OS are distinct setups in the matrix.
    tools = {
        "Architecture": "architecture",
        "Python": "python",
        "JDK": "jdk",
        "Maven": "maven",
        "Browser": "browser",
        "Profile": "profile",
    }
    groups = {}
    for run in runs:
        signature = tuple(run[k] for k in ("credit", "platform", *tools.values()))
        groups.setdefault(signature, []).append(run)
    setups = list(groups.values())
    names = [platform_name(group[0]["platform"]) for group in setups]
    names = [
        name + " · " + group[0]["browser"] if names.count(name) > 1 else name
        for name, group in zip(names, setups, strict=True)
    ]
    clean = escape if html else str
    matrix = []
    for name, group in zip(names, setups, strict=True):
        credit = group[0]["credit"]
        cells = [clean(name) + ("<br>" if html else " · ") + clean(credit)]
        for lab in ("lab-1", "lab-2"):
            observations = [
                clean(r["result"] + " · " + friendly_date(r["date"]))
                + ("<br><small>" if html else " · ")
                + clean(run_method(r))
                + ("</small>" if html else "")
                for r in group
                if r["lab"] == lab
            ]
            cells.append(("<br>" if html else ", ").join(observations) or "No run recorded")
        matrix.append(cells)
    parts = [
        views.paragraph(
            "These results come from recorded runs. Running a lab yourself does not change them. Your notes stay in your browser.",
            html,
        ),
        views.bullet(
            [
                ("<strong>Followed this guide</strong>" if html else "**Followed this guide**")
                + ": someone worked through the lab’s text on these pages, copying its commands.",
                (
                    "<strong>Scripted from the walkthrough</strong>"
                    if html
                    else "**Scripted from the walkthrough**"
                )
                + ": the maintainers drove the same flow by script from Studio’s walkthrough, before this guide existed. It shows the flow works, not that the guide’s text does.",
            ],
            html,
        ),
        views.heading("Recorded runs", 2, html),
        views.table(["Setup", "Lab 1", "Lab 2"], matrix, html),
        views.heading("Tool versions", 2, html),
        views.table(
            ["Setup", "Recorded tools"],
            [
                [
                    clean(platform_name(group[0]["platform"])),
                    ("<br>" if html else " · ").join(
                        f"{label}: {clean(group[0][key])}" for label, key in tools.items()
                    ),
                ]
                for group in setups
            ],
            html,
        ),
    ]

    def disclosure(title, body):
        return (
            f'<details class="evidence-note"><summary>{escape(title)}</summary>{body}</details>'
            if html
            else "## " + title + "\n\n" + body
        )

    if status["partial_runs"]:
        parts.append(views.heading("Setup-only checks", 2, html))
        for run in status["partial_runs"]:
            parts.append(
                views.paragraph(
                    f"Lab {run['lab'][-1]} · Steps 1–{run['through_step']} · {run['platform']} "
                    f"({run['architecture']}) · {friendly_date(run['date'])}. {run['observation']}",
                    html,
                )
            )
            parts.append(
                disclosure(
                    "Setup versions and guide revision",
                    views.paragraph(
                        f"Python {run['python']} · {run['jdk']} · Maven {run['maven']} · Guide {run['guide_revision']}.",
                        html,
                    ),
                )
            )

    evidence = []
    for group in setups:
        for r in group:
            evidence.append(
                views.heading(f"{platform_name(r['platform'])} · Lab {r['lab'][-1]}", 3, html)
            )
            revision = r["guide_revision"] or "Pre-publication walkthrough"
            evidence.append(
                views.paragraph(f"Guide revision: {revision}. {r['guide_basis']}", html)
            )
            evidence.append(views.paragraph(f"Studio {r['studio']} · Engine {r['engine']}", html))
            evidence.append(
                views.table(
                    ["Method", "Path", "HTTP"],
                    [[clean(m), clean(p), str(c)] for m, p, c in r["calls"]],
                    html,
                )
            )
            evidence.append(views.bullet([clean(a) for a in r["actions"]], html))
    parts.extend(
        [
            disclosure("Exact revisions, HTTP results and Stop", "\n\n".join(evidence)),
            views.heading("Still to test", 2, html),
            views.bullet(status["pending"], html),
            views.paragraph(pages["a11y"], html),
            disclosure(
                "Screen revisions and browser checks",
                "\n\n".join(views.browser_evidence(status, html)),
            ),
        ]
    )
    link = views.link if html else views.mdlink
    parts.append(
        disclosure(
            "Sources for the seven tour pointers",
            views.bullet(
                [
                    link(p["title"], views.doc_url(p["source"], status["capture_revision"]))
                    for p in pointers
                ],
                html,
            ),
        )
    )
    return "\n\n".join(parts)
