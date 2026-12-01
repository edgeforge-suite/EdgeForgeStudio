"""Build the Studio guide from its JSON sources without network or third-party packages."""

import argparse
import base64
import hashlib
import json
import re
import shutil
import sys
from html import escape
from pathlib import Path

import checks
import lab_render
import views as v

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def digest(text):
    return "sha256-" + base64.b64encode(hashlib.sha256(text.encode()).digest()).decode()


def json_html(value):
    return json.dumps(value, ensure_ascii=True, separators=(",", ":")).replace("<", r"\u003c")


def document(title, body, entries, marker_css, config=None):
    src = HERE / "src"

    def font(match):
        encoded = base64.b64encode((src / match[1]).read_bytes()).decode()
        return f"url(data:font/woff2;base64,{encoded})"

    style = re.sub(r'url\("(fonts/[^"]+)"\)', font, (src / "guide.css").read_text())
    style += (src / "reference.css").read_text() + "\n" + "\n".join(marker_css)
    scripts = [(src / "navigation.js").read_text()]
    data = {"search-index": json_html(entries)}
    reset = ""
    if config is not None:
        scripts.append((src / "guide.js").read_text())
        data["guide-config"] = config
        reset = lab_render.RESET
    js_hashes = " ".join("'" + digest(t) + "'" for t in [*scripts, *data.values()])
    policy = (
        f"default-src 'none'; script-src {js_hashes}; style-src '{digest(style)}'; "
        "font-src data:; img-src 'self' data:; connect-src 'none'; object-src 'none'; "
        "base-uri 'none'; form-action 'none'"
    )
    icon = base64.b64encode((ROOT / "app/static/favicon.svg").read_bytes()).decode()
    mark = re.search(
        r'<svg class="sidebar-brand-mark".*?</svg>',
        (ROOT / "app/templates/base.html").read_text(),
        re.S,
    )[0]
    top = (
        f'<a class="skip" href="#main">Skip to content</a><nav class="guide-bar" aria-label="Guide"><div>'
        f'<a class="guide-brand" href="index.html#home">{mark}<span>Edge<em>Forge</em> Studio Guide</span></a>'
        '<a href="index.html#screens">Screens</a><a href="index.html#versions">Test status</a>'
        '<form id="search-form" role="search"><label class="sr-only" for="q">Search the guide</label>'
        '<input id="q" type="search" placeholder="Search the guide" required><button>Search</button></form>'
        f"{reset}</div></nav>"
    )
    foot = (
        '<footer class="guide-footer"><a href="index.html#home">Guide home</a>'
        '<a href="index.html#troubleshooting">Troubleshooting</a>'
        '<button class="print-button" type="button" data-print>Print this page</button></footer>'
        '<div class="sr-only" role="status" id="guide-status"></div><div class="sr-only" role="status" id="announce"></div>'
    )
    blobs = "".join(
        f'<script id="{k}" type="application/json">{d}</script>' for k, d in data.items()
    )
    code = "".join(f"<script>{script}</script>" for script in scripts)
    return (
        f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{policy}">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{escape(title)} · EdgeForge Studio Guide</title><link rel="icon" href="data:image/svg+xml;base64,{icon}">'
        f"<style>{style}</style></head><body>{top}{body}{foot}{blobs}{code}</body></html>\n"
    )


def lab_screen(key, n, screens):
    ref = f"{key}#step-{n}"
    return next(
        (k for k, s in screens.items() if ref in s["lab_steps"]),
        "shared/shell" if n <= 6 else "crud/export-build-run",
    )


def lab_md(key, lab, pages, citations, status, screens):
    info = lab["lab"]
    text = [
        "# " + info["title"],
        "[Guide home](../README.md) · [Run records](versions.md)",
        info["goal"],
        "## Before you start",
        v.bullet(info["before"], False),
        "## Setup",
        "In the commands below, substitute your own values for the double-braced names. Use the interactive guide to fill and quote these for you.",
        v.table(
            ["Name", "Meaning", "Default"],
            [
                [s["key"], s["label"] + ". " + s["help"], s["default"] or "Set this value"]
                for s in lab["setup"]
            ],
            False,
        ),
        v.bullet([k + " = " + val for k, val in lab["derived"].items()], False),
        "A checkpoint records your own observation.",
    ]
    for n, step in enumerate(lab["steps"], 1):
        text.extend([f'<a id="step-{n}"></a>', f"## {n}. {step['title']}", *step["do"]])
        for cmd in step["commands"]:
            if cmd.get("intro"):
                text.append(cmd["intro"])
            text.append("**" + cmd["label"] + "**")
            fence = chr(96) * 3
            text.append(
                fence
                + ("text" if cmd["mode"] == "plain" else "sh")
                + "\n"
                + "\n".join(cmd["lines"])
                + "\n"
                + fence
            )
        text.extend([*step.get("after", []), "**You should see** " + step["see"], "**If not**"])
        for issue in step["ifnot"]:
            fix = issue["fix"]
            if isinstance(fix, dict):
                fix = " · ".join(k + ": " + val for k, val in fix.items())
            text.append("- " + issue["symptom"] + " — " + fix)
        dest = lab_screen(key, n, screens)
        text += [
            v.mdlink(screens[dest]["title"], v.screen_url(dest, False))
            + " · "
            + v.sources([citations[step["source"]]], status["capture_revision"], False)
        ]
    text += ["## What you learned", info["learned"]]
    if key == "lab-2":
        text.append(v.differences(pages, False))
    return "\n\n".join(text) + "\n"


