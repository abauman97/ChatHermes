"""Regression coverage for shared and distinct profile plugin dependency metadata."""

import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest


@pytest.mark.parametrize("same_metadata", [True, False])
def test_profile_copies_share_only_identical_metadata_members(tmp_path, same_metadata):
    import pm.workspace

    runtime = Path(pm.workspace.__file__).resolve().parents[1]
    source = Path(__file__).resolve().parents[1] / "plugin" / "chathermes"
    default = tmp_path / "profiles" / "default" / "plugins" / "chathermes"
    developer = tmp_path / "profiles" / "developer" / "plugins" / "chathermes"
    shutil.copytree(source, default, ignore=shutil.ignore_patterns("dist", "__pycache__"))
    shutil.copytree(source, developer, ignore=shutil.ignore_patterns("dist", "__pycache__"))

    if not same_metadata:
        metadata = developer / "pyproject.toml"
        metadata.write_text(metadata.read_text().replace('version = "1.0.0"', 'version = "1.0.1"'))

    script = r"""
import pathlib, sys
from pm.workspace import _generate_pyproject
root = pathlib.Path(sys.argv[1])
profiles = [root / "profiles/default/plugins/chathermes", root / "profiles/developer/plugins/chathermes"]
_generate_pyproject(profiles, root / "workspace", source=pathlib.Path(sys.argv[2]), python=pathlib.Path(sys.executable))
"""
    subprocess.run(
        [sys.executable, "-c", script, str(tmp_path), str(runtime)],
        check=True,
        cwd=runtime,
        capture_output=True,
        text=True,
    )

    projects = [
        tomllib.loads(path.read_text())["project"]
        for path in sorted((tmp_path / "workspace" / "plugin-sources").glob("*/pyproject.toml"))
    ]
    expected_members = 1 if same_metadata else 2
    assert len(projects) == expected_members
    assert len({project["name"] for project in projects}) == expected_members
    assert all(
        project["dependencies"]
        == tomllib.loads((source / "pyproject.toml").read_text())["project"]["dependencies"]
        for project in projects
    )
    assert all(
        "build-system" not in tomllib.loads(path.read_text())
        for path in (tmp_path / "workspace" / "plugin-sources").glob("*/pyproject.toml")
    )
