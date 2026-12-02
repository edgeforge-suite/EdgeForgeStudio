"""Render guide illustrations exclusively from measured boxes in the existing captures."""

import re
from collections import defaultdict
from html import escape

import directory
import views

SPOTLIGHT_HEIGHT = 148
SPOTLIGHT_PAD = 16


class Illustrations:
    def __init__(self, images, screens):
        self.images = {i["file"]: i for i in images}
        self.screens = screens
        self.css = []
        self.count = 0

    def name(self, file, anchor):
        screen = self.screens[self.images[file]["screen"]]
        element = next(e for e in screen["elements"] if e["id"] == anchor)
        return element.get("name", element["label"])

    def crop(self, file, numbered, *, compact=False, badges=True):
        """Clip the original image with a lower pixel-scale bound, including on narrow phones."""
        image = self.images[file]
        boxes = [image["boxes"][anchor] for _, anchor in numbered]
        left = max(0, min(x for x, y, w, h in boxes) - 38)
        top = max(0, min(y for x, y, w, h in boxes) - 42)
        right = min(1440, max(x + w for x, y, w, h in boxes) + 20)
        bottom = min(900, max(y + h for x, y, w, h in boxes) + 17)
        if len(numbered) == 1 and numbered[0][1] == "shell.open-project":
            top = boxes[0][1] - 13
            right = 216
            bottom = boxes[0][1] + boxes[0][3] + 13
        width = min(right - left, 520) if compact else right - left
        height = min(bottom - top, 175) if compact else bottom - top
        if len(numbered) == 1 and numbered[0][1] == "export-build-run.address":
            x, y, w, h = boxes[0]
            left, top, width, height = x - 16, y - 33, w + 32, h + 49
        self.count += 1
        ident = f"crop-{self.count}"
        # cap magnification on large monitors, preserve at least .45 CSS px per 2× image pixel
        scale = (
            f"clamp(1px,{100 / width:.6f}cqw,1.8px)"
            if badges
            else f"min(1.8px,{100 / width:.6f}cqw)"
        )
        self.css.append(
            f"#{ident}{{--u:{scale};--cw:{width};--ch:{height};--cx:{left};--cy:{top}}}"
        )
        outlines = []
        for i, ((n, _anchor), (x, y, w, h)) in enumerate(zip(numbered, boxes, strict=True)):
            self.css.append(f"#{ident}-b{i}{{--x:{x - left};--y:{y - top};--w:{w};--h:{h}}}")
            badge = f"<b>{n}</b>" if badges else ""
            if not badges:
                continue
            outlines.append(
                f'<span aria-hidden="true" class="crop-box" id="{ident}-b{i}">{badge}</span>'
            )
        alt = ", ".join(self.name(file, a) for _, a in numbered)
        return (
            f'<div class="crop-frame"><div class="crop-view" id="{ident}"><img src="assets/screens/{file}" '
            f'alt="{escape(alt)} in Studio." width="2880" height="1800">{"".join(outlines)}</div></div>'
        )

    def spotlight(self, file, anchor, region):
        """Show one whole Studio component, scaled to the card and centred on a quiet stage."""
        x, y, w, h = region
        ident = "preview-" + anchor.replace(".", "-")
        # Never enlarge past 1.15x or shrink below the card width; the right edge fades out.
        cap = min(1.15, (SPOTLIGHT_HEIGHT - 2 * SPOTLIGHT_PAD) / h)
        self.css.append(
            f"#{ident}{{--x:{x};--y:{y};--w:{w};--h:{h};"
            f"--u:min({cap:.4f}px,calc((100cqw - {2 * SPOTLIGHT_PAD}px) / {w}))}}"
        )
        return (
            f'<div class="tour-image" id="{ident}"><div class="tour-slice"><div class="tour-clip"><img src="assets/screens/{file}" '
            f'alt="{escape(self.name(file, anchor))} in Studio" width="2880" height="1800"></div></div></div>'
        )

    def look(self, items, lab, step, html=True):
        groups = defaultdict(list)
        instructions = []
        for n, (file, anchor, instruction) in enumerate(items, 1):
            groups[file].append((n, anchor))
            name = self.name(file, anchor)
            value = ""
            if (
                lab == "lab-1"
                and step == 7
                and anchor in ("project-setup.engine", "project-setup.output")
            ):
                is_path = anchor.endswith(".output")
                token = "OUTPUT_DIR" if is_path else "ENGINE_DIR"
                cid = "cmd-7-2" if is_path else "cmd-7-0"
                value = (
                    f'<span class="look-value" data-derived="{token}"><code data-ph="{token}"></code>'
                    f'<button type="button" class="look-copy" data-copy="{cid}">Copy</button>'
                    + (
                        '<a href="#inline-WORKSPACE_NAME" class="need-workspace">Enter your session folder ↓</a>'
                        if is_path
                        else ""
                    )
                    + "</span>"
                )
            formatted = re.sub(r"\*\*(.*?)\*\*", r"<strong>\1</strong>", escape(instruction))
            formatted = re.sub(r"`([^`]+)`", r"<code>\1</code>", formatted)
            instructions.append(
                f"<li><strong>{escape(name)}</strong> {formatted}{value}</li>"
                if html
                else f"{n}. **{name}** — {instruction}"
            )
        key = self.images[items[0][0]]["screen"]
        if not html:
            return "\n\n".join(
                [
                    "**Look for this**",
                    *([directory.PATH_NOTE] if step == 7 and lab == "lab-1" else []),
                    "\n".join(instructions),
                    " · ".join(
                        views.mdlink("Full screenshot " + str(i), "../assets/screens/" + file)
                        for i, file in enumerate(groups, 1)
                    ),
                ]
            )
        strips = []
        for file, controls in groups.items():
            if len(controls) > 1:
                strips.append('<div class="wide-crop">' + self.crop(file, controls) + "</div>")
                strips.append(
                    '<div class="narrow-crops">'
                    + "".join(self.crop(file, [c], compact=True) for c in controls)
                    + "</div>"
                )
            else:
                strips.append(self.crop(file, controls, compact=True))
        back = f"index.html?from={lab}-step-{step}#{views.slug(key)}"
        return (
            '<figure class="look"><figcaption><span class="kicker">Look for this</span> '
            f"<span>{escape(self.screens[key]['title'])}</span></figcaption>{''.join(strips)}"
            + (
                f'<p class="path-note">{directory.PATH_NOTE}</p>'
                if step == 7 and lab == "lab-1"
                else ""
            )
            + f'<ol class="look-instructions">{"".join(instructions)}</ol>'
            f'<a class="inline-link" href="{back}">Open the full screen guide <span aria-hidden="true">↗</span></a></figure>'
        )

    def tour(self, key, screen, status, pages):
        captures = [im for im in self.images.values() if im["screen"] == key]
        elements = {e["id"]: e for e in screen["elements"]}
        marks, rows = defaultdict(list), []
        for n, anchor in enumerate(screen["tour"], 1):
            e = elements[anchor]
            image = next(im for im in captures if anchor in im["boxes"])
            file = image["file"]
            x, y, w, h = image["boxes"][anchor]
            eid = views.slug(key) + "--" + anchor
            mid = "pin-" + anchor.replace(".", "-")
            self.css.append(
                f"#{mid}-box,.{mid}-box{{left:{x / 14.4:.4f}%;top:{y / 9:.4f}%;width:{w / 14.4:.4f}%;height:{h / 9:.4f}%}}"
            )
            marks[file].append(
                f'<div class="pin-box" id="{mid}-box"><button type="button" id="{mid}" aria-label="{n}. {escape(self.name(file, anchor))}" '
                f'data-control="{eid}">{n}</button></div>'
            )
            entry = e["enter"]
            name = self.name(file, anchor)
            if e["kind"] in ("button", "disclosure"):
                badge = "Action"
            elif e["kind"] in ("panel", "table", "status", "display"):
                badge = "Display"
            else:
                badge = views.requirement(entry)
            details = [
                ("What to enter", entry["format"]),
                ("Example", entry["example"]),
                ("Effect", e["effect"]),
            ]
            details.extend((error["message"], error["fix"]) for error in e["errors"])
            fields = "".join(f"<dt>{escape(k)}</dt><dd>{escape(v)}</dd>" for k, v in details if v)
            rows.append(
                f'<li><details data-capture="{file}" data-element="{eid}" id="{eid}" data-pin="{mid}"><summary><span class="row-number">{n:02}</span>'
                f'<span><strong>{escape(name)}</strong><small>{escape(e["tip"])}</small></span><span class="chev" aria-hidden="true"></span></summary>'
                f'<div class="control-detail"><div class="inline-crop">{self.crop(file, [(n, anchor)], compact=True)}</div>'
                f'<p class="tags">{badge} · {"You fill this" if entry["author"] == "user" else "Studio fills this"}</p>'
                f'<dl>{fields}</dl><p class="source-link">{views.sources(e["sources"], status["capture_revision"], True)}</p>'
                '<button type="button" class="back-shot">Back to screenshot ↑</button></div></details></li>'
            )
        scenes = []
        states = {st["id"]: st["title"] for st in screen["states"]}
        for i, image in enumerate(captures):
            file = image["file"]
            label = f"{states[image['state']]} · view {i + 1}"
            scenes.append(
                f'<div class="scene" data-scene="{file}"'
                + (" hidden" if i else "")
                + f'><div class="frame-head"><strong>{escape(label)}</strong><button type="button" data-zoom="assets/screens/{file}">View full size ↗</button></div>'
                f'<div class="overview"><img width="2880" height="1800" alt="{escape(label)} in {escape(screen["title"])}" src="assets/screens/{file}">{"".join(marks[file])}</div>'
                f'<button type="button" class="thumb-open" data-zoom="assets/screens/{file}">Open screenshot</button></div>'
            )
        selector = ""
        if len(captures) > 1:
            opts = "".join(
                f'<option value="{im["file"]}">{escape(states[im["state"]])} · view {i}</option>'
                for i, im in enumerate(captures, 1)
            )
            selector = f'<label class="capture-picker">Screenshot <select>{opts}</select></label>'
        note = (
            f'<p class="path-note">{directory.PATH_NOTE}</p>'
            if key.endswith("/project-setup")
            else ""
        )
        related = views.bullet(
            [
                views.link(
                    ref.replace("lab-", "Lab ").replace("#step-", " · Step "),
                    views.lab_url(ref, True),
                )
                for ref in screen["lab_steps"]
            ],
            True,
        )
        return (
            '<div class="inspect"><div class="scene-stack">'
            + selector
            + "".join(scenes)
            + note
            + "</div>"
            f'<div class="control-pane"><h2>Controls on this screen</h2><p class="scroll-cue">{len(rows)} controls · Scroll the list to see all</p><ol class="control-list">'
            + "".join(rows)
            + "</ol></div></div>"
            f"<h2>Before you start</h2><p>{escape(screen['before'])}</p>"
            + (
                views.callout("Data handling", pages["privacy"], True, warning=True)
                if "uploads" in screen["notes"]
                else ""
            )
            + f"<h2>Done when</h2><p>{escape(screen['done'])}</p><h2>Common mistakes</h2>"
            + views.bullet([escape(m) for m in screen["mistakes"]], True)
            + "<h2>Related lab steps</h2>"
            + related
            + '<p>Screens from Studio after v5.0.0. In v5.0.0, only the brand panel looks different. <a href="#versions">Tested setups</a></p>'
        )
