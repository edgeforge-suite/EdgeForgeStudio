"""Browser checks for the guide's reviewed design slice. No Studio state or network needed."""

import subprocess

from playwright.sync_api import expect


def check_layout(page, start, widths, contrast):
    count = 0
    for width in widths:
        page.set_viewport_size({"width": width, "height": 900})
        for path in (
            "index.html",
            "lab-1.html#step-7",
            "lab-2.html#step-1",
            "index.html#crud-project-setup",
            "index.html?q=output%20path#search",
        ):
            page.goto(start + path)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (
                width,
                path,
            )
            head = page.locator(".suite-head")
            assert head.bounding_box()["height"] <= 64
            if width in (320, 1440):
                audit = page.evaluate(contrast)
                assert not audit["errors"], (width, path, audit["errors"])
                count += audit["checked"]
            if path.startswith("lab"):
                lab1 = path.startswith("lab-1")
                assert page.locator(".step-inline input:visible").count() == (3 if lab1 else 4)
                for n in [6, 7, 8, 9, 11] if lab1 else range(1, 9):
                    step = page.locator(f"#step-{n}")
                    instructions = step.locator(".look-instructions li").count()
                    assert instructions > 0
                    assert step.locator(".look .crop-box:visible").count() == instructions
                for crop in page.locator(".look .lab-region:visible").all():
                    metrics = crop.evaluate("""e => {
                        const img=e.querySelector("img"), rect=e.getBoundingClientRect();
                        const scale=img.getBoundingClientRect().width/img.naturalWidth;
                        const marks=[...e.querySelectorAll(".crop-box")].map(m=>m.getBoundingClientRect());
                        return {scale, inside:marks.every(m=>m.left>=rect.left && m.right<=rect.right+.1
                            && m.top>=rect.top && m.bottom<=rect.bottom+.1)};
                    }""")
                    assert 0.42 <= metrics["scale"] <= 0.6251 and metrics["inside"], (
                        width,
                        path,
                        metrics,
                    )
            if "q=" in path:
                expect(page.locator("#search h1")).to_be_focused()
                snippets = page.locator("#results li p")
                assert snippets.count() >= 3
                for snippet in snippets.all():
                    expect(snippet.locator("mark")).to_have_text("output path", ignore_case=True)
            if path == "index.html" and width == 390:
                for sel in ("#home h1", "#home .primary-btn", ".prereq"):
                    rect = page.locator(sel).bounding_box()
                    assert rect["y"] + rect["height"] < 900
    return count


def check_screen(page, start, width):
    page.set_viewport_size({"width": width, "height": 900})
    page.goto(start + "lab-1.html#step-7")
    page.locator("#step-7 .inline-link").click()
    expect(page.locator("#crud-project-setup")).to_be_visible()
    card = page.locator('[data-element="crud-project-setup--project-setup.output"]')
    if width < 768:
        page.locator(".thumb-open:visible").click()
        pin = page.locator('[data-return-pin="pin-crud-project-setup--project-setup-output"]')
    else:
        pin = page.locator("#pin-crud-project-setup--project-setup-output")
    for marker in page.locator(
        (".viewer-picture" if width < 768 else ".overview") + " .pin-box button:visible"
    ).all():
        assert marker.evaluate(
            "b=>b.getBoundingClientRect().right<=b.parentElement.getBoundingClientRect().left"
        )
        box = marker.bounding_box()
        assert box["width"] >= 28 and box["height"] >= 28
    rect = pin.bounding_box()
    assert rect["width"] >= 28 and rect["height"] >= 28
    assert pin.evaluate(
        "b=>b.getBoundingClientRect().right<=b.parentElement.getBoundingClientRect().left"
    )
    before = page.evaluate("scrollY")
    pin.press("Enter")
    expect(card.locator("summary")).to_be_focused()
    assert abs(page.evaluate("scrollY") - before) <= 900
    card.locator("summary").press("Escape")
    expect(pin).to_be_focused()
    if width < 768:
        page.keyboard.press("Escape")
    page.locator(".frame-head [data-zoom]:visible").click()
    expect(page.locator("#viewer")).to_be_visible()
    page.keyboard.press("+")
    expect(page.locator(".viewer-pan")).to_have_attribute("data-level", "2")
    page.locator(".viewer-pan").focus()
    page.keyboard.press("ArrowRight")
    page.wait_for_function("document.querySelector('.viewer-pan').scrollLeft>0")
    page.keyboard.press("Escape")
    expect(page.locator(".frame-head [data-zoom]:visible")).to_be_focused()
    page.locator(".lab-return:visible").click()
    y = page.locator("#step-7 h3").bounding_box()["y"]
    assert 0 <= y <= 200, (width, y)


