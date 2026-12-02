"""Offline validation for the catalog, captured geometry, citations and generated views."""

import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

import directory
import labcheck

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def require(value, message):
    if not value:
        raise ValueError(message)


def keys(obj, required, optional=""):
    required, optional = set(required.split()), set(optional.split())
    require(isinstance(obj, dict), "Expected an object")
    require(
        required <= obj.keys() <= required | optional,
        f"Unknown or missing fields: {sorted(required - obj.keys())}, {sorted(obj.keys() - required - optional)}",
    )


def load(name):
    data, errors = labcheck.load(HERE / name)
    require(not errors, f"{name}: {errors}")
    return data


def validate_figures(looks, labs, images):
    by_file = {image["file"]: image for image in images}
    require(isinstance(looks, dict), "Expected lab figures by lab")
    require(
        {k: set(v) for k, v in looks.items()}
        == {"lab-1": set("6789") | {"11"}, "lab-2": set("12345678")},
        "Missing Studio lab figures",
    )
    for lab, steps in looks.items():
        for step, groups in steps.items():
            require(
                1 <= int(step) <= len(labs[lab]["steps"]) and isinstance(groups, list) and groups,
                f"Invalid figure: {lab} step {step}",
            )
            for group in groups:
                keys(group, "file region controls", "compact blank")
                file, controls = group["file"], group["controls"]
                require(
                    file in by_file and isinstance(controls, list) and controls,
                    f"Invalid figure group: {file}",
                )
                require(
                    all(
                        isinstance(c, list)
                        and len(c) == 2
                        and all(isinstance(v, str) and v.strip() for v in c)
                        for c in controls
                    ),
                    f"Invalid numbered instruction in {file}",
                )
                anchors = [a for a, _ in controls]
                im = by_file[file]
                check_region(group, im, anchors, mobile="compact" not in group)
                if "compact" in group:
                    parts = group["compact"]
                    require(
                        isinstance(parts, list) and [p.get("anchor") for p in parts] == anchors,
                        f"Compact controls differ: {file}",
                    )
                    for part in parts:
                        keys(part, "anchor region", "blank")
                        check_region(part, im, [part["anchor"]], mobile=True)
                        require(
                            contains(group["region"], part["region"]),
                            f"Compact region leaves group: {file}",
                        )


def contains(outer, inner, pad=0):
    x, y, w, h = outer
    left, top, width, height = inner
    return (
        x <= left - pad
        and y <= top - pad
        and left + width + pad <= x + w
        and top + height + pad <= y + h
    )


def check_region(group, image, anchors, *, mobile):
    region = group["region"]
    file = image["file"]
    require(
        isinstance(region, list) and len(region) == 4 and all(type(v) is int for v in region),
        f"Invalid figure region: {file}",
    )
    x, _, w, h = region
    require(
        0 < w <= 1100
        and 0 < h <= 300
        and contains([0, 0, image["viewport"]["width"], image["viewport"]["height"]], region),
        f"Figure region exceeds capture or size limits: {file}",
    )
    boxes = image["boxes"] | image.get("selected_boxes", {})
    for a in anchors:
        require(
            a in boxes and contains(region, boxes[a], 8),
            f"Figure region misses padded anchor {a}: {file}",
        )
    min_width = w
    if "blank" in group:
        band = group["blank"]
        require(
            isinstance(band, list)
            and len(band) == 2
            and all(type(v) is int for v in band)
            and x < band[0] < band[1] < x + w,
            f"Invalid blank band: {file}",
        )
        for a in anchors:
            left, _, width, _ = boxes[a]
            require(
                not any(band[0] < end < band[1] for end in (left, left + width)),
                f"Blank band crosses anchor edge: {a}",
            )
        min_width -= band[1] - band[0]
    if mobile:
        require(min_width <= 340, f"Figure region too wide for phone: {file}")


def citation(source):
    keys(source, "path line snippet")
    path = (ROOT / source["path"]).resolve()
    require(path.is_relative_to(ROOT) and path.is_file(), f"Missing source: {source['path']}")
    lines = path.read_text().splitlines()
    n, snippet = source["line"], source["snippet"]
    require(
        isinstance(n, int) and n > 0 and isinstance(snippet, str) and snippet.strip(), str(source)
    )
    if n > len(lines) or snippet not in lines[n - 1]:
        matches = [i for i, line in enumerate(lines, 1) if snippet in line]
        raise ValueError(
            f"{source['path']}:{n}: {snippet!r}; current lines: {matches or 'snippet missing'}"
        )


