"""Exercise navigation, the seven-step overview, directory filters and run evidence."""

from playwright.sync_api import expect


def exercise(page, start, widths, audit):
    checked = 0
    for width in widths:
        page.set_viewport_size({"width": width, "height": 900 if width > 767 else 844})
        page.goto(start + "index.html")
        expect(page.locator("#home .show-chip")).to_have_count(7)
        for link in page.locator("#home .show-chip").all():
            dest = link.get_attribute("href")
            assert page.locator(dest).count() == 1
        for sel in (
            ".hero-intro h1",
            ".hero-actions .primary-btn",
            *(
                (".hero-actions .secondary-btn", ".show-browser", ".chip-7")
                if width == 1440
                else ()
            ),
        ):
            box = page.locator(sel).bounding_box()
            assert 0 <= box["y"] and box["y"] + box["height"] <= page.viewport_size["height"], (
                width,
                sel,
                box,
            )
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
        expect(page.locator(".run-card")).to_have_count(4)
        for card in page.locator(".run-card").all():
            for phrase in ("JDK", "201", "200", "404", "Stop"):
                expect(card).to_contain_text(phrase)
        for lab in (1, 2):
            page.goto(start + f"lab-{lab}.html")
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
    return checked