def check_lab_returns(page, start, width):
    for lab, illustrated in ((1, (6, 7, 8, 9, 11)), (2, range(1, 9))):
        for step in illustrated:
            page.goto(f"{start}lab-{lab}.html#step-{step}")
            page.locator(f"#step-{step} a.inline-link").click()
            back = page.locator(".lab-return:visible")
            expect(back).to_contain_text(f"Lab {lab} · Step {step}")
            back.click()
            page.evaluate("document.fonts.ready")
            y = page.locator(f"#step-{step} h3").bounding_box()["y"]
            assert 0 <= y <= 200, (width, lab, step, y)


def check_phone_tours(page, start):
    page.set_viewport_size({"width": 390, "height": 844})
    for key in (
        "shared-shell",
        "crud-data-handoffs",
        "passthrough-router-passthrough-route",
        "kafka-integration-kafka-route-model",
    ):
        page.goto(start + "index.html#" + key)
        screen = page.locator("#" + key)
        opener = screen.locator(".thumb-open:visible")
        opener.click()
        pin = page.locator("#viewer [data-return-pin]").last
        anchor = pin.get_attribute("data-control")
        initial = page.evaluate("scrollY")
        pin.press("Enter")
        card = page.locator('[data-element="' + anchor + '"]')
        expect(card.locator("summary")).to_be_focused()
        assert abs(page.evaluate("scrollY") - initial) <= 844, (
            key,
            initial,
            page.evaluate("scrollY"),
        )
        expect(card.locator(".inline-crop img")).to_be_visible()
        card.locator("summary").press("Escape")
        expect(pin).to_be_focused()
        page.keyboard.press("Escape")
    conditional = screen.locator("details[data-element]:not([data-pin])")
    expect(conditional).to_have_count(7)
    for card in conditional.all():
        expect(card.locator("summary")).to_contain_text("not shown")
        assert not card.locator("img").count()


def check_values(page, start):
    page.goto(start + "lab-1.html")
    assert not page.locator("#setup").evaluate("e=>e.open")
    for n in range(1, 5):
        for pre in page.locator(f"#step-{n} pre[data-tpl]").all():
            expect(pre).to_have_attribute("data-missing", "")
    assert '"$HOME"/edgeforge' in page.locator("#cmd-3-0").inner_text()
    page.locator("#inline-STATE_DIR").fill("/tmp/guide-demo/studio-state")
    page.locator("#inline-WORKSPACE_NAME").fill("synthetic-session")
    page.locator("#inline-APP_PORT").fill("http://127.0.0.1:18080")
    expect(page.locator("#step-7 .look-value").last).to_contain_text(
        "/tmp/guide-demo/studio-state/workspaces/synthetic-session/output"
    )
    for n in (7, 10, 11):
        for pre in page.locator(f"#step-{n} pre[data-tpl]").all():
            expect(pre).to_have_attribute("data-missing", "")
    expect(page.locator("#cmd-10-0")).to_contain_text("127.0.0.1:18080")
    page.locator("#setup summary").click()
    work = page.locator("#setup-WORKDIR")
    for val in ("~/edgeforge", "~/guide's folder", "/tmp/guide's folder"):
        work.fill(val)
        work.press("Enter")
        if val == "~/edgeforge":
            assert "\"$HOME\"/'edgeforge'" in page.locator("#cmd-3-0").inner_text()
        for pre in page.locator('pre[data-mode="shell"]').all():
            for shell in ("bash", "zsh", "dash"):
                subprocess.run([shell, "-n"], input=pre.inner_text(), text=True, check=True)
    work.fill("relative/path")
    work.press("Enter")
    expect(work).to_have_attribute("aria-invalid", "true")
    page.locator("#inline-APP_PORT").fill("https://example.invalid:8080")
    expect(page.locator("#inline-APP_PORT")).to_have_attribute("aria-invalid", "true")


def run(page, start, widths, contrast):
    headers = []
    for name in ("index.html", "lab-1.html", "lab-2.html"):
        page.goto(start + name)
        headers.append(page.locator(".suite-head").inner_html().replace(' aria-current="page"', ""))
    assert len(set(headers)) == 1
    checked = check_layout(page, start, widths, contrast)
    for width in (390, 1440):
        check_screen(page, start, width)
        check_lab_returns(page, start, width)
    page.goto(start + "lab-1.html")
    for n in (5, 8):
        page.locator(f'[data-jump="{n}"]').click()
        assert page.url.endswith(f"#step-{n}")
    seen = page.locator("#step-8 .btn-seen")
    seen.click()
    page.locator("[data-collapse]").check()
    expect(page.locator("#step-8 .step-body")).to_be_hidden()
    page.locator("[data-collapse]").uncheck()
    seen.click()
    page.set_viewport_size({"width": 390, "height": 844})
    page.locator(".step-picker select").select_option("9")
    assert page.url.endswith("#step-9")
    check_phone_tours(page, start)
    check_values(page, start)
    page.goto(start + "index.html?q=output%20path#search")
    page.locator('#results a[href*="--project-setup.output"]').first.click()
    expect(page.locator(".found-target")).to_have_attribute("open", "")
    return checked
