import shutil
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

from jinja2 import Environment, FileSystemLoader, StrictUndefined


def test_wheel_ships_runtime_assets_and_renders_error_pages(tmp_path):
    root = Path(__file__).resolve().parents[1]
    source = tmp_path / "source"
    source.mkdir()
    for filename in ("pyproject.toml", "README.md", "LICENSE", "NOTICE"):
        shutil.copy2(root / filename, source)
    shutil.copytree(root / "app", source / "app", ignore=shutil.ignore_patterns("__pycache__"))

    expected = {
        path.relative_to(source).as_posix()
        for folder in ("templates", "static")
        for path in (source / "app" / folder).rglob("*")
        if path.is_file()
    }
    subprocess.run(
        [sys.executable, "-m", "pip", "wheel", "--no-index", "--no-deps",
         "--no-build-isolation", "--wheel-dir", str(tmp_path), "."],
        cwd=source, check=True,
    )
    wheel, = tmp_path.glob("*.whl")
    extracted = tmp_path / "extracted"
    with ZipFile(wheel) as archive:
        actual = {name for name in archive.namelist()
                  if name.startswith(("app/templates/", "app/static/")) and not name.endswith("/")}
        assert actual == expected, f"Missing: {sorted(expected - actual)}; unexpected: {sorted(actual - expected)}"
        archive.extractall(extracted)

    env = Environment(loader=FileSystemLoader(extracted / "app/templates"),
                      undefined=StrictUndefined, autoescape=True)
    for template, status, heading in (
        ("rate_limited", 429, "Request limit reached"),
        ("upload_rejected", 413, "Upload not accepted (413)"),
    ):
        html = env.get_template(f"errors/{template}.html").render(
            status_code=status, message="Test message", retry_after_seconds=1,
            back_href="/", back_label="Studio",
        )
        assert heading in html
        assert "Test message" in html
