"""Render screen cards, measured hotspots and the shared reference pages."""

from html import escape
from itertools import product

STUDIO = "https://github.com/edgeforge-suite/EdgeForgeStudio/blob/"
ENGINE = "https://github.com/edgeforge-suite/EdgeForge/blob/"


def slug(key):
    return key.replace("/", "-")


def link(label, url):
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


def screen_rail(key, screens):
    kind = key.split("/")[0]
    if kind == "shared":
        return ""
    crud = list(k for k in screens if k.startswith("crud/"))
    overrides = {
        int(s["title"][5]): k
        for k, s in screens.items()
        if k.startswith(kind + "/") and s["title"].startswith("Step ")
    }
    if kind == "kafka-integration":
        overrides[4] = kind + "/kafka-transform-mappings"
    links = []
    for n, fallback in enumerate(crud, 1):
        target = overrides.get(n, fallback)
        if (kind == "passthrough-router" and n in (4, 5)) or (
            kind == "kafka-integration" and n == 5
        ):
            item = f"<span>{n} · Not applicable</span>"
        else:
            name = screens[target]["title"].split(": ", 1)[-1]
            current = ' aria-current="step"' if target == key else ""
            item = f'<a href="#{slug(target)}"{current}>{n} · {escape(name)}</a>'
        links.append(f"<li>{item}</li>")
    return '<nav aria-label="Studio steps"><ol class="guide-rail">' + "".join(links) + "</ol></nav>"


def element_card(key, e, n, revision, html):
    eid = slug(key) + "--" + e["id"]
    entry, when = e["enter"], e["when"]
    condition = []
    if when["patterns"] == ["request-reply"]:
        condition.append("Request-reply only · not shown in this capture")
    if when["mode"] != "any":
        condition.append(when["mode"].capitalize() + " mode")
    if when["ka"] != "any":
        condition.append("Knowledge Assist " + when["ka"])
    condition.extend(when["flags"])
    badges = [
        "Required" if entry["required"] else "Optional",
        "You fill this" if entry["author"] == "user" else "Studio fills this",
    ]
    rows = [
        ("Control", e["kind"]),
        ("What to enter", entry["format"]),
        ("Example", entry["example"] or "—"),
        ("Effect", e["effect"]),
    ]
    if condition:
        rows.append(("Shown when", " · ".join(condition)))
    rows.extend(("Message and fix", f"{x['message']} → {x['fix']}") for x in e["errors"])
    label = e.get("name", e["label"])
    if when["patterns"] == ["request-reply"]:
        label += " · not shown"
    if html:
        grid = table(["Property", "Details"], [[escape(a), escape(b)] for a, b in rows], True)
        status = "".join(f'<span class="badge-guide">{escape(s)}</span>' for s in badges)
        return (
            f'<li><details id="{eid}" data-element="{eid}"><summary>{escape(label)}</summary>'
            f'<div class="card-body">{status}<p>{escape(e["explain"])}</p>{grid}'
            f"<p>{sources(e['sources'], revision, True)}</p></div></details></li>"
        )
    return "\n\n".join(
        [
            f'<a id="{eid}"></a>',
            f"### {n}. {label}",
            " · ".join(badges),
            e["explain"],
            table(["Property", "Details"], rows, False),
            sources(e["sources"], revision, False),
        ]
    )


def marker_positions(boxes):
    """Choose the best-separated point inside each measured element, including nested panels."""
    used = []
    for x, y, w, h in boxes:
        candidates = [
            (min(1419, max(21, x + w * fx)), min(879, max(21, y + h * fy)))
            for fx, fy in product((0.5, 0.12, 0.88, 0.32, 0.68), (0.5, 0.2, 0.8))
        ]

        def clearance(point):
            return min(((point[0] - px) ** 2 + (point[1] - py) ** 2 for px, py in used), default=0)

        choice = next((point for point in candidates if clearance(point) >= 46**2), None)
        choice = choice or max(candidates, key=clearance)
        used.append(choice)
        yield choice


