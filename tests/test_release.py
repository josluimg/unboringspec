"""The release workflow's checks, run on every pull request too, so a release never fails late (#16)."""

import re
from pathlib import Path

import pytest

from unboringspec import __version__

ROOT = Path(__file__).parent.parent


def test_version_lives_in_one_place():
    tomllib = pytest.importorskip("tomllib")  # Python 3.11+
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    assert "version" not in project and "version" in project["dynamic"]
    assert re.fullmatch(r"\d+\.\d+\.\d+", __version__)


def test_changelog_has_a_section_for_this_version():
    assert re.search(rf"^## {re.escape(__version__)}\b", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)


def test_workflow_and_environments_match_the_trusted_publishers():
    """PyPI trusts exactly this workflow file and these environments; renaming them breaks publishing."""
    release = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
    assert "name: pypi" in release and "name: testpypi" in release and "id-token: write" in release
    assert "pypa/gh-action-pypi-publish@release/v1" in release


def test_release_files_are_owned_by_the_maintainer():
    owners = (ROOT / ".github/CODEOWNERS").read_text(encoding="utf-8")
    for path in ("/pyproject.toml", "/src/unboringspec/__init__.py", "/CHANGELOG.md", "/.github/"):
        assert re.search(rf"^{re.escape(path)}\s+@josluimg", owners, re.M), path
