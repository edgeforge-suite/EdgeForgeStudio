"""Exercise navigation, the seven-step overview, directory filters and run evidence."""

import json
from pathlib import Path

from playwright.sync_api import expect


def check_hero(page, width, audit):
    frame = page.locator(".studio-overview").bounding_box()
    hero = page.locator(".quiet-hero").bounding_box()
    fold = page.viewport_size["height"]
    bottom = hero["y"] + hero["height"]
    assert abs(frame["y"] + frame["height"] - bottom - (48 if width >= 1100 else 32)) < 0.1
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    if width in (390, 1280, 1440):
        assert bottom <= fold - 48 and page.locator(".seven h2").bounding_box()["y"] < fold
        for sel in (
            ".home-intro h1",
            ".home-intro > p",
            ".hero-actions a",
            ".prereq",
            ".studio-overview",
        ):
            for el in page.locator(sel).all():
                box = el.bounding_box()
                assert 0 <= box["y"] and box["y"] + box["height"] <= fold, (width, sel, box)
    chips = page.locator("figure.hero-shot ol > li")
    expect(chips).to_have_count(3)
    boxes = [chip.bounding_box() for chip in chips.all()]
    assert all(a["y"] + a["height"] <= b["y"] for a, b in zip(boxes[:-1], boxes[1:], strict=True))
    rails = page.locator(".shot-frame .rail-mark[aria-hidden=true]").all()
    assert len(rails) == 3
    for chip, rail in zip(boxes, rails, strict=True):
        highlight = rail.bounding_box()
        assert abs(chip["y"] + chip["height"] / 2 - highlight["y"] - highlight["height"] / 2) <= 2
        if width >= 1100:
            assert chip["x"] + chip["width"] <= frame["x"]
        else:
            assert highlight["x"] + highlight["width"] < chip["x"]
            assert chip["x"] + chip["width"] <= frame["x"] + frame["width"]
            assert (
                frame["y"] <= chip["y"]
                and chip["y"] + chip["height"] <= frame["y"] + frame["height"]
            )
    result = page.evaluate(audit)
    assert not result["errors"], (width, result["errors"])
    return result["checked"]


