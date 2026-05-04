"""Report collection and writing."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from attackstack.cache import source_record_to_json, write_json
from attackstack.models import SourceRecord
from attackstack.paths import safe_join


def utc_now_iso() -> str:
    """Return the current UTC time in ISO 8601 format."""

    return datetime.now(tz=UTC).isoformat()


@dataclass
class ReportCollector:
    """Collect build facts and write reports."""

    build_started_at: str = field(default_factory=utc_now_iso)
    build_finished_at: str = ""
    enabled_modules: list[str] = field(default_factory=list)
    generated_files: list[str] = field(default_factory=list)
    generated_dirs: list[str] = field(default_factory=list)
    indexes_generated: list[str] = field(default_factory=list)
    workspace_dirs: list[str] = field(default_factory=list)
    gitkeep_files: list[str] = field(default_factory=list)
    source_records: list[SourceRecord] = field(default_factory=list)
    source_hashes: dict[str, str] = field(default_factory=dict)
    external_images_cached: list[str] = field(default_factory=list)
    unsafe_html_stripped: list[dict[str, Any]] = field(default_factory=list)
    unresolved_links: list[dict[str, Any]] = field(default_factory=list)
    unresolved_mitre_links: list[dict[str, Any]] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    failed_safety_checks: list[str] = field(default_factory=list)

    def finish(self, finished_at: str | None = None) -> None:
        """Mark the build as finished."""

        self.build_finished_at = finished_at or utc_now_iso()

    def add_source_record(self, module_name: str, record: SourceRecord) -> None:
        """Track a source record and its hash by module name."""

        self.source_records.append(record)
        self.source_hashes[module_name] = record.sha256

    def add_warning(self, message: str) -> None:
        """Track a warning."""

        self.warnings.append(message)

    def add_error(self, message: str) -> None:
        """Track an error."""

        self.errors.append(message)

    def add_unsafe_html_stripped(self, object_id: str, notes: list[str]) -> None:
        """Track stripped HTML without storing raw source snippets."""

        self.unsafe_html_stripped.append({"object_id": object_id, "notes": notes})

    def to_build_report(self) -> dict[str, Any]:
        """Return JSON-safe build report data."""

        return {
            "build_started_at": self.build_started_at,
            "build_finished_at": self.build_finished_at,
            "enabled_modules": self.enabled_modules,
            "pages_generated": len(self.generated_files),
            "indexes_generated": len(self.indexes_generated),
            "workspace_dirs_created": len(self.workspace_dirs),
            "gitkeep_files_created": len(self.gitkeep_files),
            "external_images_cached": len(self.external_images_cached),
            "unsafe_html_stripped": len(self.unsafe_html_stripped),
            "unresolved_links": len(self.unresolved_links),
            "unresolved_mitre_links": len(self.unresolved_mitre_links),
            "warnings": self.warnings,
            "warning_count": len(self.warnings),
            "errors": self.errors,
            "error_count": len(self.errors),
            "failed_safety_checks": self.failed_safety_checks,
            "source_hashes": self.source_hashes,
        }

    def to_source_provenance(self) -> dict[str, Any]:
        """Return JSON-safe source provenance data."""

        return {"sources": [source_record_to_json(record) for record in self.source_records]}

    def to_security_report(self) -> dict[str, Any]:
        """Return JSON-safe security report data."""

        return {
            "unsafe_html_stripped": self.unsafe_html_stripped,
            "external_images_cached": self.external_images_cached,
            "failed_safety_checks": self.failed_safety_checks,
            "unresolved_mitre_links": self.unresolved_mitre_links,
            "warning_count": len(self.warnings),
            "error_count": len(self.errors),
        }

    def to_build_manifest(self) -> dict[str, Any]:
        """Return JSON-safe last-build manifest data."""

        return {
            "build_started_at": self.build_started_at,
            "build_finished_at": self.build_finished_at,
            "generated_files": self.generated_files,
            "generated_dirs": self.generated_dirs,
            "workspace_dirs": self.workspace_dirs,
            "gitkeep_files": self.gitkeep_files,
            "source_hashes": self.source_hashes,
            "modules": self.enabled_modules,
            "warnings": self.warnings,
            "errors": self.errors,
        }


class ReportWriter:
    """Write reports to the configured logs directory."""

    def __init__(self, logs_dir: Path) -> None:
        self.logs_dir = logs_dir

    def write_all(self, collector: ReportCollector) -> None:
        """Write Stage 3 report files."""

        if not collector.build_finished_at:
            collector.finish()
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self.write_build_report(collector)
        self.write_source_provenance(collector)
        self.write_security_report(collector)
        self.write_build_manifest(collector)

    def write_build_report(self, collector: ReportCollector) -> None:
        """Write build report JSON and Markdown."""

        payload = collector.to_build_report()
        write_json(safe_join(self.logs_dir, "build-report.json"), payload)
        write_markdown_report(
            safe_join(self.logs_dir, "build-report.md"),
            "Build Report",
            [
                ("Build started", payload["build_started_at"]),
                ("Build finished", payload["build_finished_at"]),
                ("Enabled modules", ", ".join(payload["enabled_modules"]) or "-"),
                ("Pages generated", str(payload["pages_generated"])),
                ("Indexes generated", str(payload["indexes_generated"])),
                ("Warnings", str(payload["warning_count"])),
                ("Errors", str(payload["error_count"])),
            ],
            payload["warnings"],
            payload["errors"],
        )

    def write_source_provenance(self, collector: ReportCollector) -> None:
        """Write source provenance JSON and Markdown."""

        payload = collector.to_source_provenance()
        write_json(safe_join(self.logs_dir, "source-provenance.json"), payload)
        lines = ["# Source Provenance", ""]
        if not collector.source_records:
            lines.extend(["No source records were collected.", ""])
        for record in collector.source_records:
            lines.extend(
                [
                    f"## {record.name}",
                    "",
                    f"- URL: {record.url}",
                    f"- Local path: {record.local_path}",
                    f"- Version: {record.version or '-'}",
                    f"- Retrieved at: {record.retrieved_at}",
                    f"- SHA256: `{record.sha256}`",
                    "",
                ]
            )
        safe_join(self.logs_dir, "source-provenance.md").write_text(
            "\n".join(lines), encoding="utf-8"
        )

    def write_security_report(self, collector: ReportCollector) -> None:
        """Write security report JSON and Markdown."""

        payload = collector.to_security_report()
        write_json(safe_join(self.logs_dir, "security-report.json"), payload)
        lines = [
            "# Security Report",
            "",
            f"- Unsafe HTML stripped: {len(collector.unsafe_html_stripped)}",
            f"- External images cached: {len(collector.external_images_cached)}",
            f"- Failed safety checks: {len(collector.failed_safety_checks)}",
            f"- Unresolved MITRE links: {len(collector.unresolved_mitre_links)}",
            "",
        ]
        if collector.unsafe_html_stripped:
            lines.extend(["## Unsafe HTML Stripped", ""])
            for item in collector.unsafe_html_stripped:
                lines.append(f"- {item['object_id']}: {'; '.join(item['notes'])}")
            lines.append("")
        safe_join(self.logs_dir, "security-report.md").write_text(
            "\n".join(lines), encoding="utf-8"
        )

    def write_build_manifest(self, collector: ReportCollector) -> None:
        """Write the last build manifest JSON."""

        write_json(
            safe_join(self.logs_dir, "last-build-manifest.json"),
            collector.to_build_manifest(),
        )


def write_markdown_report(
    path: Path,
    title: str,
    facts: list[tuple[str, str]],
    warnings: list[str],
    errors: list[str],
) -> None:
    """Write a small Markdown report with facts, warnings, and errors."""

    lines = [f"# {title}", "", "## Summary", ""]
    for label, value in facts:
        lines.append(f"- {label}: {value}")
    lines.append("")
    lines.extend(render_message_list("Warnings", warnings))
    lines.extend(render_message_list("Errors", errors))
    path.write_text("\n".join(lines), encoding="utf-8")


def render_message_list(title: str, messages: list[str]) -> list[str]:
    """Render warnings or errors as Markdown."""

    lines = [f"## {title}", ""]
    if not messages:
        lines.extend(["None.", ""])
        return lines
    for message in messages:
        lines.append(f"- {message}")
    lines.append("")
    return lines
