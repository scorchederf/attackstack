from pathlib import Path

import pytest

from attackstack.config import load_config
from attackstack.paths import (
    build_project_paths,
    canonical_id_to_filename,
    resolve_under_root,
    safe_join,
    slugify,
)


def test_build_project_paths_resolves_under_root(tmp_path: Path) -> None:
    config = load_config(tmp_path / "missing.yml")

    paths = build_project_paths(config, root=tmp_path)

    assert paths.vault == tmp_path / "vault"
    assert paths.kb == tmp_path / "vault" / "kb"


def test_absolute_paths_are_rejected(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="must be relative"):
        resolve_under_root(tmp_path, "/tmp/outside")


def test_parent_traversal_is_rejected(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="escapes"):
        resolve_under_root(tmp_path, "../outside")


def test_slugify_makes_safe_lowercase_filename_text() -> None:
    assert slugify("Command & Scripting Interpreter") == "command-scripting-interpreter"
    assert slugify("T1059.001 PowerShell") == "t1059.001-powershell"


def test_slugify_rejects_control_characters() -> None:
    with pytest.raises(ValueError, match="control"):
        slugify("bad\nname")


def test_canonical_id_to_filename_is_stable() -> None:
    filename = canonical_id_to_filename(
        "mitre:subtechnique:T1059.001",
        "PowerShell",
    )

    assert filename == "mitre-subtechnique-t1059-001-powershell.md"


def test_canonical_id_to_filename_rejects_unsafe_values() -> None:
    with pytest.raises(ValueError, match="unsafe path"):
        canonical_id_to_filename("mitre:technique:../T1059")


def test_canonical_id_to_filename_enforces_max_stem_length() -> None:
    filename = canonical_id_to_filename("manual:ism:1234", "A" * 200, max_length=40)

    assert filename.endswith(".md")
    assert len(filename.removesuffix(".md")) <= 40


def test_safe_join_rejects_traversal(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="traversal"):
        safe_join(tmp_path, "kb", "../ws")