def inventory(screens, images, html):
    rows = []
    for key, s in screens.items():
        for st in s["states"]:
            files = [
                img["file"] for img in images if (img["screen"], img["state"]) == (key, st["id"])
            ]
            a = v.link if html else v.mdlink
            rows.append(
                [
                    a(s["title"], v.screen_url(key, html)),
                    s["app_type"],
                    str(len(s["tour"])),
                    st["title"],
                    " · ".join(
                        a(f, ("" if html else "../") + "assets/screens/" + f) for f in files
                    ),
                ]
            )
    return v.table(["Screen", "App type", "Elements", "State", "Screenshot files"], rows, html)


def build():
    labs = {key: checks.load(f"content/{key}.json") for key in ("lab-1", "lab-2")}
    pages = checks.load("content/pages.json")
    catalog, hotspots, status, citations = (
        checks.load("data/" + name + ".json")
        for name in ("ui-catalog", "hotspots", "test-status", "citations")
    )
    checks.validate(labs, catalog, hotspots, pages, status, citations)
    screens, images = catalog["screens"], hotspots["images"]
    out, panels, search, css = {}, [], [], []

    def add_entry(label, text, url):
        search.append({"label": label, "text": label + " " + text, "href": url})

    def add_page(key, title, html, markdown, styled_title=False):
        h = "" if styled_title else f'<h1 tabindex="-1">{escape(title)}</h1>'
        hidden = "" if key == "home" else " hidden"
        panels.append(f'<section id="{key}" data-page{hidden}>{h}{html}</section>')
        if markdown is not None:
            out["md/" + key + ".md"] = (
                f"# {title}\n\n[Guide home](../README.md)\n\n" + markdown + "\n"
            )
        add_entry(title, re.sub("<[^>]+>", " ", html), "index.html#" + key)

    def docs(html):
        a = v.link if html else v.mdlink
        links = [
            a(label, v.STUDIO + status["studio_main"] + "/" + path) for label, path in pages["docs"]
        ]
        links.extend(
            a(label, v.ENGINE + status["engine_docs"] + "/docs/" + p + ".md")
            for label, p in [("Engine glossary", "glossary"), ("Engine quickstart", "quickstart")]
        )
        return v.bullet(links, html)

    cards = []
    mdhome = [
        "# EdgeForge Studio User Guide",
        "[Interactive guide](index.html) · [Versions and test status](md/versions.md)",
    ]
    for label, target, desc in pages["paths"]:
        url = target + ".html" if target in labs else "#" + target
        cards.append(
            f'<a href="{url}"><strong>{escape(label)}</strong><span>{escape(desc)}</span></a>'
        )
        mdhome.append(v.mdlink(label, "md/" + target + ".md") + " — " + desc)
    home = (
        '<div class="home-band"><h1 tabindex="-1">EdgeForge Studio User Guide</h1>'
        "<p>Run an Account sample, author it from contracts, or look up a control while you work in Studio.</p></div>"
        '<div class="path-grid">'
        + "".join(cards)
        + "</div><h2>Related documentation</h2>"
        + docs(True)
        + v.paragraph(pages["a11y"], True)
    )
    add_page("home", "Guide home", home, None, True)
    mdhome.extend(["## Related documentation", docs(False), pages["a11y"]])
    out["README.md"] = "\n\n".join(mdhome) + "\n"

    def screen_list(html):
        chunks = []
        for kind, title in [
            ("shared", "Shared shell"),
            ("crud", "CRUD · Account Servicing"),
            ("passthrough-router", "Passthrough router · Claims Intake Router"),
            ("kafka-integration", "Kafka integration"),
        ]:
            chunks.append(v.heading(title, 2, html))
            if kind == "kafka-integration":
                chunks.append(v.paragraph(pages["kafka"], html))
            a = v.link if html else v.mdlink
            chunks.append(
                v.bullet(
                    [
                        a(s["title"], v.screen_url(k, html))
                        for k, s in screens.items()
                        if s["app_type"] == kind or (kind == "shared" and k == "shared/shell")
                    ],
                    html,
                )
            )
        chunks.extend(
            [
                v.heading("Other Studio screens", 2, html),
                *(v.paragraph(title + ". " + intro, html) for title, intro in pages["untoured"]),
                v.paragraph(
                    "Maintained packs also include Authorization Status, a CRUD project with an XML/XSD downstream interface.",
                    html,
                ),
                (v.link if html else v.mdlink)(
                    "Capture inventory", "#captures" if html else "captures.md"
                ),
            ]
        )
        return "\n\n".join(chunks)

    add_page("screens", "Studio screens", screen_list(True), screen_list(False))
    for k, s in screens.items():
        args = (k, s, pages, status, images, screens, css)
        add_page(v.slug(k), s["title"], v.screen(*args, True), v.screen(*args, False))
        for e in s["elements"]:
            add_entry(
                s["title"] + " · " + e["label"],
                e["tip"] + " " + e["effect"],
                "index.html#" + v.slug(k) + "--" + e["id"],
            )
    add_page(
        "troubleshooting",
        "Troubleshooting",
        v.troubleshoot(labs, screens, True),
        v.troubleshoot(labs, screens, False),
    )
    add_page(
        "versions",
        "Versions and test status",
        v.versions(status, pages, True),
        v.versions(status, pages, False),
    )
    add_page(
        "captures",
        "Capture inventory",
        inventory(screens, images, True),
        inventory(screens, images, False),
    )
    add_page(
        "search",
        "Search results",
        '<p id="result-count"></p><ul id="results" class="search-results"></ul>',
        None,
    )
    for key, lab in labs.items():
        add_entry(lab["lab"]["title"], lab["lab"]["goal"], key + ".html")
        for n, step in enumerate(lab["steps"], 1):
            add_entry(
                lab["lab"]["title"] + " · " + step["title"],
                " ".join(
                    [
                        *step["do"],
                        step["see"],
                        *(line for command in step["commands"] for line in command["lines"]),
                    ]
                ),
                f"{key}.html#step-{n}",
            )
    out["index.html"] = document(
        "Guide home",
        '<main id="main" class="guide-wrap">' + "\n".join(panels) + "</main>",
        search,
        css,
    )
    for key, lab in labs.items():

        def screen_link(n, lab_id=key):
            dest = lab_screen(lab_id, n, screens)
            return v.link(screens[dest]["title"], "index.html#" + v.slug(dest))

        def source_link(ref):
            return v.sources([citations[ref]], status["capture_revision"], True)

        extra = v.differences(pages, True) if key == "lab-2" else ""
        body, config = lab_render.render(
            lab,
            screen_link,
            source_link,
            extra,
            " · ".join(
                run["platform"].split(",")[0] + " " + run["result"].lower()
                for run in status["runs"]
                if run["lab"] == key
            )
            + ". See Test status for the tested tools and revisions.",
        )
        out[key + ".html"] = document(lab["lab"]["title"], body, [], [], config)
        out["md/" + key + ".md"] = lab_md(key, lab, pages, citations, status, screens)
    checks.parity(out, labs, screens)
    return out