def exercise(page, start, widths, audit):
    checked = 0
    runs = json.loads((Path(__file__).resolve().parents[1] / "data/test-status.json").read_text())[
        "runs"
    ]
    for width in widths:
        page.set_viewport_size({"width": width, "height": 900 if width > 767 else 844})
        page.goto(start + "index.html")
        cards = page.locator("#home .seven li")
        expect(cards).to_have_count(7)
        expect(page.locator(".quiet-hero a")).to_have_count(2)
        expect(page.locator(".quiet-hero img")).to_have_count(1)
        assert not page.locator(".quiet-hero svg, .quiet-hero .show-dot").count()
        for n, card in enumerate(cards.all(), 2):
            expect(card.locator(".overline")).to_have_text(f"Step {n}")
            expect(card.locator("img")).to_be_visible()
            assert card.locator("img").evaluate("im=>im.width / im.naturalWidth >= 0.42")
            assert page.locator(card.locator("a").get_attribute("href")).count() == 1
        checked += check_hero(page, width, audit)
        term = page.locator("#home h1 .term")
        term.press("Enter")
        expect(page.locator("#term-definition")).to_be_visible()
        expect(page.locator("#term-definition")).to_contain_text("requests")
        term.press("Escape")
        expect(page.locator("#term-definition")).to_be_hidden()
        expect(term).to_be_focused()
        term.click()
        expect(page.locator("#term-definition")).to_be_visible()
        term.click()
        expect(page.locator("#term-definition")).to_be_hidden()
        assert page.locator(".suite-head [aria-current=page]").count() == 0
        for key, section in [
            ("labs", "labs"),
            ("screens", "screens"),
            ("troubleshooting", "troubleshooting"),
            ("versions", "versions"),
            ("crud-entity-model", "screens"),
            ("crud-project-setup", "screens"),
        ]:
            page.goto(start + "index.html#" + key)
            panel = page.locator("#" + key)
            for nav in (".nav-links", "#mobile-menu"):
                a = page.locator(nav + " [aria-current=page]")
                expect(a).to_have_count(1)
                expect(a).to_have_attribute("href", "index.html#" + section)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), (width, key)
            expect(panel.locator(".crumbs")).to_be_visible()
            for link in panel.locator(".crumbs a").all():
                assert page.locator("#" + link.get_attribute("href").split("#")[-1]).count() == 1
            assert panel.locator("h1").evaluate(
                "h=>getComputedStyle(h).outlineStyle==='none' && getComputedStyle(h).boxShadow==='none'"
            )
            if width in (320, 1440):
                result = page.evaluate(audit)
                assert not result["errors"], (width, key, result["errors"][:8])
                checked += result["checked"]
        page.goto(start + "index.html#labs")
        lab_cards = page.locator(".lab-card")
        for card in lab_cards.all():
            expect(card.locator("li")).to_have_count(3)
            expect(card.locator(".lab-flow b")).to_have_count(3)
        if width >= 768:
            a, b = [c.bounding_box() for c in lab_cards.all()]
            assert abs(a["height"] - b["height"]) < 1
            y = [link.bounding_box()["y"] for link in lab_cards.locator(".primary-btn").all()]
            assert abs(y[0] - y[1]) < 1
        if width == 1440:
            for anchor in ("crud-project-setup", "crud-entity-model"):
                page.goto(start + "index.html#" + anchor)
                panel = page.locator("#" + anchor)
                shot = panel.locator(".overview:visible").first.bounding_box()
                assert shot["width"] >= 0.6 * panel.bounding_box()["width"]
                assert not panel.locator(".screen-menu").evaluate("d=>d.open")
        page.goto(start + "index.html#screens")
        for group in ("passthrough-router", "kafka-integration", "crud"):
            page.locator(f'[data-switch="{group}"]').click()
            expect(page.locator("[data-screen-group]:visible")).to_have_attribute(
                "data-screen-group", group
            )
        page.goto(start + "index.html#troubleshooting")
        for group in ("lab-2", "screens", "lab-1"):
            page.locator(f'[data-filter="{group}"]').click()
            assert page.locator("[data-fix]:visible").count() > 0
            assert all(
                c.get_attribute("data-fix") == group
                for c in page.locator("[data-fix]:visible").all()
            )
        page.locator("#fix-query").fill("address already")
        hits = page.locator("[data-fix]:visible")
        assert hits.count() == 1
        expect(hits.first).to_contain_text("your Studio port")
        page.goto(start + "index.html#versions")
        matrix = page.locator("#versions table").nth(0)
        platforms = {(r["platform"], r["architecture"]) for r in runs}
        assert matrix.locator("tbody tr").count() == len(platforms)
        mac = matrix.locator("tbody tr").filter(has_text="macOS")
        for cell in mac.locator("td").all()[1:]:
            text = cell.inner_text()
            assert text.index("Followed this guide") < text.index("Scripted from the walkthrough")
        tools = page.locator("#versions table").nth(1)
        labels = tools.locator("tbody tr td:first-child").all_text_contents()
        assert len(set(labels)) == len(labels) == len(platforms)
        for run in runs:
            expect(tools).to_contain_text(run["browser"])
        expect(matrix).to_contain_text("Independent review run (Claude QA)")
        expect(matrix).to_contain_text("No run recorded")
        expect(page.locator("#versions table").nth(1)).to_contain_text("JDK")
        evidence = page.locator("#versions details").filter(
            has=page.get_by_text("Exact revisions, HTTP results and Stop", exact=True)
        )
        evidence.locator("summary").click()
        for phrase in ("201", "200", "404", "Stop", "Guide revision"):
            expect(evidence).to_contain_text(phrase)
        counts = []
        for lab in (1, 2):
            page.goto(start + f"lab-{lab}.html")
            followed = any(
                r["lab"] == f"lab-{lab}" and r["guide_revision"] and r["result"] == "Passed"
                for r in runs
            )
            expect(page.locator(".run-badge").first).to_have_text(
                "Followed from this guide" if followed else "Not yet followed from this guide"
            )
            counts.append(
                page.evaluate("""() => [...document.querySelectorAll(
                'a[href],button,input:not([type=hidden]),select,textarea,summary,[tabindex="0"]'
            )].filter(e=>e.checkVisibility() && !e.disabled).length""")
            )
            assert counts[-1] <= counts[0] <= 107, (width, counts)
            first_mark = page.locator("#step-1 .btn-seen")
            first_mark.click()
            expect(page.locator(".lab-context .resume")).to_have_text("Resume at step 2")
            first_mark.click()
            expect(page.locator(".lab-context .resume")).to_be_hidden()
            expect(page.locator(".step-details")).to_have_count(11 if lab == 1 else 8)
            assert page.locator(".step-ordinal").all_text_contents().count("In Studio") >= 4
            title = page.locator("#lab-title").inner_text()
            expect(page.locator(".lab-side>strong")).to_contain_text(title)
            steps = page.locator("[data-step]").all()
            for n, step in enumerate(steps, 1):
                step.evaluate("e=>e.scrollIntoView({block:'start'})")
                expect(page.locator(".lab-context strong")).to_contain_text(title)
                pos = page.locator(".step-position")
                if pos.is_visible():
                    expect(pos).to_contain_text(f"Step {n} of {len(steps)}")
                else:
                    expect(page.locator(".step-picker select")).to_have_value(str(n))
    page.set_viewport_size({"width": 1280, "height": 800})
    page.goto(start + "index.html")
    checked += check_hero(page, 1280, audit)
    return checked
