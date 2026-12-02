"""Exercise the shipped pages from disk and at a web sub-path. Requires a local Chrome."""

import argparse
import functools
import json
import subprocess
import sys
import tempfile
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

import design_checks
import directory_checks
from playwright.sync_api import expect, sync_playwright

GUIDE = Path(__file__).resolve().parents[1]
WIDTHS = (320, 390, 768, 1024, 1440)
AUDIT = (GUIDE / "tools/contrast.js").read_text()
SCREENS = json.loads((GUIDE / "data/ui-catalog.json").read_text())["screens"]


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def reference(page, start):
    page.goto(start + "index.html")
    expect(
        page.get_by_role("heading", name="From reviewed contracts to a running Spring Boot app.")
    ).to_be_visible()
    page.keyboard.press("Tab")
    assert page.evaluate("document.activeElement.matches('.skip:focus-visible')")
    page.locator(".nav-links").get_by_text("Screens", exact=True).click()
    expect(page.locator("#screens")).to_be_visible()
    page.go_back()
    expect(page.locator("#home")).to_be_visible()
    page.go_forward()
    expect(page.locator("#screens")).to_be_visible()
    page.locator("#q").fill("persistence identity")
    page.locator("#q").press("Enter")
    expect(page.locator("#results li").first).to_be_visible()
    assert "identity" in page.locator("#results").inner_text().lower()

    markers, contrast = 0, 0
    for width in WIDTHS:
        page.set_viewport_size({"width": width, "height": 900})
        for key in [
            "home",
            "screens",
            "versions",
            "troubleshooting",
            *[s.replace("/", "-") for s in SCREENS],
        ]:
            page.goto(start + "index.html#" + key)
            panel = page.locator("#" + key)
            expect(panel).to_be_visible()
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, key)
            if width in (320, 1440):
                panel.locator("details").evaluate_all("els => els.forEach(e=>e.open=true)")
                audit = page.evaluate(AUDIT)
                assert not audit["errors"], (width, key, audit["errors"][:8])
                contrast += audit["checked"]
            if width != 1440:
                continue
            for img in panel.locator("img").all():
                assert img.evaluate("img=>img.complete && img.naturalWidth===2880 && !!img.alt")
            for spot in panel.locator("button[data-card], .overview button[data-control]").all():
                location = spot.locator("xpath=ancestor::*[@data-scene][1]")
                if location.count() and not location.is_visible():
                    panel.locator(".capture-picker select").select_option(
                        location.get_attribute("data-scene")
                    )
                geometry = spot.evaluate("""b => {
                    const marker=b.getBoundingClientRect(), control=b.parentElement.getBoundingClientRect();
                    const scene=b.closest('.scene').getBoundingClientRect();
                    return {clear:marker.right <= control.left + .1, inside:marker.left>=scene.left && marker.right<=scene.right, size:Math.min(marker.width,marker.height)};
                }""")
                assert geometry["clear"] and geometry["inside"] and geometry["size"] >= 28, (
                    key,
                    geometry,
                )
                markers += 1
                card = page.locator(
                    '[id="'
                    + (spot.get_attribute("data-card") or spot.get_attribute("data-control"))
                    + '"]'
                )
                assert card.count() == 1
                # Exercise pointer hit-testing and keyboard activation against the rendered geometry.
                if markers % 2:
                    spot.click(timeout=2500)
                else:
                    spot.focus()
                    spot.press("Enter")
                expect(card).to_have_attribute("open", "")
                expect(card.locator("summary")).to_be_focused()
                card.locator("summary").press("Escape")
                expect(spot).to_be_focused()
            page.emulate_media(media="print")
            assert page.locator("[data-page]:visible").count() == 1
            expect(page.locator(".suite-head")).to_be_hidden()
            page.emulate_media(media="screen")
    return markers, contrast