def check_outputs(outputs, folder):
    stale = [
        name
        for name, text in outputs.items()
        if not (folder / name).is_file() or (folder / name).read_bytes() != text.encode()
    ]
    stale.extend(
        str(p.relative_to(folder))
        for p in (folder / "md").glob("*.md")
        if str(p.relative_to(folder)) not in outputs
    )
    checks.require(not stale, "Stale built files: " + ", ".join(stale))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true")
    group.add_argument("--site", type=Path)
    args = parser.parse_args()
    outputs = build()
    if args.check:
        check_outputs(outputs, HERE)
    elif args.site:
        args.site.mkdir(parents=True, exist_ok=True)
        checks.require(not any(args.site.iterdir()), "Site output folder must be empty")
        for f, text in outputs.items():
            if f.endswith(".html"):
                (args.site / f).write_bytes(text.encode())
        shutil.copytree(HERE / "assets/screens", args.site / "assets/screens")
        licenses = args.site / "licenses"
        licenses.mkdir()
        for p in (HERE / "src/fonts").glob("LICENSE-*"):
            shutil.copy2(p, licenses / p.name)
        for name in ("NOTICE", "LICENSE"):
            shutil.copy2(ROOT / name, licenses / name)
    else:
        for f, text in outputs.items():
            (HERE / f).parent.mkdir(parents=True, exist_ok=True)
            (HERE / f).write_bytes(text.encode())
    print(
        f"{len(outputs)} built files {'checked' if args.check else 'rendered'}; catalog, citations and parity passed."
    )


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
