"""Capture real local Studio pages. Run with the separate maintainer environment."""

import argparse
import getpass
import io
import json
import os
import socket
import subprocess
import tempfile
import time
from pathlib import Path

from PIL import Image
from playwright.sync_api import expect, sync_playwright

GUIDE = Path(__file__).resolve().parents[1]
SIZE = {"width": 1440, "height": 900}
CATALOG = json.loads((GUIDE / "data/ui-catalog.json").read_text())
SCREENS = CATALOG["screens"]
PRIVATE = {
    getpass.getuser(),
    str(Path.home()),
    socket.gethostname(),
    socket.gethostname().split(".")[0],
}
KAFKA = "kafka-integration/"
ROUTER = "passthrough-router/"
CRUD = "crud/"


def visible_box(el):
    """Return visible pixels including clipping from Studio's independently scrolling panes."""
    return el.evaluate("""e => {
      const box = e.getBoundingClientRect();
      let l=Math.max(0,box.left), r=Math.min(innerWidth,box.right);
      let t=Math.max(0,box.top), b=Math.min(innerHeight,box.bottom);
      for(let p=e.parentElement;p;p=p.parentElement) {
        const s=getComputedStyle(p), q=p.getBoundingClientRect();
        if(/auto|scroll|hidden|clip/.test(s.overflowY)){t=Math.max(t,q.top);b=Math.min(b,q.bottom)}
        if(/auto|scroll|hidden|clip/.test(s.overflowX)){l=Math.max(l,q.left);r=Math.min(r,q.right)}
      }
      if (r-l<Math.min(12,box.width) || b-t<Math.min(16,box.height)) return null;
      if (!e.contains(document.elementFromPoint((r+l)/2,(t+b)/2))) return null;
      return [l,t,r-l,b-t].map(Math.round);
    }""")


def privacy(page):
    strings = page.evaluate("""() => [document.body.innerText, ...Array.from(
      document.querySelectorAll('input,select,textarea'), el => el.value || '')]""")
    if any(
        needle.casefold() in value.casefold() for needle in PRIVATE if needle for value in strings
    ):
        raise ValueError("Personal identifier in page text or a form value; screenshot refused")
    if any(
        any(part in value for part in ("/Users/", "/home/", "/workspaces/")) for value in strings
    ):
        raise ValueError("Home path found; screenshot refused")