def validate(labs, catalog, hotspots, pages, status, citations):
    keys(catalog, "studio_revision screens")
    keys(hotspots, "studio_revision images")
    keys(pages, "paths differences untoured docs a11y privacy kafka lab_cards")
    keys(
        status,
        "runs partial_runs pending studio_main capture_revision engine_docs capture guide_qa",
    )
    keys(
        status["capture"],
        "mode knowledge_assist date device_scale viewport browser screenshots bytes privacy",
    )
    keys(status["guide_qa"], "browser widths modes checks")
    for key, width in [("paths", 3), ("differences", 4), ("untoured", 2), ("docs", 2)]:
        require(
            all(
                isinstance(row, list)
                and len(row) == width
                and all(isinstance(v, str) and v for v in row)
                for row in pages[key]
            ),
            f"Invalid rows in {key}",
        )
    require(set(pages["lab_cards"]) == set(labs), "Lab descriptions mismatch")
    for card in pages["lab_cards"].values():
        keys(card, "stages learn before")
        require(
            card["before"]
            and all(
                len(card[k]) == 3 and all(isinstance(s, str) and s.strip() for s in card[k])
                for k in ("stages", "learn")
            ),
            "Incomplete lab description",
        )
    for run in status["partial_runs"]:
        keys(
            run,
            "lab through_step guide_revision date platform architecture python jdk maven observation",
        )
        require(
            run["lab"] in labs
            and isinstance(run["through_step"], int)
            and 0 < run["through_step"] < len(labs[run["lab"]]["steps"])
            and re.fullmatch(r"[0-9a-f]{40}", run["guide_revision"])
            and all(
                isinstance(v, str) and v.strip() for k, v in run.items() if k != "through_step"
            ),
            "Invalid partial lab run",
        )
    for row in status["runs"]:
        keys(
            row,
            "lab date platform architecture python jdk maven browser studio engine profile result actions calls credit guide_revision guide_basis",
        )
        require(
            row["lab"] in labs
            and row["credit"]
            and row["guide_basis"]
            and (
                row["guide_revision"] is None
                or re.fullmatch(r"[0-9a-f]{40}", row["guide_revision"])
            )
            and all(re.fullmatch(r"[0-9a-f]{40}", row[k]) for k in ("studio", "engine")),
            "Invalid lab run",
        )
    require(
        catalog["studio_revision"] == hotspots["studio_revision"] == status["capture_revision"],
        "Screen revisions differ",
    )
    refs = set()
    for name, lab in labs.items():
        errors = labcheck.check(lab)
        require(not errors, f"{name}: {errors}")
        refs.update(s["source"] for s in lab["steps"])
    require(refs == set(citations), "Lab citations differ from checked snippets")
    for ref, source in citations.items():
        require(
            ref == f"{source['path']}:{source['line']}",
            f"Citation does not match its location: {ref}",
        )
        citation(source)
    fixture = json.loads((ROOT / "tests/fixtures/guide_anchors.json").read_text())
    expected = {a for group in fixture.values() for a in group}
    used = set()
    screens = catalog["screens"]
    image_anchors = {}
    files = set()
    for image in hotspots["images"]:
        keys(image, "screen state file viewport boxes", "selected_boxes")
        for anchor, box in image.get("selected_boxes", {}).items():
            require(
                anchor in image["boxes"]
                and isinstance(box, list)
                and len(box) == 4
                and all(type(v) is int for v in box)
                and min(box[2:]) > 0
                and contains([0, 0, 1440, 900], box),
                f"Invalid selected instance of {anchor}",
            )
        key = (image["screen"], image["state"])
        file = image["file"]
        require(
            re.fullmatch(r"[a-z0-9-]+\.webp", file) and file not in files,
            "Invalid or repeated image filename",
        )
        files.add(file)
        require(
            image["viewport"] == {"width": 1440, "height": 900} and image["boxes"],
            f"Invalid viewport or empty hotspots: {file}",
        )
        for a, box in image["boxes"].items():
            require(len(box) == 4 and all(type(n) is int for n in box), f"Invalid box: {a}")
            x, y, w, h = box
            require(
                x >= 0 and y >= 0 and w > 0 and h > 0 and x + w <= 1441 and y + h <= 901,
                f"Out of bounds: {file} {a}",
            )
        image_anchors.setdefault(key, []).extend(image["boxes"])
    require(
        files == {f.name for f in (HERE / "assets/screens").iterdir() if f.is_file()},
        "Missing or unreferenced screen files",
    )
    require(
        status["capture"]["screenshots"] == len(files)
        and status["capture"]["bytes"]
        == sum((HERE / "assets/screens" / f).stat().st_size for f in files),
        "Update the capture receipt",
    )
    states = set()
    for screen_key, screen in screens.items():
        keys(
            screen,
            "step_id app_type route template title purpose before done next states tour elements mistakes lab_steps notes sources",
        )
        require(
            screen["route"].startswith("/") and (ROOT / screen["template"]).is_file(), screen_key
        )
        require(
            not screen["next"] or screen["next"] in screens, f"Broken next screen: {screen_key}"
        )
        for source in screen["sources"]:
            citation(source)
        ids = []
        for element in screen["elements"]:
            keys(
                element,
                "id anchor label kind tip explain enter effect errors when sources",
                "repeats name",
            )
            require(
                all(
                    isinstance(element[key], str) and element[key].strip()
                    for key in ("id", "anchor", "label", "kind", "tip", "explain", "effect")
                ),
                "Empty element field",
            )
            a = element["id"]
            require(a in expected, f"Unknown anchor: {a}")
            ids.append(a)
            used.add(a)
            keys(element["enter"], "format example required author", "required_in_labs")
            if "required_in_labs" in element["enter"]:
                require(
                    element["enter"]["required_in_labs"] in ([1], [2], [1, 2])
                    and not element["enter"]["required"],
                    "Invalid lab requirement",
                )
            require(
                isinstance(element["enter"]["required"], bool)
                and element["enter"]["author"] in ("studio", "user"),
                f"Invalid input ownership: {a}",
            )
            keys(element["when"], "app_types ka mode flags patterns")
            require(
                element["when"]["ka"] in ("off", "on", "any")
                and element["when"]["mode"] in ("local", "shared", "any"),
                a,
            )
            require(element["anchor"] == '[data-ef-guide="' + a + '"]', f"Selector mismatch: {a}")
            require(
                0 < len(element["tip"]) <= 140 and not re.search(r"[<>]|\*\*|`", element["tip"]),
                f"Invalid tip (plain text, 1–140 characters): {a}",
            )
            require(element["sources"], f"No sources for {a}")
            for source in element["sources"]:
                citation(source)
            for error in element["errors"]:
                keys(error, "message fix")
            contract = fixture[a.split(".")[0]][a]
            require(
                element.get("repeats", False) == contract.get("repeats", False),
                f"Repeat mismatch: {a}",
            )
        require(
            set(ids) == set(screen["tour"]) and len(ids) == len(set(ids)) == len(screen["tour"]),
            f"Invalid tour: {screen_key}",
        )
        visible = set()
        for state in screen["states"]:
            keys(state, "id title anchors")
            key = (screen_key, state["id"])
            require(key not in states and set(state["anchors"]) <= set(ids), f"Bad state: {key}")
            states.add(key)
            require(
                Counter(state["anchors"]) == Counter(image_anchors.get(key, [])),
                f"Capture does not cover state: {key}",
            )
            visible.update(state["anchors"])
        conditional = {
            e["id"] for e in screen["elements"] if e["when"]["patterns"] == ["request-reply"]
        }
        require(
            visible | conditional == set(ids) and not visible & conditional,
            f"Missing or unexpected conditional hotspot: {screen_key}",
        )
    elements = [e for s in catalog["screens"].values() for e in s["elements"]]
    for label, phrases in (
        ("what to enter", [e["enter"]["format"] for e in elements]),
        ("effect", [e["effect"] for e in elements]),
    ):
        repeated = [phrase for phrase, count in Counter(phrases).items() if count > 5]
        require(not repeated, f"Repeated {label}: {repeated}")
    for key, s in catalog["screens"].items():
        names = [e.get("name", e["label"]).casefold() for e in s["elements"]]
        require(len(names) == len(set(names)), f"Duplicate control name on {key}")
    require(states == set(image_anchors), "Unexpected capture state")
    require(used == expected, f"Uncatalogued fixture values: {expected - used}")


