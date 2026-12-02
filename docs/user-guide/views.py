"""Render screen cards, measured hotspots and the shared reference pages."""

from html import escape

STUDIO = "https://github.com/edgeforge-suite/EdgeForgeStudio/blob/"
ENGINE = "https://github.com/edgeforge-suite/EdgeForge/blob/"


def slug(key):
    return key.replace("/", "-")


def link(label, url):
    if url.startswith(("https://", "http://")):
        return (
            f'<a href="{escape(url, quote=True)}" target="_blank" rel="noopener noreferrer">{escape(label)}'
            '<span aria-hidden="true"> ↗</span><span class="sr-only"> (opens in a new tab)</span></a>'
        )
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def mdlink(label, url):
    return f"[{label}]({url})"


def table(headers, rows, html):
    if html:
        head = "".join(f'<th scope="col">{escape(s)}</th>' for s in headers)
        body = "".join("<tr>" + "".join(f"<td>{s}</td>" for s in row) + "</tr>" for row in rows)
        return f'<div class="table-scroll"><table class="guide-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'
    return "\n".join(
        "| " + " | ".join(s.replace("|", r"\|").replace("\n", " ") for s in row) + " |"
        for row in [headers, ["---"] * len(headers), *rows]
    )


def bullet(items, html):
    if html:
        return "<ul>" + "".join(f"<li>{item}</li>" for item in items) + "</ul>"
    return "\n".join("- " + s for s in items)


def heading(title, level, html):
    return f"<h{level}>{escape(title)}</h{level}>" if html else "#" * level + " " + title


def paragraph(text, html):
    return f"<p>{escape(text)}</p>" if html else text


def callout(label, text, html, warning=False):
    if html:
        style = "callout warning" if warning else "callout"
        return (
            f'<aside class="{style}"><strong>{escape(label)}</strong><p>{escape(text)}</p></aside>'
        )
    return f"> **{label}** {text}"


def doc_url(source, revision):
    return f"{STUDIO}{revision}/{source['path']}#L{source['line']}"


def sources(refs, revision, html):
    anchor = link if html else mdlink
    return " · ".join(anchor(f"{s['path']}:{s['line']}", doc_url(s, revision)) for s in refs)


def lab_url(ref, html):
    lab, sep, step = ref.partition("#")
    return lab + (".html" if html else ".md") + sep + step


def screen_url(key, html):
    return "#" + slug(key) if html else slug(key) + ".md"


def requirement(entry):
    labs = entry.get("required_in_labs", [])
    if labs:
        suffix = "Labs " if len(labs) > 1 else "Lab "
        return "Optional in Studio · required in " + suffix + " and ".join(map(str, labs))
    return "Required" if entry["required"] else "Optional"


def control_content(e):
    entry = e["enter"]
    kind = e["kind"]
    action = kind in {"link", "button", "disclosure"}
    display = kind in {"panel", "table", "status", "display", "preview", "navigation", "header"}
    badge = "Action" if action else "Display" if display else requirement(entry)
    badges = [badge]
    if not action:
        badges.append(
            "Studio fills this" if display or entry["author"] == "studio" else "You fill this"
        )
    name = e.get("name", e["label"])
    rows = []
    if name != e["label"]:
        rows.append(("Studio label", e["label"]))
    rows.append(
        (
            "What to do" if action else "What to read" if display else "What to enter",
            entry["format"],
        )
    )
    if entry["example"]:
        rows.append(("Example", entry["example"]))
    rows.append(("Effect", e["effect"]))
    when = e["when"]
    if when["patterns"] == ["request-reply"]:
        name += " · not shown"
        rows.append(("Shown when", "Choose Request-reply to see this field."))
    if when["mode"] != "any":
        rows.append(("Mode", when["mode"].capitalize()))
    if when["ka"] != "any":
        rows.append(("Knowledge Assist", when["ka"]))
    if when["flags"]:
        rows.append(("Feature flags", ", ".join(when["flags"])))
    rows.extend(("Message and fix", x["message"] + " → " + x["fix"]) for x in e["errors"])
    return name, badges, rows


def screen_notes(screen, pages, html):
    notes = []
    if "illustrative" in screen["notes"]:
        notes.append(callout("Kafka reference", pages["kafka"], html))
    if "uploads" in screen["notes"]:
        notes.append(callout("Data handling", pages["privacy"], html, warning=True))
    if "shared-build" in screen["notes"]:
        notes.append(
            callout(
                "Shared mode",
                "Build and Run are available in local mode. The shared workspace disables these actions.",
                html,
            )
        )
    notes.extend(
        callout("Authoring note", note, html)
        for note in screen["notes"]
        if note not in {"uploads", "shared-build", "illustrative"}
    )
    return notes


