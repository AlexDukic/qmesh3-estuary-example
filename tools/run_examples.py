#!/usr/bin/env python3
"""Run every mesh-generation example in an isolated temporary workspace.

Use the same Python interpreter that provides qmesh3, for example:

    python3 tools/run_examples.py --python ~/qmesh3/qmesh/bin/python
"""

from __future__ import annotations

import argparse
import os
from dataclasses import dataclass
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time


@dataclass(frozen=True)
class Example:
    name: str
    script: str
    output: str


EXAMPLES = (
    Example("circular_mesh", "circular_mesh/idealised_mesh_generation_3.py", "circular_mesh/shapefiles/idealised.msh"),
    Example("cylinder", "cylinder/idealised_mesh_generation_3.py", "cylinder/shapefiles/idealised.msh"),
    Example("estuary_mesh", "estuary_mesh/estuary_mesh_generation_3.py", "estuary_mesh/shapefiles/idealised.msh"),
    Example("idealised_estuary", "idealised_estuary/idealised_mesh_generation_v3.py", "idealised_estuary/shapefiles/idealised.msh"),
    Example("idealised_estuary_triangular", "idealised_estuary_triangular/idealised_mesh_generation.py", "idealised_estuary_triangular/shapefiles/idealised.msh"),
    Example("idealised_headland", "idealised_headland/idealised_mesh_generation.py", "idealised_headland/shapefiles/idealised.msh"),
    Example("inserted_tidal_array_in_channel", "inserted_tidal_array_in_channel/idealised_mesh_generation_3.py", "inserted_tidal_array_in_channel/shapefiles/idealised.msh"),
    Example("inserted_tidal_array_line", "inserted_tidal_array_line/idealised_mesh_generation_marked_3.py", "inserted_tidal_array_line/shapefiles/idealised.msh"),
    Example("marked_lagoon", "marked_lagoon/idealised_mesh_generation_marked.py", "marked_lagoon/shapefiles/idealised.msh"),
    Example("marked_lagoon_rynne", "marked_lagoon/idealised_mesh_generation_marked_rynne.py", "marked_lagoon/shapefiles_rynne/200x1300/idealised.msh"),
    Example("marked_tidal_array_channel_semi", "marked_tidal_array_channel/semi_idealised_setup/idealised_mesh_generation_marked.py", "marked_tidal_array_channel/semi_idealised_setup/shapefiles/idealised.msh"),
    Example("marked_tidal_array_channel_straight", "marked_tidal_array_channel/straight_channel_setup/idealised_mesh_generation_marked.py", "marked_tidal_array_channel/straight_channel_setup/shapefiles/idealised.msh"),
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python", dest="python", help="qmesh3 Python interpreter (or set QMESH_PYTHON)")
    parser.add_argument("--case", choices=[example.name for example in EXAMPLES], action="append", help="run only this example; may be repeated")
    parser.add_argument("--timeout", type=float, default=900, help="maximum seconds per example (default: 900)")
    parser.add_argument("--keep-workspace", action="store_true", help="retain the isolated workspace for debugging")
    parser.add_argument("--list", action="store_true", help="list available examples and exit")
    return parser.parse_args()


def qmesh_python(value: str | None) -> str:
    candidate = value or os.environ.get("QMESH_PYTHON")
    if candidate:
        return os.path.expanduser(candidate)

    conventional = Path.home() / "qmesh3/qmesh/bin/python"
    return str(conventional if conventional.is_file() else Path(sys.executable))


def check_qmesh(interpreter: str) -> None:
    try:
        subprocess.run([interpreter, "-c", "import qmesh3"], check=True, capture_output=True, text=True)
    except (FileNotFoundError, subprocess.CalledProcessError) as error:
        raise SystemExit(
            f"Cannot import qmesh3 with {interpreter!r}. Provide its interpreter with "
            "--python or set QMESH_PYTHON."
        ) from error


def run_example(example: Example, workspace: Path, interpreter: str, timeout: float) -> tuple[bool, str]:
    started = time.monotonic()
    environment = os.environ | {"PYTHONPATH": str(workspace)}
    try:
        result = subprocess.run(
            [interpreter, str(workspace / example.script)],
            cwd=workspace,
            env=environment,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired as error:
        return False, f"timed out after {timeout:g}s\n{error.stdout or ''}\n{error.stderr or ''}"

    elapsed = time.monotonic() - started
    output = f"completed in {elapsed:.1f}s"
    if result.returncode:
        return False, f"exit code {result.returncode} after {elapsed:.1f}s\n{result.stdout}\n{result.stderr}"
    if not (workspace / example.output).is_file():
        return False, f"completed in {elapsed:.1f}s but did not create {example.output}\n{result.stdout}\n{result.stderr}"
    return True, output


def main() -> int:
    args = parse_args()
    if args.list:
        for example in EXAMPLES:
            print(f"{example.name}: {example.script}")
        return 0

    interpreter = qmesh_python(args.python)
    check_qmesh(interpreter)
    selected = tuple(example for example in EXAMPLES if not args.case or example.name in args.case)
    source = Path(__file__).resolve().parents[1]
    temporary: tempfile.TemporaryDirectory[str] | None = None
    if args.keep_workspace:
        workspace_root = Path(tempfile.mkdtemp(prefix="qmesh-examples-"))
    else:
        temporary = tempfile.TemporaryDirectory(prefix="qmesh-examples-")
        workspace_root = Path(temporary.name)
    workspace = workspace_root / "repo"
    shutil.copytree(source, workspace, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
    print(f"Using {interpreter}")
    print(f"Testing {len(selected)} example(s) in {workspace}")

    failed: list[str] = []
    for example in selected:
        print(f"\n[{example.name}]", flush=True)
        passed, detail = run_example(example, workspace, interpreter, args.timeout)
        print(f"{'PASS' if passed else 'FAIL'}: {detail}")
        if not passed:
            failed.append(example.name)

    if args.keep_workspace:
        print(f"Workspace retained at: {workspace}")
    elif temporary is not None:
        temporary.cleanup()
    print(f"\n{len(selected) - len(failed)}/{len(selected)} examples passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
