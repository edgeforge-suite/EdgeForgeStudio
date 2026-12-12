"""The built image must launch on its own, without Compose's source mount.

docker-compose.yml bind-mounts this repo over /workspace/EdgeForgeStudio for
the dev inner loop, which can hide a missing `app/` COPY in the Dockerfile --
the image works under Compose even if it could never launch by itself. A
source-string check on the CMD instruction cannot catch this class of defect
(PR #279 review): it has to actually build and run the plain image.

EDGEFORGE_STUDIO_IMAGE_PREBUILT skips this test's build and proves only the named
image. Bind a pass to the current Dockerfile only with an identified fresh build
receipt for that image.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import time
import urllib.request
import uuid
from pathlib import Path

import pytest

pytestmark = pytest.mark.smoke

ROOT = Path(__file__).resolve().parent.parent.parent

# Run inside the mount-free server as its configured user. Opening an existing
# file for update tests write permission without changing its contents.
_CHECK_IMAGE_PERMISSIONS = """
import errno
import os
import pwd
import site
import stat
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

assert os.geteuid() != 0
assert os.geteuid() == pwd.getpwnam("appuser").pw_uid
assert site.ENABLE_USER_SITE is False, "Python user-site loading must be disabled"
assert site.getusersitepackages() not in sys.path
workspace = Path("/workspace")
studio = workspace / "EdgeForgeStudio"
runtime = Path("/opt/EdgeForgeRuntime")

def expect_denied(path, mode):
    try:
        with path.open(mode):
            raise AssertionError(f"unexpected write access: {path}")
    except PermissionError as error:
        assert error.errno == errno.EACCES, error

for directory in (
    workspace, studio, studio / "app", runtime, runtime / "appbuilder",
    workspace / "EdgeForge", workspace / "EdgeForgeKnowledgeServer",
):
    assert directory.stat().st_uid == 0, directory
    expect_denied(directory / ".write-probe", "xb")

for tree in (studio, runtime):
    for path in tree.rglob("*"):
        assert path.stat().st_uid == 0 and not os.access(path, os.W_OK), path

for path in (
    studio / "app/main.py", studio / "LICENSE", studio / "NOTICE",
    runtime / "appbuilder/__init__.py",
):
    expect_denied(path, "r+b")

for private in (workspace / "data", Path.home()):
    info = private.stat()
    assert info.st_uid == os.geteuid() and stat.S_IMODE(info.st_mode) == 0o700, private

tmp = Path("/tmp")
assert tmp.stat().st_uid == 0 and stat.S_IMODE(tmp.stat().st_mode) == 0o1777
for directory in (
    workspace / "data/GeneratedApps", Path.home() / ".m2", tmp / "edgeforge-studio-state", tmp,
):
    directory.mkdir(exist_ok=True)
    with NamedTemporaryFile(dir=directory) as probe:
        probe.write(b"ok")
"""


def _require_docker_image_dependencies() -> Path:
    if shutil.which("docker") is None:
        pytest.skip("Docker image launch smoke requires the docker CLI")
    engine_repo = Path(os.environ.get("EDGEFORGE_STUDIO_IMAGE_ENGINE_CONTEXT", ROOT.parent / "EdgeForge"))
    if not (engine_repo / "appbuilder").is_dir():
        pytest.skip(
            "Docker image launch smoke requires a sibling EdgeForge checkout "
            "(Dockerfile's additional_contexts build input)"
        )
    return engine_repo


def test_built_image_imports_app_main_without_a_bind_mount() -> None:
    """Check mount-free startup, Python import isolation and filesystem permissions."""
    prebuilt = os.environ.get("EDGEFORGE_STUDIO_IMAGE_PREBUILT")
    image_tag = prebuilt or f"edgeforge-studio-image-launch-smoke:{uuid.uuid4().hex}"
    if not prebuilt:
        engine_repo = _require_docker_image_dependencies()
        build = subprocess.run(
            [
                "docker", "build",
                "--platform", "linux/amd64",
                "--build-context", f"edgeforge_engine={engine_repo}",
                "-t", image_tag,
                str(ROOT),
            ],
            capture_output=True, text=True, timeout=600,
        )
        assert build.returncode == 0, f"image build failed:\n{build.stdout}\n{build.stderr}"

    try:
        # Prove both the import and the actual default server command work.
        run = subprocess.run(
            ["docker", "run", "--rm", "--platform", "linux/amd64", image_tag,
             "python", "-c", "import app.main, os; print(os.geteuid())"],
            capture_output=True, text=True, timeout=60,
        )
        assert run.returncode == 0, (
            "the built image cannot import app.main on its own, with no "
            f"Compose bind mount providing it:\n{run.stdout}\n{run.stderr}"
        )
        assert int(run.stdout.strip()) > 0, "image import ran as root"

        server = subprocess.run(
            ["docker", "run", "--detach", "--platform", "linux/amd64",
             "--publish", "127.0.0.1::8083", image_tag],
            capture_output=True, text=True, timeout=60,
        )
        assert server.returncode == 0, f"image server failed to launch: {server.stderr}"
        container_id = server.stdout.strip()
        try:
            inspect = subprocess.run(
                ["docker", "inspect", "--format", "{{.Config.User}} {{json .Mounts}}", container_id],
                capture_output=True, text=True, timeout=30, check=True,
            )
            assert inspect.stdout.strip() == "appuser []", "server must be non-root and mount-free"
            port = subprocess.run(
                ["docker", "port", container_id, "8083/tcp"],
                capture_output=True, text=True, timeout=30, check=True,
            ).stdout.strip().rsplit(":", 1)[1]
            deadline = time.monotonic() + 45
            while True:
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=2) as response:
                        assert response.status == 200
                    break
                except OSError:
                    if time.monotonic() >= deadline:
                        logs = subprocess.run(
                            ["docker", "logs", container_id], capture_output=True, text=True,
                        )
                        pytest.fail(f"image server did not become ready: {logs.stdout}\n{logs.stderr}")
                    time.sleep(0.5)
            permissions = subprocess.run(
                ["docker", "exec", container_id, "python", "-c", _CHECK_IMAGE_PERMISSIONS],
                capture_output=True, text=True, timeout=30,
            )
            assert permissions.returncode == 0, permissions.stderr
        finally:
            subprocess.run(["docker", "rm", "--force", container_id], capture_output=True)
    finally:
        if not prebuilt:
            subprocess.run(["docker", "rmi", "-f", image_tag], capture_output=True)
