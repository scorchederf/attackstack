"""Shared module lifecycle contracts."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol

from attackstack.config import Config
from attackstack.indexes import ObjectIndex
from attackstack.models import KnowledgeObject, SourceRecord
from attackstack.paths import ProjectPaths
from attackstack.reports import ReportCollector


@dataclass(frozen=True)
class ModuleBuildContext:
    """Shared context passed to source modules during a build."""

    config: Config
    paths: ProjectPaths
    no_download: bool = False
    force_download: bool = False
    generator_version: str = "0.1.0"


@dataclass
class ModuleBuildResult:
    """Normalized output returned by a source module build."""

    knowledge_objects: list[KnowledgeObject] = field(default_factory=list)
    generated_files: list[Path] = field(default_factory=list)
    generated_dirs: list[Path] = field(default_factory=list)
    source_record: SourceRecord | None = None
    unsafe_html_notes: dict[str, list[str]] = field(default_factory=dict)


class SourceModule(Protocol):
    """Protocol implemented by buildable source modules."""

    name: str
    manifest: dict[str, Any]

    def workspace_dirs(self) -> list[str]:
        """Return workspace subdirectories this module needs."""

    def build(self, context: ModuleBuildContext, core_index: ObjectIndex) -> ModuleBuildResult:
        """Build this module and return normalized generated output."""


def apply_module_result(
    collector: ReportCollector,
    paths: ProjectPaths,
    module_name: str,
    result: ModuleBuildResult,
    object_index: ObjectIndex,
) -> None:
    """Merge a module result into shared reports and object indexes."""

    collector.generated_files.extend(
        relative_to_root(path, paths.root) for path in result.generated_files
    )
    collector.generated_dirs.extend(
        relative_to_root(path, paths.root) for path in unique_paths(result.generated_dirs)
    )
    for object_id, notes in result.unsafe_html_notes.items():
        collector.add_unsafe_html_stripped(object_id, notes)
    if result.source_record:
        collector.add_source_record(module_name, result.source_record)
    for obj in result.knowledge_objects:
        object_index.add(obj)


def relative_to_root(path: Path, root: Path) -> str:
    """Return a POSIX path relative to the project root."""

    return path.resolve().relative_to(root.resolve()).as_posix()


def unique_paths(paths: list[Path]) -> list[Path]:
    """Return paths in first-seen order without duplicates."""

    seen: set[Path] = set()
    unique: list[Path] = []
    for path in paths:
        resolved = path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        unique.append(path)
    return unique
