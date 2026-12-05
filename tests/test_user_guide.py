"""The public guide rebuilds offline. Its inputs and built mirrors fail closed on drift."""

import json
import subprocess
import sys
from pathlib import Path

import pytest

GUIDE = Path(__file__).resolve().parents[1] / "docs/user-guide"


def test_built_guide_is_current():
    subprocess.run([sys.executable, GUIDE / "build.py", "--check"], check=True)


@pytest.mark.parametrize(
    "damage,diagnostic",
    [
        ("unknown-block", "Unknown"),
        ("unknown-anchor", "Unknown anchor"),
        ("overlong-tip", "Invalid tip"),
        ("repeated-effect", "Repeated effect"),
        ("repeated-instruction", "Repeated what to enter"),
        ("duplicate-name", "Duplicate control name"),
        ("stale-file", "Stale built files"),
    ],
)
def test_guide_rejects_drift(damage, diagnostic, monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(GUIDE))
    import checks
    from build import check_outputs

    if damage == "stale-file":
        (tmp_path / "index.html").write_text("outdated")
        with pytest.raises(ValueError, match=diagnostic):
            check_outputs({"index.html": "current"}, tmp_path)
        return

    def read(name):
        return json.loads((GUIDE / name).read_text())

    labs = {k: read(f"content/{k}.json") for k in ("lab-1", "lab-2")}
    catalog = read("data/ui-catalog.json")
    first = next(iter(catalog["screens"].values()))["elements"][0]
    if damage == "unknown-block":
        labs["lab-1"]["steps"][0]["unknown-block"] = []
    elif damage == "unknown-anchor":
        first["id"] = "shell.unregistered"
    elif damage.startswith("repeated-"):
        for element in next(iter(catalog["screens"].values()))["elements"][:6]:
            if damage == "repeated-effect":
                element["effect"] = "Repeated sample effect."
            else:
                element["enter"]["format"] = "Repeated sample instruction."
    elif damage == "duplicate-name":
        next(iter(catalog["screens"].values()))["elements"][1]["name"] = first.get(
            "name", first["label"]
        )
    else:
        first["tip"] = "x" * 141
    with pytest.raises(ValueError, match="(?i)" + diagnostic):
        checks.validate(
            labs,
            catalog,
            read("data/hotspots.json"),
            read("content/pages.json"),
            read("data/test-status.json"),
            read("data/citations.json"),
        )


@pytest.mark.parametrize("defect", ["placeholder", "target", "rel", "arrow", "announcement"])
def test_reader_markup_rejects_unresolved_text_and_incomplete_external_links(monkeypatch, defect):
    monkeypatch.syspath_prepend(str(GUIDE))
    from checks import reader_markup
    from views import link

    valid = link("Studio source", "https://example.org/source")
    reader_markup({"example.html": valid + '<pre data-tpl="{{CHOICE}}">{{CHOICE}}</pre>'})
    changes = {
        "placeholder": valid + "<p>{{STUDIO_PORT}}</p>",
        "target": valid.replace(' target="_blank"', ""),
        "rel": valid.replace("noreferrer", ""),
        "arrow": valid.replace("↗", ""),
        "announcement": valid.replace("(opens in a new tab)", ""),
    }
    with pytest.raises(ValueError, match="visible placeholder|external link"):
        reader_markup({"example.html": changes[defect]})


@pytest.mark.parametrize(
    "region,diagnostic",
    [
        ([-1, 744, 216, 146], "capture or size limits"),
        ([8, 590, 216, 301], "capture or size limits"),
        ([24, 744, 200, 146], "misses padded anchor"),
        ([255, 100, 1101, 100], "capture or size limits"),
    ],
)
def test_lab_region_rejects_invalid_framing(monkeypatch, region, diagnostic):
    monkeypatch.syspath_prepend(str(GUIDE))
    from checks import check_region

    group = {"region": region}
    image = {
        "file": "workspace.webp",
        "viewport": {"width": 1440, "height": 900},
        "boxes": {"shell.open-project": [31, 836, 170, 32]},
    }
    with pytest.raises(ValueError, match=diagnostic):
        check_region(group, image, ["shell.open-project"], mobile=True)
