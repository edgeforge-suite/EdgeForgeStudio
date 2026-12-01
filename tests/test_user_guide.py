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