class ReaderMarkup(HTMLParser):
    """Inspect text nodes and complete links, including initially hidden guide pages."""

    def __init__(self, filename):
        super().__init__()
        self.filename = filename
        self.skip = []
        self.link = None
        self.sr = False
        self.decorative = False
        self.marker = False
        self.new_tab_text = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("script", "style") or (tag == "pre" and "data-tpl" in attrs):
            self.skip.append(tag)
        if tag == "a" and re.match(r"https?://", attrs.get("href", ""), re.I):
            self.link = attrs["href"]
            self.marker = False
            self.new_tab_text = []
            require(
                attrs.get("target") == "_blank"
                and {"noopener", "noreferrer"} <= set(attrs.get("rel", "").split()),
                f"{self.filename}: unsafe external link {self.link}",
            )
        if self.link and tag == "span":
            self.sr = "sr-only" in attrs.get("class", "").split()
            self.decorative = attrs.get("aria-hidden") == "true"

    def handle_endtag(self, tag):
        if self.skip and self.skip[-1] == tag:
            self.skip.pop()
        if self.link and tag == "a":
            require(
                self.marker and "(opens in a new tab)" in "".join(self.new_tab_text),
                f"{self.filename}: external link lacks a new-tab indicator: {self.link}",
            )
            self.link = None
        if tag == "span":
            self.sr = self.decorative = False

    def handle_data(self, data):
        if not self.skip:
            require(
                not re.search(r"\{\{[A-Z][A-Z0-9_]*\}\}", data),
                f"{self.filename}: visible placeholder {data[:90]}",
            )
        if self.link:
            if self.sr:
                self.new_tab_text.append(data)
            elif self.decorative and "↗" in data:
                self.marker = True