def figure(key, s, image, state, part, labels, css):
    name = image["file"]
    boxes = image["boxes"]
    ids = [a for a in s["tour"] if a in boxes]
    caption = state["title"] + (f" · view {part}" if part else "")
    markers = []
    for a, (x, y) in zip(ids, marker_positions([boxes[a] for a in ids]), strict=True):
        number = s["tour"].index(a) + 1
        mid = f"m-{name[:-5]}-{number}"
        css.append(f"#{mid}{{left:{100 * x / 1440:.3f}%;top:{100 * y / 900:.3f}%}}")
        markers.append(
            f'<button type="button" class="spot" id="{mid}" data-card="{slug(key)}--{a}" '
            f'aria-label="{escape(str(number) + ". " + labels[a])}">{number}</button>'
        )
    alt = caption + ". Visible controls include " + ", ".join(labels[a] for a in ids) + "."
    return (
        f'<figure><figcaption>{escape(caption)}</figcaption><div class="figure-scroll" tabindex="0" '
        f'role="region" aria-label="{escape(caption)}"><div class="shot"><img width="2880" height="1800" '
        f'src="assets/screens/{name}" alt="{escape(alt)}">{"".join(markers)}</div></div></figure>'
    )


def screen(key, s, pages, status, images, screens, css, html):
    def h(title):
        return heading(title, 2, html)

    def p(value):
        return paragraph(value, html)

    a = link if html else mdlink
    prefix = "" if html else "../"
    items = [p(s["purpose"]), h("Before you start"), p(s["before"])]
    if key.startswith("kafka-"):
        items.append(callout("Kafka reference", pages["kafka"], html))
    if "uploads" in s["notes"]:
        items.append(callout("Data handling", pages["privacy"], html, warning=True))
    if "shared-build" in s["notes"]:
        items.append(
            callout(
                "Shared mode",
                "Build and Run are available in local mode. The shared-mode workspace disables these actions.",
                html,
            )
        )
    items.extend(
        callout("Authoring note", note, html)
        for note in s["notes"]
        if note not in {"uploads", "shared-build", "illustrative"}
    )
    if html:
        items.insert(0, screen_rail(key, screens))
    items.append(h("Screen tour"))
    items.append(
        p(
            "Studio main at "
            + status["studio_main"][:12]
            + ". Captured with guide anchors at "
            + status["capture_revision"][:12]
            + "."
        )
    )
    by_id = {e["id"]: e for e in s["elements"]}
    labels = {a: e["label"] for a, e in by_id.items()}
    for st in s["states"]:
        subset = [img for img in images if img["screen"] == key and img["state"] == st["id"]]
        for i, img in enumerate(subset, 1):
            if html:
                items.append(figure(key, s, img, st, i if len(subset) > 1 else None, labels, css))
            else:
                items.append(f"![{st['title']}, view {i}]({prefix}assets/screens/{img['file']})")
    cards = [
        element_card(key, by_id[a], i, status["capture_revision"], html)
        for i, a in enumerate(s["tour"], 1)
    ]
    items.extend(
        [
            h("Elements in tour order"),
            '<ol class="tour">' + "".join(cards) + "</ol>" if html else "\n\n".join(cards),
        ]
    )
    items.extend(
        [
            h("Done when"),
            p(s["done"]),
            h("Common mistakes"),
            bullet([escape(v) if html else v for v in s["mistakes"]], html),
        ]
    )
    if s["lab_steps"]:
        items += [
            h("Related lab steps"),
            bullet(
                [
                    a(ref.replace("-", " ").replace("#", " · ").capitalize(), lab_url(ref, html))
                    for ref in s["lab_steps"]
                ],
                html,
            ),
        ]
    if s["next"]:
        items.append(a("Next screen · " + screens[s["next"]]["title"], screen_url(s["next"], html)))
    items.append(sources(s["sources"], status["capture_revision"], html))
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


def versions(status, pages, html):
    parts = []
    for run in status["runs"]:
        parts += [
            heading(run["lab"].replace("-", " ").title() + " · " + run["result"], 2, html),
            table(
                ["Tested", "Value"],
                [
                    [k.title(), run[k]]
                    for k in (
                        "date",
                        "platform",
                        "architecture",
                        "python",
                        "jdk",
                        "maven",
                        "browser",
                        "studio",
                        "engine",
                        "profile",
                    )
                ],
                html,
            ),
            bullet(run["actions"], html),
            table(
                ["Method", "Path", "HTTP"],
                [[m, path, str(code)] for m, path, code in run["calls"]],
                html,
            ),
        ]
    receipt = status["capture"]
    qa = status["guide_qa"]
    parts += [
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
        heading("Not yet tested", 2, html),
        bullet(status["pending"], html),
        paragraph(pages["a11y"], html),
    ]
    return "\n\n".join(parts)
