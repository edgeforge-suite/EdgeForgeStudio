"""Verify guide hooks through Studio's normal authoring routes."""
import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.wizard_registry import get_steps

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = json.loads((ROOT / "tests/fixtures/guide_anchors.json").read_text())
SAMPLES = {"crud": "fs-account-servicing", "passthrough-router": "ins-claims-intake-router"}


class GuideElements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.counts = Counter()
        self.in_template = False

    def handle_starttag(self, tag, attrs):
        if tag == "template":
            self.in_template = True
        anchor = dict(attrs).get("data-ef-guide")
        if anchor and not self.in_template:
            self.counts[anchor] += 1

    def handle_endtag(self, tag):
        if tag == "template":
            self.in_template = False


def open_project(client, archetype):
    if archetype in SAMPLES:
        path, = (ROOT / "docs/sample-packs" / SAMPLES[archetype] / "project").glob("*.json")
        response = client.post("/project/open", files={"project_file": (path.name, path.read_bytes(), "application/json")})
    else:
        response = client.post("/", data={
            "app_name": "Synthetic events", "bounded_context": "synthetic-events",
            "app_archetype": archetype, "target_profile": "springboot-legacy-compatible",
        })
    assert response.status_code == 200
    if archetype == "kafka-integration":
        pair = {"route_name": "synthetic-orders", "upstream_topic": "synthetic.orders.in",
                "downstream_topic": "synthetic.orders.out"}
        assert client.post("/kafka/topics/save", json={
            "consumer_group": "synthetic.orders.group", "concurrency": 1, "topic_pairs": [pair],
        }).json()["ok"]
        assert client.post("/kafka/routes/save", json={
            "routes": [{"route_name": "synthetic-orders", "pattern": "fire-and-forget"}],
        }).json()["ok"]


@pytest.mark.parametrize("archetype", ["crud", "passthrough-router", "kafka-integration"])
def test_registry_screens_render_guide_anchors(archetype):
    client = TestClient(app)
    open_project(client, archetype)
    seen = set()
    focus = {"data-handoffs": "account-staging-table", "rules-mappings": "Account",
             "downstream-interfaces": "account-eod"}
    for step in get_steps(archetype):
        if not step.applicable or (archetype == "kafka-integration" and step.position > 4):
            continue
        routes = [step.route]
        if archetype == "crud" and step.step_id in focus:
            routes.append(step.route + "?focus=" + focus[step.step_id])
        for route in routes:
            response = client.get(route, follow_redirects=False)
            assert response.status_code == 200, route
            doc = GuideElements()
            doc.feed(response.text)
            for anchor, count in doc.counts.items():
                spec = FIXTURE[anchor.split(".")[0]][anchor]
                assert spec["verify"] == "server", anchor
                assert spec.get("repeats") or count == 1, (route, anchor, count)
            seen.update(doc.counts)
    expected = {anchor for screen in {"shell", *(s.step_id for s in get_steps(archetype) if s.applicable)}
                for anchor, spec in FIXTURE[screen].items() if spec["verify"] == "server"
                and archetype in spec["app_types"]}
    assert expected <= seen, sorted(expected - seen)


def test_guide_anchor_fixture_matches_source():
    anchors = {anchor for screen in FIXTURE.values() for anchor in screen}
    actual = set()
    for folder, pattern in [("app/templates", "*.html"), ("app/static/js", "*.js")]:
        for path in (ROOT / folder).rglob(pattern):
            actual.update(re.findall(r'data-ef-guide="([^"]+)"', path.read_text()))
    assert actual == anchors
    assert all(re.fullmatch(r"[a-z][a-z0-9-]*\.[a-z][a-z0-9-]*", name) for name in actual)