def reader_markup(outputs):
    for name, body in outputs.items():
        if name.endswith(".html"):
            parser = ReaderMarkup(name)
            parser.feed(body)
            parser.close()
        if name.endswith(".md"):
            outside = re.sub(r"```(?:text|sh)\n.*?\n```", "", body, flags=re.S)
            require(
                not re.search(r"\{\{[A-Z][A-Z0-9_]*\}\}", outside), f"{name}: visible placeholder"
            )


class ParityParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.names = []
        self.commands = []
        self.lines = []
        self.active = None
        self.depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "data-tpl" in attrs:
            self.commands.append((attrs["id"], attrs["data-tpl"]))
        if tag == "li" and "data-step" in attrs:
            self.names.append("step-" + attrs["data-step"])
        if tag == "details" and "data-element" in attrs:
            self.names.append(attrs["data-element"])
        if self.active is not None:
            self.depth += 1
        elif tag == "div" and attrs.get("class") == "see":
            self.active = []
            self.depth = 1

    def handle_endtag(self, tag):
        if self.active is not None:
            self.depth -= 1
            if self.depth == 0:
                self.lines.append("".join(self.active).removeprefix("You should see"))
                self.active = None

    def handle_data(self, data):
        if self.active is not None:
            self.active.append(data)


def unformat(value):
    return re.sub(r"\{\{([A-Z0-9_]+)\}\}", r"\1", value.replace("**", "").replace("`", ""))


def parity(outputs, labs, screens):
    combined = ParityParser()
    combined.feed(outputs["index.html"])
    for key, screen in screens.items():
        md = outputs["md/" + key.replace("/", "-") + ".md"]
        for a in screen["tour"]:
            anchor = key.replace("/", "-") + "--" + a
            require(
                combined.names.count(anchor) == 1 and md.count(f'<a id="{anchor}"></a>') == 1,
                f"Element parity: {anchor}",
            )
    for key, lab in labs.items():
        doc = ParityParser()
        doc.feed(outputs[key + ".html"])
        md = outputs["md/" + key + ".md"]
        commands = [
            (f"cmd-{n}-{i}", "\n".join(c["lines"]))
            for n, step in enumerate(lab["steps"], 1)
            for i, c in enumerate(step["commands"])
        ]
        require(sorted(doc.commands) == sorted(commands), f"HTML command parity: {key}")
        require(
            re.findall(r"```(?:sh|text)\n(.*?)\n```", md, re.S) == [c for _, c in commands],
            f"Markdown command parity: {key}",
        )
        require(doc.names == re.findall(r'<a id="(step-\d+)"></a>', md), f"Step parity: {key}")
        checkpoints = [unformat(s["see"]) for s in lab["steps"]]
        require(
            doc.lines == checkpoints
            and [unformat(s) for s in re.findall(r"^\*\*You should see\*\* (.+)$", md, re.M)]
            == [unformat(directory.reader_text(st["see"])) for st in lab["steps"]],
            f"Checkpoint parity: {key}",
        )