class Capture:
    def __init__(self, page, base, output):
        self.page, self.base, self.output = page, base, output
        self.images = []
        self.states = set()

    def loc(self, anchor):
        return self.page.locator(f'[data-ef-guide="{anchor}"]:visible').first

    def click(self, anchor):
        self.loc(anchor).click()

    def shoot(self, screen, state):
        spec = next(s for s in SCREENS[screen]["states"] if s["id"] == state)
        assert (screen, state) not in self.states
        self.states.add((screen, state))
        remaining = spec["anchors"].copy()
        part = 0
        print(screen, state, flush=True)
        self.page.evaluate("document.fonts.ready")
        while remaining:
            lead = self.loc(remaining[0])
            lead.wait_for(state="visible", timeout=5000)
            lead.evaluate(
                "e => e.scrollIntoView({block:'center',inline:'nearest',behavior:'instant'})"
            )
            self.page.evaluate(
                "new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))"
            )
            boxes = {}
            for anchor in remaining:
                element = self.loc(anchor)
                if element.count() and (box := visible_box(element)):
                    boxes[anchor] = box
            if remaining[0] not in boxes:
                raise RuntimeError("Anchor is obscured: " + remaining[0])
            privacy(self.page)
            part += 1
            file = f"{screen.replace('/', '-')}-{state}-{part}.webp"
            png = self.page.screenshot(animations="disabled")
            with Image.open(io.BytesIO(png)) as im:
                assert im.size == (2880, 1800)
                im.convert("RGB").save(self.output / file, "WEBP", quality=66, method=6)
            image = {
                "screen": screen,
                "state": state,
                "file": file,
                "viewport": SIZE,
                "boxes": boxes,
            }
            # The screen tour locates the first repeated row. The lab illustrates the saved selection.
            if "entity-model.operation" in boxes:
                chosen = self.page.locator('[data-ef-guide="entity-model.operation"]:checked')
                assert chosen.count() == 1 and chosen.input_value() == "createAccount"
                selected = visible_box(chosen)
                assert selected, "Selected Account operation must be visible in the figure"
                image["selected_boxes"] = {"entity-model.operation": selected}
            self.images.append(image)
            remaining = [a for a in remaining if a not in boxes]

    def goto(self, path):
        self.page.goto(self.base + path)
        assert self.page.url.partition("?")[0] == self.base + path.partition("?")[0]

    def open_sample(self, studio, pack, name):
        self.goto("/")
        (sample,) = (studio / "docs/sample-packs" / pack / "project").glob("*.json")
        self.page.locator("#project-file-input").set_input_files(sample)
        expect(self.page.locator("#app_name")).to_have_value(name)

    def setup(self, output, engine):
        self.page.locator("#target_profile").select_option("springboot-legacy-compatible")
        self.page.locator("#output_path").fill(str(output))
        self.page.locator("#appbuilder_repo_path").fill(str(engine))
        expect(self.page.locator("#knowledge_assist_enabled")).not_to_be_checked()

    def upstream(self, key, file):
        self.goto("/upstream")
        self.click(key + ".url-tab")
        self.shoot(self.screen(key), "source")
        self.click(key + ".upload-tab")
        self.shoot(self.screen(key), "before" if key == "upstream-ingest" else "file")
        self.click(key + ".classify")
        self.shoot(self.screen(key), "warning")
        self.page.locator("#spec-file").set_input_files(file)
        with self.page.expect_navigation():
            self.click(key + ".classify")
        self.shoot(self.screen(key), "after")

    @staticmethod
    def screen(key):
        return (ROUTER if key.startswith("passthrough") else CRUD) + key

    def review(self, prefix):
        self.goto("/review")
        key = prefix + "review"
        self.shoot(key, "posture")
        if prefix == CRUD:
            self.shoot("shared/shell", "review")
        if not self.loc("review.manifest-tab").count():
            self.click("shell.review-toggle")
        for state in ["manifest", "history", "completeness"]:
            self.click("review." + ("history-tab" if state == "history" else state + "-tab"))
            self.shoot(key, state)

    def action(self, anchor, endpoint):
        with self.page.expect_response(
            lambda r: r.url.endswith(endpoint) and r.request.method == "POST", timeout=600000
        ) as event:
            self.click(anchor)
        data = event.value.json()
        if not event.value.ok or data.get("ok") is False:
            raise RuntimeError("Studio action failed at " + endpoint)
        return data

    def account(self, studio, engine, state):
        self.open_sample(studio, "fs-account-servicing", "Synthetic Account Servicing")
        self.setup(state.parent / "output", engine)
        self.shoot("shared/shell", "workspace")
        self.click("shell.data-handling")
        self.shoot("shared/shell", "notice")
        self.click("shell.data-handling")
        self.shoot(CRUD + "project-setup", "settings")
        self.click("project-setup.save")
        self.upstream(
            "upstream-ingest",
            studio / "docs/sample-packs/fs-account-servicing/contracts/account-api-spec.json",
        )
        self.goto("/entities")
        self.shoot(CRUD + "entity-model", "scope")
        self.click("entity-model.operation-samples")
        self.click("entity-model.field-mappings")
        self.shoot(CRUD + "entity-model", "samples")
        for path, key in [
            ("/handoffs", "data-handoffs"),
            ("/downstream", "downstream-interfaces"),
            ("/rules", "rules-mappings"),
        ]:
            self.goto(path)
            self.shoot(CRUD + key, "board")
            self.click(key + ".edit")
            if key == "data-handoffs":
                self.click(key + ".manual-sql")
            self.shoot(CRUD + key, "edit")
            if key == "rules-mappings":
                self.goto(path)
                self.click(key + ".legacy")
                self.shoot(CRUD + key, "notes")
        self.review(CRUD)
        self.goto("/export")
        key = "export-build-run"
        self.shoot(CRUD + key, "package")
        for slug, path in [
            ("write", "write"),
            ("validate", "validate"),
            ("generate", "generate"),
            ("build", "build"),
        ]:
            data = self.action(key + "." + slug, "/export/" + path)
        assert data["build_status"] == "build_succeeded"
        self.shoot(CRUD + key, "built")
        try:
            self.action(key + ".run", "/export/run")
            self.page.locator("#app-url-wrap a").wait_for(timeout=90000)
            self.shoot(CRUD + key, "running")
        finally:
            if self.loc(key + ".stop").is_enabled():
                self.action(key + ".stop", "/export/stop")

    def router(self, studio, engine, state):
        pack = studio / "docs/sample-packs/ins-claims-intake-router"
        (sample,) = (pack / "project").glob("*.json")
        self.open_sample(studio, pack.name, json.loads(sample.read_text())["app_name"])
        self.setup(state.parent / "output", engine)
        self.click("project-setup.save")
        self.shoot("shared/shell", "router")
        self.upstream("passthrough-upstream", next((pack / "contracts").glob("*intake*")))
        self.goto("/passthrough")
        self.shoot(ROUTER + "passthrough-route", "route")
        self.goto("/rules")
        self.click("rules-mappings.legacy")
        self.shoot(ROUTER + "rules-mappings", "notes")
        self.review(ROUTER)
        self.goto("/export")
        self.shoot(ROUTER + "export-build-run", "package")

    def kafka(self):
        p = self.page
        self.goto("/")
        p.locator('input[value="kafka-integration"]').check()
        p.locator("#app_name").fill("Synthetic Orders")
        p.locator("#bounded_context").fill("synthetic-orders")
        self.click("project-setup.save")
        p.wait_for_url("**/kafka/topics")
        key = "kafka-topic-ingest"
        self.shoot(KAFKA + key, "empty")
        self.loc(key + ".consumer-group").fill("synthetic.orders.group")
        if not self.loc(key + ".route-name").count():
            self.click(key + ".add-route")
        for slug, val in {
            "route-name": "synthetic-orders",
            "upstream-topic": "synthetic.orders.in",
            "downstream-topic": "synthetic.orders.out",
            "upstream-system": "SyntheticInput",
            "downstream-system": "SyntheticOutput",
        }.items():
            self.loc(key + "." + slug).fill(val)
        self.click(key + ".schemas")
        for slug in ["input-schema", "output-schema"]:
            self.loc(key + "." + slug).fill(
                '{"type":"object","properties":{"orderId":{"type":"string"}}}'
            )
        self.shoot(KAFKA + key, "pair")
        self.click(key + ".save")
        p.wait_for_url("**/kafka/routes")
        self.click("kafka-route-model.one-way")
        self.shoot(KAFKA + "kafka-route-model", "pattern")
        self.click("kafka-route-model.save")
        p.wait_for_url("**/kafka/transforms")
        self.shoot(KAFKA + "kafka-transform-mappings", "mapping")
        # Verify conditional anchors through the visible UI without saving a second route.
        self.goto("/kafka/routes")
        self.click("kafka-route-model.reply")
        for el in SCREENS[KAFKA + "kafka-route-model"]["elements"]:
            if el["when"]["patterns"] == ["request-reply"]:
                self.loc(el["id"]).wait_for(state="visible")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--studio", type=Path, required=True)
    parser.add_argument("--engine", type=Path, required=True)
    parser.add_argument(
        "--python", type=Path, required=True, help="Python with Studio dependencies"
    )
    parser.add_argument("--port", type=int, default=18245)
    args = parser.parse_args()
    studio, engine = args.studio.resolve(), args.engine.resolve()
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=studio, text=True).strip()
    assert sha == CATALOG["studio_revision"]
    subprocess.run(["git", "diff", "--quiet", "HEAD", "--", "app"], cwd=studio, check=True)
    # A fixed neutral Engine path also keeps the absolute checkout path out of images.
    with tempfile.TemporaryDirectory(prefix="guide-demo-", dir="/tmp") as temp:
        root = Path(temp)
        neutral = root / "EdgeForge"
        neutral.symlink_to(engine, target_is_directory=True)
        state = root / "studio-state"
        env = {
            **os.environ,
            "EDGEFORGE_STUDIO_STATE_DIR": str(state),
            "EDGEFORGE_STUDIO_REGEN_PREVIEW_ENABLED": "false",
            "EDGEFORGE_STUDIO_SHARED_MODE": "false",
            "EDGEFORGE_STUDIO_DEFAULT_ENGINE_REPO": str(neutral),
            "JDK_JAVA_OPTIONS": "-Duser.name=guide",
        }
        with (root / "studio.log").open("w") as log:
            proc = subprocess.Popen(
                [
                    args.python,
                    "-m",
                    "uvicorn",
                    "app.main:app",
                    "--host",
                    "127.0.0.1",
                    "--port",
                    str(args.port),
                ],
                cwd=studio,
                env=env,
                stdout=log,
                stderr=log,
            )
            try:
                for _ in range(100):
                    if proc.poll() is not None:
                        raise RuntimeError("Studio did not start on the selected port")
                    try:
                        with socket.create_connection(("127.0.0.1", args.port), 0.3):
                            break
                    except OSError:
                        time.sleep(0.1)
                with sync_playwright() as pw:
                    browser = pw.chromium.launch(
                        channel="chrome", args=["--font-render-hinting=none"]
                    )
                    page = browser.new_page(
                        viewport=SIZE,
                        device_scale_factor=2,
                        locale="en-US",
                        timezone_id="UTC",
                        reduced_motion="reduce",
                        color_scheme="light",
                    )
                    page.on("dialog", lambda d: d.accept())
                    files = root / "screens"
                    files.mkdir()
                    capture = Capture(page, f"http://127.0.0.1:{args.port}", files)
                    capture.account(studio, neutral, state)
                    capture.router(studio, neutral, state)
                    capture.kafka()
                    assert capture.states == {
                        (k, s["id"]) for k, v in SCREENS.items() for s in v["states"]
                    }
                    browser.close()
                    dest = GUIDE / "assets/screens"
                    dest.mkdir(parents=True, exist_ok=True)
                    for f in files.iterdir():
                        f.replace(dest / f.name)
                    (GUIDE / "data/hotspots.json").write_text(
                        json.dumps({"studio_revision": sha, "images": capture.images}, indent=2)
                        + "\n"
                    )
            finally:
                proc.terminate()
                proc.wait(timeout=30)


if __name__ == "__main__":
    main()
