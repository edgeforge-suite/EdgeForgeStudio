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
import directory
import illustrations
import lab_render
import shell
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
    scripts = [(src / "navigation.js").read_text(), (src / "glossary.js").read_text()]
    data = {
        "search-index": json_html(entries),
        "guide-glossary": json_html(checks.load("content/glossary.json")),
    }
    style += (src / "suite.css").read_text() + (src / "directories.css").read_text()
    if config is not None:
        scripts.append((src / "guide.js").read_text())
        data["guide-config"] = config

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
    top = shell.header(mark)
    foot = shell.footer()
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


def lab_status(lab, runs):
    """Say who ran the lab and how: by following this guide, or by script before it existed."""
    passed = [r for r in runs if r["lab"] == lab and r["result"].lower() == "passed"]
    followed = [r for r in passed if r["guide_revision"]]
    scripted = [r for r in passed if not r["guide_revision"]]

    def names(group):
        found = []
        for run in group:
            name = directory.platform_name(run["platform"])
            if name not in found:
                found.append(name)
        return " and ".join(found)

    def when(group):
        return ", ".join(sorted({directory.friendly_date(r["date"]) for r in group}))

    if not passed:
        return "No run recorded", False, "No passing run is recorded for this lab yet."
    if followed:
        observations = {}
        for run in followed:
            observations.setdefault(run["credit"], []).append(run)
        detail = " ".join(
            f"{credit} on {names(group)}, {when(group)}." for credit, group in observations.items()
        )
        if scripted:
            detail += f" The same flow also passed in the maintainers’ scripted runs on {names(scripted)}."
        return "Followed from this guide", True, detail
    return (
        "Not yet followed from this guide",
        False,
        f"The same flow passed in the maintainers’ scripted runs on {names(scripted)}, before this guide was written.",
    )


def lab_status_html(lab, runs):
    label, ok, detail = lab_status(lab, runs)
    kind = "ok" if ok else "pending"
    return f'<span class="run-badge {kind}">{escape(label)}</span> {escape(detail)}'


def lab_status_md(lab, runs):
    label, _, detail = lab_status(lab, runs)
    return f"**{label}.** {detail}"


def lab_screen(key, n, screens):
    ref = f"{key}#step-{n}"
    return next(
        (k for k, s in screens.items() if ref in s["lab_steps"]),
        "crud/export-build-run" if (key, n) == ("lab-1", 11) else None,
    )


