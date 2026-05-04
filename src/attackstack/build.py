"""Build, validate, and clean orchestration."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from attackstack.config import Config
from attackstack.indexes import ObjectIndex
from attackstack.markdown import render_generated_markdown, utc_now_iso
from attackstack.modules import core_module_names, get_module, list_module_rows
from attackstack.modules.base import (
    ModuleBuildContext,
    apply_module_result,
    relative_to_root,
)
from attackstack.paths import ProjectPaths, safe_join
from attackstack.reports import ReportCollector, ReportWriter
from attackstack.safety import (
    ensure_generated_file_can_be_deleted,
    ensure_generated_file_can_be_overwritten,
)
from attackstack.workspace import WorkspaceManager


@dataclass(frozen=True)
class BuildOptions:
    """CLI-controlled build options."""

    modules: list[str] = field(default_factory=list)
    no_download: bool = False
    force_download: bool = False
    clean: bool = False
    dry_run: bool = False
    include_code_snippets: bool = True


@dataclass(frozen=True)
class ValidationResult:
    """Validation result for config and local inputs."""

    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def run_build(config: Config, paths: ProjectPaths, options: BuildOptions) -> ReportCollector:
    """Run enabled modules and write generated output."""

    validation = validate_project(config, paths, selected_modules=options.modules)
    if not validation.ok:
        raise ValueError("; ".join(validation.errors))

    enabled_modules = enabled_module_names(config, options.modules)
    collector = ReportCollector()
    collector.enabled_modules.extend(enabled_modules)
    for warning in validation.warnings:
        collector.add_warning(warning)

    if options.clean or bool(config.section("build").get("clean_generated", True)):
        clean_result = clean_generated_content(paths)
        collector.generated_files.extend(clean_result.deleted_files)

    if options.dry_run or bool(config.section("build").get("dry_run", False)):
        collector.finish()
        return collector

    workspace_manager = WorkspaceManager(
        vault_root=paths.vault,
        ws_root=paths.ws,
        create_directories=bool(config.section("workspace").get("create_directories", True)),
        create_gitkeep=bool(config.section("workspace").get("create_gitkeep", True)),
    )
    for module_name in enabled_modules:
        workspace_result = workspace_manager.ensure_module_dirs(
            module_name,
            get_module(module_name).workspace_dirs(),
        )
        collector.workspace_dirs.extend(
            relative_to_root(path, paths.root) for path in workspace_result.workspace_dirs
        )
        collector.gitkeep_files.extend(
            relative_to_root(path, paths.root) for path in workspace_result.gitkeep_files
        )

    combined_index = ObjectIndex()
    context = ModuleBuildContext(
        config=config,
        paths=paths,
        no_download=options.no_download,
        force_download=options.force_download,
        generator_version=str(config.section("project").get("generator_version", "0.1.0")),
    )
    for module_name in enabled_modules:
        module = get_module(module_name)
        module_result = module.build(context, combined_index)
        apply_module_result(collector, paths, module_name, module_result, combined_index)

    if collector.unresolved_mitre_links and bool(
        config.section("safety").get("fail_on_unresolved_mitre_links", True)
    ):
        raise ValueError("Unresolved MITRE links found during build.")

    write_root_indexes(paths, enabled_modules)
    collector.generated_files.append("vault/kb/index.md")
    combined_index.write(safe_join(paths.cache, "indexes"))

    if bool(config.section("build").get("write_reports", True)):
        ReportWriter(paths.logs).write_all(collector)
    else:
        collector.finish()
    return collector


def remove_section(content: str, heading: str) -> str:
    """Remove a Markdown H2 section from generated page content."""

    lines = content.splitlines()
    kept: list[str] = []
    skip = False
    heading_line = f"## {heading}"
    for line in lines:
        if line == heading_line:
            skip = True
            continue
        if skip and line.startswith("## "):
            skip = False
        if not skip:
            kept.append(line)
    return "\n".join(kept).rstrip() + "\n"


@dataclass(frozen=True)
class CleanResult:
    """Files deleted by a safe clean."""

    deleted_files: list[str] = field(default_factory=list)


def clean_generated_content(paths: ProjectPaths) -> CleanResult:
    """Delete generated kb files only when they contain the generated marker."""

    deleted: list[str] = []
    if not paths.kb.exists():
        return CleanResult(deleted_files=deleted)
    candidates: list[Path] = []
    for filename in ["index.md", "all-pages.md", "all-modules.md", "relationship-map.md"]:
        path = paths.kb / filename
        if path.exists():
            candidates.append(path)
    for dirname in ["mitre", "lolbas"]:
        directory = paths.kb / dirname
        if directory.exists():
            candidates.extend(sorted(directory.rglob("*.md")))
    for path in candidates:
        ensure_generated_file_can_be_deleted(path)
        path.unlink()
        deleted.append(relative_to_root(path, paths.root))
    return CleanResult(deleted_files=deleted)


def validate_project(
    config: Config,
    paths: ProjectPaths,
    selected_modules: list[str] | None = None,
) -> ValidationResult:
    """Validate config, module dependencies, templates, docs, and cache expectations."""

    errors: list[str] = []
    warnings: list[str] = []
    try:
        enabled = enabled_module_names(config, selected_modules or [])
    except ValueError as error:
        return ValidationResult(errors=[str(error)])
    missing_core = [name for name in core_module_names() if name not in enabled]
    if missing_core:
        errors.append(f"Core module(s) are required: {', '.join(missing_core)}")
    for path in [paths.vault, paths.kb, paths.ws, paths.cache, paths.logs, paths.templates]:
        if not path.is_absolute():
            errors.append(f"Resolved path is not absolute: {path}")
    for module_name in enabled:
        page_template = paths.templates / "default" / module_name / "page.md"
        if not page_template.exists():
            errors.append(f"Missing default page template: {page_template}")
    required_docs = [
        paths.root / "docs" / "index.md",
        paths.root / "docs" / "09-writing-a-module.md",
        paths.vault / "kb" / "help" / "index.md",
    ]
    for doc_path in required_docs:
        if not doc_path.exists():
            errors.append(f"Missing required documentation: {doc_path}")
    if not enabled:
        warnings.append("No modules are enabled.")
    return ValidationResult(warnings=warnings, errors=errors)


def enabled_module_names(config: Config, selected_modules: list[str] | None = None) -> list[str]:
    """Return enabled module names sorted by configured order, with core modules first."""

    selected = set(selected_modules or [])
    available = {row["name"] for row in list_module_rows(config)}
    unknown = selected - available
    if unknown:
        raise ValueError(f"Unknown module(s): {', '.join(sorted(unknown))}")
    rows = []
    for row in list_module_rows(config):
        if row["core"]:
            rows.append(row)
        elif selected:
            if row["name"] in selected:
                rows.append(row)
        elif row["enabled"]:
            rows.append(row)
    seen: set[str] = set()
    ordered = []
    for row in rows:
        if row["name"] in seen:
            continue
        seen.add(row["name"])
        ordered.append(row["name"])
    return ordered


def write_root_indexes(paths: ProjectPaths, enabled_modules: list[str]) -> None:
    """Write root generated kb index files."""

    module_lines = []
    if "mitre" in enabled_modules:
        module_lines.append("- [[kb/mitre/index|MITRE ATT&CK]] - Base ATT&CK knowledge pages.")
    if not module_lines:
        module_lines.append("No modules were generated.")
    body = "\n".join(["## Modules", "", *module_lines])
    path = safe_join(paths.kb, "index.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    ensure_generated_file_can_be_overwritten(path)
    path.write_text(
        render_generated_markdown(root_index_metadata(path), body),
        encoding="utf-8",
    )


def root_index_metadata(path: Path) -> dict[str, object]:
    """Return metadata for the root vault kb index."""

    return {
        "title": "Knowledge Base Index",
        "canonical_id": "attackstack:index:kb",
        "object_type": "index",
        "module": "attackstack",
        "kb_path": path.as_posix(),
        "ws_path": "",
        "generated": True,
        "generated_at": utc_now_iso(),
        "generated_by": "attackstack",
        "generator_version": "0.1.0",
        "source_name": "attackstack",
        "source_url": "",
        "source_version": "",
        "source_retrieved_at": "",
        "source_sha256": "",
        "tags": ["attackstack", "kb", "index"],
        "aliases": ["Knowledge Base Index"],
        "content_safety": "documentation_only",
        "contains_code": False,
        "contains_offensive_content": False,
        "execution_allowed": False,
        "html_sanitized": True,
        "external_images_cached": False,
        "unsafe_content_removed": False,
        "unsafe_content_notes": [],
        "related_mitre_ids": [],
        "related_canonical_ids": [],
        "related_pages": [],
        "relationships": [],
    }


def validation_to_text(result: ValidationResult) -> str:
    """Render validation result for CLI output."""

    lines = ["Validation passed." if result.ok else "Validation failed."]
    for warning in result.warnings:
        lines.append(f"WARNING: {warning}")
    for error in result.errors:
        lines.append(f"ERROR: {error}")
    return "\n".join(lines)
