"""Workspace directory handling.

Workspace notes are user-owned. The generator may create directories and
`.gitkeep` files, but it must not create or overwrite individual note files.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from attackstack.paths import canonical_id_to_filename, safe_join, slugify

GITKEEP_FILENAME = ".gitkeep"


@dataclass
class WorkspaceResult:
    """Files and directories created or ensured by workspace handling."""

    workspace_dirs: list[Path] = field(default_factory=list)
    gitkeep_files: list[Path] = field(default_factory=list)


@dataclass(frozen=True)
class WorkspaceManager:
    """Create workspace directories without creating note files."""

    vault_root: Path
    ws_root: Path
    create_directories: bool = True
    create_gitkeep: bool = True

    def ensure_module_dirs(self, module_name: str, relative_dirs: list[str]) -> WorkspaceResult:
        """Create configured workspace directories for a module."""

        result = WorkspaceResult()
        if not self.create_directories:
            return result

        module_slug = slugify(module_name)
        for relative_dir in relative_dirs:
            directory = safe_join(self.ws_root, module_slug, relative_dir)
            directory.mkdir(parents=True, exist_ok=True)
            result.workspace_dirs.append(directory)
            if self.create_gitkeep:
                gitkeep = directory / GITKEEP_FILENAME
                if not gitkeep.exists():
                    gitkeep.write_text("", encoding="utf-8")
                result.gitkeep_files.append(gitkeep)
        return result

    def workspace_note_path(
        self,
        module_name: str,
        object_type_dir: str,
        canonical_id: str,
        title: str | None = None,
    ) -> Path:
        """Return the vault-relative workspace note path for an object."""

        filename = canonical_id_to_filename(canonical_id, title)
        module_slug = slugify(module_name)
        object_dir = slugify(object_type_dir)
        absolute_path = safe_join(self.ws_root, module_slug, object_dir, filename)
        return absolute_path.relative_to(self.vault_root)

    def workspace_embed(self, vault_relative_note_path: Path) -> str:
        """Return an Obsidian embed for a workspace note path."""

        if vault_relative_note_path.is_absolute():
            raise ValueError("Workspace embed path must be vault-relative.")
        if vault_relative_note_path.suffix != ".md":
            raise ValueError("Workspace embed path must point to a Markdown note.")
        absolute_path = safe_join(self.vault_root, vault_relative_note_path.as_posix())
        if self.ws_root.resolve() not in absolute_path.resolve().parents:
            raise ValueError("Workspace embed path must stay inside the workspace root.")
        embed_target = vault_relative_note_path.with_suffix("").as_posix()
        return f"![[{embed_target}]]"


def default_workspace_dirs(module_name: str) -> list[str]:
    """Return default workspace subdirectories for known modules."""

    if module_name == "mitre":
        return [
            "tactics",
            "techniques",
            "mitigations",
            "tools",
            "data-components",
            "indexes",
        ]
    return ["indexes"]
