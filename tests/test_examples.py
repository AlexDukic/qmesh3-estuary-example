"""End-to-end tests for every qmesh3 mesh-generation example."""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

# Allow both ``pytest`` discovery and direct execution of this test module.
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPOSITORY_ROOT))

from tools.run_examples import EXAMPLES, qmesh_python, run_example


pytestmark = pytest.mark.integration


@pytest.fixture(scope="session")
def interpreter() -> str:
    """Return a qmesh3-capable Python interpreter, or skip the integration suite."""
    executable = qmesh_python(os.environ.get("QMESH_PYTHON"))
    try:
        result = subprocess.run(
            [executable, "-c", "import qmesh3"],
            capture_output=True,
            text=True,
        )
    except FileNotFoundError:
        pytest.skip(f"qmesh3 interpreter not found: {executable}")
    if result.returncode:
        pytest.skip(f"qmesh3 is unavailable from {executable}; set QMESH_PYTHON to its interpreter")
    return executable


@pytest.fixture(scope="session")
def workspace(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """Copy the repository once so example output never changes the checkout."""
    source = Path(__file__).resolve().parents[1]
    destination = tmp_path_factory.mktemp("qmesh-examples") / "repo"
    shutil.copytree(source, destination, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
    return destination


@pytest.mark.parametrize("example", EXAMPLES, ids=lambda example: example.name)
def test_mesh_example(example, workspace: Path, interpreter: str) -> None:
    timeout = float(os.environ.get("QMESH_TEST_TIMEOUT", "900"))
    passed, detail = run_example(example, workspace, interpreter, timeout)
    assert passed, detail


if __name__ == "__main__":
    raise SystemExit(pytest.main(["-m", "integration", str(Path(__file__))]))