def labs(page, start, http):
    total = 0
    for k in (1, 2):
        page.goto(start + f"lab-{k}.html#step-3")
        assert page.locator("#step-3").count() == 1
        if not page.locator(".fields").is_visible():
            page.locator("#setup summary").click()
        expect(page.locator(".fields")).to_be_visible()
        button = page.locator(".btn-seen").last
        button.focus()
        button.press("Space")
        expect(button).to_have_attribute("aria-pressed", "true")
        expect(page.locator("#announce")).to_contain_text("your own note")
        work = page.locator("#setup-WORKDIR")
        if k == 2 and http:
            expect(work).to_have_value("/tmp/guide's working folder 1")
        work.fill(f"/tmp/guide's working folder {k}")
        work.press("Enter")
        expect(button).to_have_attribute("aria-pressed", "false")
        expect(page.locator(".cleared:visible").last).to_contain_text("note")
        first = page.locator(".step-details summary").first
        first.press("Enter")
        expect(page.locator(".step-details").first).to_have_attribute("open", "")
        copy = page.locator("button.copy").first
        copy.click()
        if http:
            expect(copy).to_have_text("Copied")
            assert (
                page.evaluate("navigator.clipboard.readText()")
                == page.locator("#" + copy.get_attribute("data-copy")).inner_text()
            )
        for width in WIDTHS:
            page.set_viewport_size({"width": width, "height": 900})
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (k, width)
            if width in (320, 1440):
                audit = page.evaluate(AUDIT)
                assert not audit["errors"], (k, width, audit["errors"][:8])
                total += audit["checked"]
        page.emulate_media(media="print")
        expect(copy).to_be_hidden()
        expect(page.locator(".ifnot").first).to_be_visible()
        page.emulate_media(media="screen")
    return total


def blocked(browser, start):
    ctx = browser.new_context(reduced_motion="reduce")
    ctx.add_init_script("""Object.defineProperty(window,'localStorage',{get(){throw new DOMException('blocked','SecurityError')}});
        Object.defineProperty(navigator,'clipboard',{value:{writeText:()=>Promise.reject(new Error('blocked'))}});
        document.execCommand=()=>false;""")
    page = ctx.new_page()
    page.goto(start + "lab-1.html")
    expect(page.locator("#store-status")).to_contain_text("page")
    button = page.locator("button.copy").first
    button.click()
    expect(button).to_contain_text("Press")
    assert page.evaluate("String(getSelection()).length>0")
    # The path also appears in a closed disclosure. Manual copy must select the visible value.
    value = page.locator("#step-7 .look-value").first
    value.locator(".look-copy").click()
    expect(value.locator(".look-copy")).to_contain_text("Press")
    assert page.evaluate("String(getSelection())") == value.locator("code").inner_text()
    first = page.locator(".btn-seen").first
    first.press("Space")
    expect(first).to_have_attribute("aria-pressed", "true")
    page.reload()
    expect(first).to_have_attribute("aria-pressed", "false")
    ctx.close()


def observe(page, start):
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.on(
        "request",
        lambda req: (
            errors.append("External request: " + req.url)
            if urlsplit(req.url).scheme not in ("file", "data") and not req.url.startswith(start)
            else None
        ),
    )
    page.on(
        "requestfailed",
        lambda req: errors.append(req.failure) if req.failure != "net::ERR_ABORTED" else None,
    )
    page.expose_function(
        "reportPolicyViolation", lambda directive: errors.append("CSP: " + directive)
    )
    page.add_init_script(
        "document.addEventListener('securitypolicyviolation',e=>window.reportPolicyViolation(e.violatedDirective))"
    )
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--design-slice", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as pw:
        site = Path(tmp) / "guide"
        subprocess.run([sys.executable, GUIDE / "build.py", "--site", site], check=True)
        server = ThreadingHTTPServer(
            ("127.0.0.1", 0), functools.partial(QuietHandler, directory=tmp)
        )
        threading.Thread(target=server.serve_forever, daemon=True).start()
        browser = pw.chromium.launch(channel="chrome")
        try:
            for start in [GUIDE.as_uri() + "/", f"http://127.0.0.1:{server.server_port}/guide/"]:
                http = start.startswith("http:")
                ctx = browser.new_context(
                    reduced_motion="reduce",
                    permissions=["clipboard-read", "clipboard-write"] if http else [],
                )
                page = ctx.new_page()
                errors = observe(page, start)
                if args.design_slice:
                    count = design_checks.run(page, start, WIDTHS, AUDIT)
                    count += directory_checks.exercise(page, start, WIDTHS, AUDIT)
                    assert not errors, errors
                    print(
                        f"{'HTTP /guide/' if http else 'file'}: design slice passed at all five widths, {count} text contrast checks.",
                        flush=True,
                    )
                    ctx.close()
                    continue
                markers, contrast = reference(page, start)
                contrast += labs(page, start, http)
                blocked(browser, start)
                assert not errors, errors[:10]
                print(
                    f"{'HTTP /guide/' if http else 'file'}: {markers} hotspot activations, {contrast} text contrast checks, five widths, zero policy, request or console errors.",
                    flush=True,
                )
                ctx.close()
        finally:
            browser.close()
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    main()