def screen_markdown(key, s, pages, status, images, screens):
    items = [
        s["purpose"],
        "## Before you start",
        s["before"],
        *screen_notes(s, pages, False),
        "## Screen tour",
        "Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. [Tested setups](versions.md)",
    ]
    for state in s["states"]:
        subset = [i for i in images if i["screen"] == key and i["state"] == state["id"]]
        items.extend(
            f"![{state['title']}, view {n}](../assets/screens/{im['file']})"
            for n, im in enumerate(subset, 1)
        )
    items.append("## Controls on this screen")
    elements = {e["id"]: e for e in s["elements"]}
    for n, anchor in enumerate(s["tour"], 1):
        e = elements[anchor]
        name, badges, details = control_content(e)
        items.extend(
            [
                f'<a id="{slug(key)}--{anchor}"></a>',
                f"### {n}. {name}",
                " · ".join(badges),
                e["tip"],
            ]
        )
        if e["explain"] != e["tip"]:
            items.append(e["explain"])
        items.extend(
            [
                table(["Property", "Details"], details, False),
                sources(e["sources"], status["capture_revision"], False),
            ]
        )
    items.extend(["## Done when", s["done"], "## Common mistakes", bullet(s["mistakes"], False)])
    if s["lab_steps"]:
        items.extend(
            [
                "## Related lab steps",
                bullet(
                    [
                        mdlink(
                            ref.replace("lab-", "Lab ").replace("#step-", " · Step "),
                            lab_url(ref, False),
                        )
                        for ref in s["lab_steps"]
                    ],
                    False,
                ),
            ]
        )
    if s["next"]:
        items.append(
            mdlink("Next screen · " + screens[s["next"]]["title"], screen_url(s["next"], False))
        )
    items.append(sources(s["sources"], status["capture_revision"], False))
    return "\n\n".join(items)


def differences(pages, html):
    rows = pages["differences"]
    if html:
        rows = [[escape(v) for v in row] for row in rows]
    return (
        heading("Expected differences from the saved Account sample", 2, html)
        + "\n\n"
        + table(["Compare", "Fresh project", "Saved project", "Reason"], rows, html)
    )


def troubleshoot(labs, screens, html):
    chunks = []
    a = link if html else mdlink
    for key, lab in labs.items():
        chunks.append(heading(lab["lab"]["title"], 2, html))
        rows = []
        for n, step in enumerate(lab["steps"], 1):
            for issue in step["ifnot"]:
                fix = issue["fix"]
                if isinstance(fix, dict):
                    fix = " · ".join(k + ": " + v for k, v in fix.items())

                def clean(text):
                    return escape(text.replace("**", "").replace(chr(96), "")) if html else text

                rows.append(
                    [
                        clean(issue["symptom"]),
                        clean(fix),
                        a(f"Step {n}", lab_url(f"{key}#step-{n}", html)),
                    ]
                )
        chunks.append(table(["If you see this", "What to do", "Lab step"], rows, html))
    for key, s in screens.items():
        rows = []
        for e in s["elements"]:
            for err in e["errors"]:
                dest = screen_url(key, html)
                dest = (dest + "--" if html else dest + "#" + slug(key) + "--") + e["id"]
                rows.append(
                    [
                        escape(err["message"]) if html else err["message"],
                        escape(err["fix"]) if html else err["fix"],
                        a(e["label"], dest),
                    ]
                )
        if rows:
            chunks.extend(
                [
                    heading(s["title"], 2, html),
                    table(["Studio message", "Fix", "Control"], rows, html),
                ]
            )
    return "\n\n".join(chunks)


def browser_evidence(status, html):
    receipt = status["capture"]
    qa = status["guide_qa"]
    return [
        heading("Browser and capture checks", 2, html),
        paragraph(
            f"{receipt['screenshots']} WebP screenshots, {receipt['bytes']:,} bytes, at 1440 × 900 and device scale 2. {receipt['privacy']}",
            html,
        ),
        paragraph(
            qa["browser"]
            + " · "
            + ", ".join(qa["modes"])
            + " · widths "
            + ", ".join(map(str, qa["widths"]))
            + " px.",
            html,
        ),
        bullet(qa["checks"], html),
        heading("Screen reference revisions", 2, html),
        paragraph(
            f"Studio main at {status['studio_main']}. The released v5.0.0 screens differ in the A2 brand panel and favicon. Capture revision {status['capture_revision']} also adds guide attributes across templates and the Entity Model script.",
            html,
        ),
    ]
