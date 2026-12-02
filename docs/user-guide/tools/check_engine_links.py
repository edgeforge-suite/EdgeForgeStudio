"""Check the guide's two Engine references against a local clone, without switching branches."""

import argparse
import json
import subprocess
from pathlib import Path

GUIDE = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("engine", type=Path)
args = parser.parse_args()
revision = json.loads((GUIDE / "data/test-status.json").read_text())["engine_docs"]
for name in ("glossary", "quickstart"):
    target = f"{revision}:docs/{name}.md"
    contents = subprocess.check_output(["git", "-C", args.engine, "show", target], text=True)
    if not contents.strip().startswith("#"):
        raise SystemExit(f"Expected a Markdown page at {target}")
    print(target)
