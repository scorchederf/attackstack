from pathlib import Path

import pytest

from attackstack.workspace import WorkspaceManager, default_workspace_dirs


def make_manager(tmp_path: Path, **kwargs: object) -> WorkspaceManager:
    vault_root = tmp_path / "vault"
    ws_root = vault_root / "ws"
    return WorkspaceManager(vault_root=vault_root, ws_root=ws_root, **kwargs)


def test_default_workspace_dirs_for_mitre() -> None:
    assert "techniques" in default_workspace_dirs("mitre")
    assert "data-components" in default_workspace_dirs("mitre")
    assert default_workspace_dirs("custom") == ["indexes"]


def test_ensure_module_dirs_creates_directories_and_gitkeep(tmp_path: Path) -> None:
    manager = make_manager(tmp_path)

    result = manager.ensure_module_dirs("mitre", ["techniques", "indexes"])

    assert (tmp_path / "vault" / "ws" / "mitre" / "techniques").is_dir()
    assert (tmp_path / "vault" / "ws" / "mitre" / "indexes").is_dir()
    assert (tmp_path / "vault" / "ws" / "mitre" / "techniques" / ".gitkeep").is_file()
    assert len(result.workspace_dirs) == 2
    assert len(result.gitkeep_files) == 2


def test_ensure_module_dirs_can_skip_gitkeep(tmp_path: Path) -> None:
    manager = make_manager(tmp_path, create_gitkeep=False)

    result = manager.ensure_module_dirs("mitre", ["techniques"])

    assert (tmp_path / "vault" / "ws" / "mitre" / "techniques").is_dir()
    assert not (tmp_path / "vault" / "ws" / "mitre" / "techniques" / ".gitkeep").exists()
    assert result.gitkeep_files == []


def test_ensure_module_dirs_can_be_disabled(tmp_path: Path) -> None:
    manager = make_manager(tmp_path, create_directories=False)

    result = manager.ensure_module_dirs("mitre", ["techniques"])

    assert result.workspace_dirs == []
    assert not (tmp_path / "vault" / "ws").exists()


def test_ensure_module_dirs_rejects_traversal(tmp_path: Path) -> None:
    manager = make_manager(tmp_path)

    with pytest.raises(ValueError, match="traversal"):
        manager.ensure_module_dirs("mitre", ["../outside"])


def test_workspace_note_path_is_vault_relative_and_does_not_create_note(tmp_path: Path) -> None:
    manager = make_manager(tmp_path)

    note_path = manager.workspace_note_path(
        "mitre",
        "techniques",
        "mitre:technique:T1059",
        "Command and Scripting Interpreter",
    )

    assert note_path == Path(
        "ws/mitre/techniques/mitre-technique-t1059-command-and-scripting-interpreter.md"
    )
    assert not (tmp_path / "vault" / note_path).exists()


def test_workspace_embed_strips_markdown_suffix(tmp_path: Path) -> None:
    manager = make_manager(tmp_path)
    note_path = Path("ws/mitre/techniques/mitre-technique-T1059.md")

    assert manager.workspace_embed(note_path) == (
        "![[ws/mitre/techniques/mitre-technique-T1059]]"
    )


def test_workspace_embed_rejects_absolute_path(tmp_path: Path) -> None:
    manager = make_manager(tmp_path)

    with pytest.raises(ValueError, match="vault-relative"):
        manager.workspace_embed(tmp_path / "vault" / "ws" / "note.md")


def test_workspace_embed_rejects_non_markdown_path(tmp_path: Path) -> None:
    manager = make_manager(tmp_path)

    with pytest.raises(ValueError, match="Markdown"):
        manager.workspace_embed(Path("ws/mitre/techniques/note.txt"))


def test_workspace_embed_rejects_path_outside_workspace(tmp_path: Path) -> None:
    manager = make_manager(tmp_path)

    with pytest.raises(ValueError, match="workspace root"):
        manager.workspace_embed(Path("kb/mitre/index.md"))