def lab_md(key, lab, pages, citations, status, screens, looks, art):
    info = lab["lab"]
    text = [
        "# " + info["title"],
        "[Guide home](../README.md) · [Tested setups](versions.md)",
        info["goal"],
        lab_status_md(key, status["runs"]) + " [How this lab was tested](versions.md)",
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
        text.extend(
            [
                f'<a id="step-{n}"></a>',
                f"## {n}. {step['title']}",
                *[p.replace("Lab 1 Step 5", "[Lab 1 Step 5](lab-1.md#step-5)") for p in step["do"]],
            ]
        )
        if items := looks.get(key, {}).get(str(n)):
            text.append(art.look(items, key, n, False))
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
        if key == "lab-1" and n in (5, 7, 9):
            text.append(
                {
                    5: "Keep the folder path printed before Studio starts. Use it for STATE_DIR in steps 7 and 11.",
                    7: "Use the one folder name printed by ls for WORKSPACE_NAME. Your full Output Path is STATE_DIR/workspaces/WORKSPACE_NAME/output.",
                    9: "Read APP_PORT from the Local app base URL and use it in steps 10 and 11.",
                }[n]
            )
        text.extend([*step.get("after", []), "**You should see** " + step["see"], "**If not**"])
        for issue in step["ifnot"]:
            fix = issue["fix"]
            if isinstance(fix, dict):
                fix = " · ".join(k + ": " + val for k, val in fix.items())
            text.append("- " + issue["symptom"] + " — " + fix)
        dest = lab_screen(key, n, screens)
        text += [
            (v.mdlink(screens[dest]["title"], v.screen_url(dest, False)) + " · " if dest else "")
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
    art = illustrations.Illustrations(images, screens)
    looks = checks.load("content/look-for.json")
    checks.validate_figures(looks, labs, images)

    glossary = checks.load("content/glossary.json")
    forms = set()
    for term in glossary:
        checks.keys(term, "label forms definition")
        checks.require(
            isinstance(term["label"], str)
            and term["label"].strip()
            and isinstance(term["definition"], str)
            and term["definition"].strip()
            and isinstance(term["forms"], list)
            and term["forms"],
            "Empty glossary entry",
        )
        for form in term["forms"]:
            checks.require(
                isinstance(form, str)
                and re.fullmatch("[a-z]+(?: [a-z]+)*", form)
                and form not in forms,
                "Invalid or duplicate glossary form",
            )
            forms.add(form)
    pointers = checks.load("content/showcase.json")
    checks.require(
        [p["screen"] for p in pointers] == list(k for k in screens if k.startswith("crud/"))[1:],
        "Showcase step order",
    )
    for pointer in pointers:
        checks.keys(pointer, "screen title description source file anchor region")
        checks.require(
            art.images[pointer["file"]]["screen"] == pointer["screen"]
            and pointer["anchor"] in art.images[pointer["file"]]["boxes"],
            "Tour preview capture mismatch",
        )
        rx, ry, rw, rh = pointer["region"]
        ax, ay, aw, ah = art.images[pointer["file"]]["boxes"][pointer["anchor"]]
        checks.require(
            all(isinstance(n, int) for n in pointer["region"])
            and 0 <= rx
            and 0 <= ry
            and rx + rw <= 1440
            and ry + rh <= 900
            and 0 < rw <= 290
            and 0 < rh <= 140
            and rx < ax + aw
            and ax < rx + rw
            and ry < ay + ah
            and ay < ry + rh,
            "Tour preview region must be a readable slice that overlaps its anchor",
        )
        checks.citation(pointer["source"])

    def add_entry(label, text, url, group="Screens & controls"):
        search.append({"label": label, "text": label + ". " + text, "href": url, "group": group})

    def add_page(key, title, html, markdown, styled_title=False):
        h = "" if styled_title else directory.heading(title, directory.PURPOSES[key])
        hidden = "" if key == "home" else " hidden"
        panels.append(f'<section id="{key}" data-page{hidden}>{h}{html}</section>')
        if markdown is not None:
            out["md/" + key + ".md"] = (
                f"# {title}\n\n[Guide home](../README.md)\n\n" + markdown + "\n"
            )
        if key in {"screens", "versions", "captures", "home"}:
            add_entry(title, title, "index.html#" + key)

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

    add_page(
        "home",
        "From reviewed contracts to a running Spring Boot app.",
        shell.home(pages, art, docs(True), pointers, glossary),
        None,
        True,
    )
    mdhome = [
        "# From reviewed contracts to a running Spring Boot app.",
        "[Start Lab 1: run the sample →](md/lab-1.md)",
        "Python 3.11 · JDK 17 · Maven 3.9+ · macOS or Linux",
        "## Studio in seven steps",
        "The numbers match Studio’s step rail. Step 1 is "
        + v.mdlink("Project Setup", "md/crud-project-setup.md")
        + ".",
        *[
            f"Step {n}. "
            + v.mdlink(p["title"], "md/" + v.slug(p["screen"]) + ".md")
            + " — "
            + p["description"]
            for n, p in enumerate(pointers, 2)
        ],
        "## Studio in 60 seconds",
        "Bring your API contract and sample request and response bodies. Review fields, mappings and rules. The Engine generates a standalone Spring Boot app. You add the business logic.",
        "### Glossary",
        *[f"**{t['label']}** — {t['definition']}" for t in glossary],
        "[Compare the two labs](md/labs.md)",
        "## Already in Studio? Find a control",
        "[Find a control in the interactive guide](index.html#search)",
    ]
    mdhome.extend(
        v.mdlink(label, "md/" + target + ".md") + " — " + desc
        for label, target, desc in pages["paths"][1:]
    )
    mdhome.extend(
        [
            "## Related documents",
            docs(False),
            "[Tested setups and accessibility](md/versions.md)",
        ]
    )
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

    add_page(
        "screens",
        "Studio screens",
        directory.screens_index(screens, images, pages),
        screen_list(False),
    )
    add_page(
        "labs",
        "Labs",
        directory.labs_index(labs, pages["lab_cards"], True),
        directory.labs_index(labs, pages["lab_cards"], False),
    )
    for k, s in screens.items():
        group = s["app_type"]
        parent = [("Studio screens", "#screens")]
        if group in directory.GROUPS:
            parent.append((directory.GROUPS[group], "#screens-" + group))
        menu, pager = directory.screen_navigation(k, screens)
        body = art.tour(k, s, status, pages)
        header = directory.heading(s["title"], s["purpose"], parent)
        rendered = (
            '<div class="screen-layout">'
            + '<div class="screen-main"><a hidden class="lab-return"></a>'
            + header
            + menu
            + body
            + pager
            + "</div></div>"
        )
        add_page(
            v.slug(k),
            s["title"],
            rendered,
            v.screen_markdown(k, s, pages, status, images, screens),
            True,
        )
        add_entry(s["title"], s["purpose"], "index.html#" + v.slug(k))
        for e in s["elements"]:
            add_entry(
                e.get("name", e["label"]) + " · " + s["title"],
                e["tip"] + " " + e["effect"],
                "index.html#" + v.slug(k) + "--" + e["id"],
            )
    add_page(
        "troubleshooting",
        "Troubleshooting",
        directory.troubleshooting(labs, screens),
        directory.reader_text(v.troubleshoot(labs, screens, False)),
    )
    add_page(
        "versions",
        "Tested setups",
        directory.tested(status, pages, pointers, True),
        directory.tested(status, pages, pointers, False),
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
        shell.search_form("search-again", "Search the guide", "results-q")
        + '<p id="result-count"></p><div id="results" class="search-results"></div>',
        None,
    )
    for key, lab in labs.items():
        add_entry(lab["lab"]["title"], lab["lab"]["goal"], key + ".html", "Lab steps")
        for n, step in enumerate(lab["steps"], 1):
            add_entry(
                "Lab {} · Step {} · {}".format(lab["lab"]["number"], n, step["title"]),
                " ".join(
                    [
                        *step["do"],
                        step["see"],
                        *(line for command in step["commands"] for line in command["lines"]),
                    ]
                ),
                f"{key}.html#step-{n}",
                "Lab steps",
            )
            for i, issue in enumerate(step["ifnot"], 1):
                fix = issue["fix"]
                if isinstance(fix, dict):
                    fix = " ".join(fix.values())
                add_entry(
                    issue["symptom"].replace(chr(96), ""),
                    fix.replace(chr(96), ""),
                    f"{key}.html#fix-{n}-{i}",
                    "Troubleshooting",
                )
    out["index.html"] = document(
        "Guide home",
        '<main id="main" class="guide-wrap">' + "\n".join(panels) + "</main>",
        search,
        css + art.css,
    )
    for key, lab in labs.items():

        def screen_link(n, lab_id=key):
            dest = lab_screen(lab_id, n, screens)
            if not dest or str(n) in looks.get(lab_id, {}):
                return ""
            return (
                v.link(screens[dest]["title"], f"index.html?from={lab_id}-step-{n}#" + v.slug(dest))
                + " · "
            )

        def source_link(ref):
            return v.sources([citations[ref]], status["capture_revision"], True)

        extra = v.differences(pages, True) if key == "lab-2" else ""
        body, config = lab_render.render(
            lab,
            screen_link,
            source_link,
            extra,
            lab_status_html(key, status["runs"]),
            looks.get(key, {}),
            art,
        )
        out[key + ".html"] = document(lab["lab"]["title"], body, [], art.css, config)
        out["md/" + key + ".md"] = lab_md(key, lab, pages, citations, status, screens, looks, art)
    for name, body in out.items():
        if name.endswith(".md"):
            blocks = re.split(r"(```(?:text|sh)\n.*?\n```)", body, flags=re.S)
            out[name] = "".join(
                block if i % 2 else directory.reader_text(block) for i, block in enumerate(blocks)
            )
    checks.parity(out, labs, screens)
    checks.reader_markup(out)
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
