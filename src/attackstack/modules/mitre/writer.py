"""MITRE ATT&CK page writer."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from attackstack.markdown import render_generated_markdown, utc_now_iso, wikilink
from attackstack.models import KnowledgeObject
from attackstack.modules.mitre.parser import MITRE_SOURCE_NAME, MitreParsedObject
from attackstack.paths import safe_join, slugify
from attackstack.safety import ensure_generated_file_can_be_overwritten, strip_unsafe_html
from attackstack.templates import TemplateLoader, render_template
from attackstack.workspace import WorkspaceManager

MITRE_FOLDER_BY_TYPE = {
    "tactic": "tactics",
    "technique": "techniques",
    "subtechnique": "techniques",
    "mitigation": "mitigations",
    "tool": "tools",
    "data_component": "data-components",
    "detection_strategy": "detection-strategies",
    "analytic": "analytics",
}

MITRE_INDEX_TITLES = {
    "tactics": "MITRE Tactics",
    "techniques": "MITRE Techniques And Subtechniques",
    "mitigations": "MITRE Mitigations",
    "tools": "MITRE Tools",
    "data-components": "MITRE Data Components",
    "detection-strategies": "MITRE Detection Strategies",
    "analytics": "MITRE Analytics",
}

INDEX_DESCRIPTIONS = {
    "tactics": "Tactics describe the adversary goal behind related techniques.",
    "techniques": "Techniques and subtechniques describe adversary behavior.",
    "mitigations": "Mitigations describe defensive controls that can reduce technique impact.",
    "tools": (
        "Tools describe non-malware software referenced by ATT&CK and the techniques "
        "they can support."
    ),
    "data-components": (
        "Data components describe observable telemetry fields and events used by analytics."
    ),
    "detection-strategies": (
        "Detection strategies group analytics that detect one or more ATT&CK techniques."
    ),
    "analytics": (
        "Analytics describe concrete detection logic, log sources, tunable fields, and "
        "related data components."
    ),
}


@dataclass
class MitreWriteResult:
    """Result details from writing MITRE pages."""

    knowledge_objects: list[KnowledgeObject] = field(default_factory=list)
    generated_files: list[Path] = field(default_factory=list)
    generated_dirs: list[Path] = field(default_factory=list)
    unsafe_html_notes: dict[str, list[str]] = field(default_factory=dict)


@dataclass(frozen=True)
class MitreWriter:
    """Write MITRE objects and indexes into the vault."""

    vault_root: Path
    kb_root: Path
    ws_root: Path
    template_root: Path
    generator_version: str = "0.1.0"
    source_version: str = ""
    source_retrieved_at: str = ""
    source_sha256: str = ""
    generated_at: str = field(default_factory=utc_now_iso)

    def write(self, parsed_objects: list[MitreParsedObject]) -> MitreWriteResult:
        """Write MITRE pages and indexes."""

        result = MitreWriteResult()
        loader = TemplateLoader(self.template_root)
        workspace_manager = WorkspaceManager(vault_root=self.vault_root, ws_root=self.ws_root)
        knowledge_objects = [self.to_knowledge_object(item) for item in parsed_objects]

        for obj, parsed in zip(knowledge_objects, parsed_objects, strict=True):
            body = self.render_page_body(
                loader,
                workspace_manager,
                obj,
                parsed,
                knowledge_objects,
            )
            metadata = self.page_metadata(obj, parsed)
            output_path = safe_join(self.vault_root, obj.kb_path.as_posix())
            output_path.parent.mkdir(parents=True, exist_ok=True)
            ensure_generated_file_can_be_overwritten(output_path)
            output_path.write_text(render_generated_markdown(metadata, body), encoding="utf-8")
            result.generated_files.append(output_path)
            result.generated_dirs.append(output_path.parent)
            result.knowledge_objects.append(obj)
            if metadata["unsafe_content_notes"]:
                result.unsafe_html_notes[obj.canonical_id] = metadata["unsafe_content_notes"]

        index_files = self.write_indexes(knowledge_objects, parsed_objects)
        result.generated_files.extend(index_files)
        result.generated_dirs.extend(path.parent for path in index_files)
        return result

    def to_knowledge_object(self, parsed: MitreParsedObject) -> KnowledgeObject:
        """Convert a parsed MITRE object into a KnowledgeObject."""

        folder = MITRE_FOLDER_BY_TYPE[parsed.object_type]
        filename = mitre_source_style_filename(parsed)
        kb_path = Path("kb") / "mitre" / folder / filename
        ws_path = Path("ws") / "mitre" / folder / filename
        sanitized_description = strip_unsafe_html(parsed.description).text
        return KnowledgeObject(
            title=parsed.title,
            canonical_id=parsed.canonical_id,
            object_type=parsed.object_type,
            module="mitre",
            description=short_description(sanitized_description),
            kb_path=kb_path,
            ws_path=ws_path,
            source_name=MITRE_SOURCE_NAME,
            source_url=parsed.source_url,
            source_version=self.source_version,
            source_sha256=self.source_sha256,
            aliases=parsed.aliases,
            tags=["attackstack", "kb", "mitre", parsed.object_type],
            related_mitre_ids=[parsed.mitre_id],
            related_canonical_ids=sorted({parsed.canonical_id, *parsed.related_object_ids}),
            metadata={
                "mitre_id": parsed.mitre_id,
                "mitre_stix_id": parsed.stix_id,
                "mitre_type": parsed.stix_type,
                "mitre_revoked": parsed.revoked,
                "mitre_deprecated": parsed.deprecated,
                "mitre_tactic_ids": parsed.tactic_ids,
                "mitre_related_object_ids": parsed.related_object_ids,
                "mitre_analytic_refs": parsed.analytic_refs,
                "mitre_log_source_references": parsed.log_source_references,
                "mitre_log_sources": parsed.log_sources,
                "mitre_mutable_elements": parsed.mutable_elements,
            },
            body={"description": parsed.description},
            contains_code=False,
            contains_offensive_content=False,
        )

    def render_page_body(
        self,
        loader: TemplateLoader,
        workspace_manager: WorkspaceManager,
        obj: KnowledgeObject,
        parsed: MitreParsedObject,
        all_objects: list[KnowledgeObject],
    ) -> str:
        """Render a MITRE page body from a template."""

        warning = ""
        if parsed.revoked:
            warning = "> [!warning] This MITRE object is revoked.\n\n"
        elif parsed.deprecated:
            warning = "> [!warning] This MITRE object is deprecated.\n\n"

        description = strip_unsafe_html(parsed.description)
        description_text = render_mitre_rich_text(description.text, all_objects, parsed)
        if not description_text and obj.object_type == "detection_strategy":
            description_text = detection_strategy_description(obj, all_objects)
        description_block = description_info_block(description_text or obj.description)
        workspace_embed = workspace_manager.workspace_embed(obj.ws_path)
        body = render_template(
            loader.load_template("mitre", "page.md"),
            {
                "summary": obj.description or "No summary is available.",
                "description": description_text or obj.description,
                "description_block": description_block,
                "workspace_embed": workspace_embed,
                "related_wikilinks": "",
                "references": "",
            },
        )
        body = remove_markdown_sections(body, ["Workspace Notes", "Related Pages", "References"])
        if "{description_block}" not in loader.load_template("mitre", "page.md"):
            body = f"{description_block}\n\n{body}"
        body = f"{warning}{body}\n\n{workspace_embed}"
        if obj.object_type == "tactic":
            tactic_section = tactic_technique_section(obj, all_objects)
            if tactic_section:
                body = f"{body}\n\n{tactic_section}"
        if obj.object_type == "technique":
            subtechnique_section = subtechniques_section(obj, all_objects)
            if subtechnique_section:
                body = f"{body}\n\n{subtechnique_section}"
        relationship_sections = relationship_sections_for_object(obj, all_objects)
        if relationship_sections:
            body = f"{body}\n\n{relationship_sections}"
        metadata = metadata_callout(obj, parsed, all_objects)
        if metadata:
            body = f"{body}\n\n{metadata}"
        return body

    def page_metadata(self, obj: KnowledgeObject, parsed: MitreParsedObject) -> dict[str, Any]:
        """Build strict common and MITRE-specific metadata."""

        sanitized = strip_unsafe_html(parsed.description)
        return {
            "title": obj.title,
            "canonical_id": obj.canonical_id,
            "object_type": obj.object_type,
            "module": obj.module,
            "kb_path": obj.kb_path.as_posix(),
            "ws_path": obj.ws_path.as_posix(),
            "generated": True,
            "generated_at": self.generated_at,
            "generated_by": "attackstack",
            "generator_version": self.generator_version,
            "source_name": MITRE_SOURCE_NAME,
            "source_url": obj.source_url,
            "source_version": self.source_version,
            "source_retrieved_at": self.source_retrieved_at,
            "source_sha256": self.source_sha256,
            "tags": obj.tags,
            "aliases": obj.aliases,
            "content_safety": "documentation_only",
            "contains_code": obj.contains_code,
            "contains_offensive_content": obj.contains_offensive_content,
            "execution_allowed": False,
            "html_sanitized": True,
            "external_images_cached": False,
            "unsafe_content_removed": sanitized.unsafe_content_removed,
            "unsafe_content_notes": sanitized.notes,
            "related_mitre_ids": obj.related_mitre_ids,
            "related_canonical_ids": obj.related_canonical_ids,
            "related_pages": obj.related_pages,
            "relationships": [],
            "mitre_id": parsed.mitre_id,
            "mitre_stix_id": parsed.stix_id,
            "mitre_type": parsed.stix_type,
            "mitre_domain": "enterprise-attack",
            "mitre_version": self.source_version,
            "mitre_created": parsed.created,
            "mitre_modified": parsed.modified,
            "mitre_revoked": parsed.revoked,
            "mitre_deprecated": parsed.deprecated,
            "mitre_platforms": parsed.platforms,
            "mitre_tactics": parsed.tactics,
            "mitre_tactic_ids": parsed.tactic_ids,
            "mitre_data_components": parsed.data_components,
            "mitre_analytic_refs": parsed.analytic_refs,
            "mitre_log_source_references": parsed.log_source_references,
            "mitre_log_sources": parsed.log_sources,
            "mitre_mutable_elements": parsed.mutable_elements,
            "mitre_mitigations": [],
            "contributors": parsed.contributors,
            "external_references": parsed.external_references,
            "mitre_url": parsed.source_url,
            "version": str(parsed.raw.get("x_mitre_version", "")),
        }

    def write_indexes(
        self,
        objects: list[KnowledgeObject],
        parsed_objects: list[MitreParsedObject],
    ) -> list[Path]:
        """Write MITRE module indexes and revoked/deprecated report."""

        generated: list[Path] = []
        module_index = safe_join(self.kb_root, "mitre", "index.md")
        module_index_content = render_generated_markdown(
            index_metadata("MITRE ATT&CK", module_index),
            root_index_body(),
        )
        generated.append(
            write_generated_file(
                module_index,
                module_index_content,
            )
        )
        parsed_by_canonical = {
            f"mitre:{item.object_type}:{item.mitre_id}": item.description
            for item in parsed_objects
        }
        for folder, title in MITRE_INDEX_TITLES.items():
            entries = [obj for obj in objects if obj.kb_path.parts[2] == folder]
            index_path = safe_join(self.kb_root, "mitre", folder, "index.md")
            if folder == "tactics":
                body = tactic_index_body(title, entries, parsed_by_canonical)
            elif folder == "mitigations":
                body = mitigation_index_body(title, entries, objects)
            elif folder == "tools":
                body = tool_index_body(title, entries, objects)
            elif folder == "data-components":
                body = data_component_index_body(title, entries, objects)
            elif folder == "detection-strategies":
                body = detection_strategy_index_body(title, entries, objects)
            elif folder == "analytics":
                body = analytic_index_body(title, entries, objects)
            else:
                body = index_body(title, entries, folder=folder)
            generated.append(
                write_generated_file(
                    index_path,
                    render_generated_markdown(
                        index_metadata(title, index_path),
                        body,
                    ),
                )
            )
        revoked_report = safe_join(self.kb_root.parent.parent, "logs", "revoked-and-deprecated.md")
        revoked_report.parent.mkdir(parents=True, exist_ok=True)
        revoked_report.write_text(revoked_deprecated_report(objects), encoding="utf-8")
        generated.append(revoked_report)
        return generated


def write_generated_file(path: Path, content: str) -> Path:
    """Write a generated file after marker-based overwrite checks."""

    path.parent.mkdir(parents=True, exist_ok=True)
    ensure_generated_file_can_be_overwritten(path)
    path.write_text(content, encoding="utf-8")
    return path


def index_metadata(title: str, path: Path) -> dict[str, Any]:
    """Return common metadata for generated MITRE index pages."""

    return {
        "title": title,
        "canonical_id": f"mitre:index:{slugify(title)}",
        "object_type": "index",
        "module": "mitre",
        "kb_path": path.as_posix(),
        "ws_path": "",
        "generated": True,
        "generated_at": utc_now_iso(),
        "generated_by": "attackstack",
        "generator_version": "0.1.0",
        "source_name": MITRE_SOURCE_NAME,
        "source_url": "",
        "source_version": "",
        "source_retrieved_at": "",
        "source_sha256": "",
        "tags": ["attackstack", "kb", "mitre", "index"],
        "aliases": [title],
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


def root_index_body() -> str:
    """Render the MITRE module root index body."""

    return "\n".join(
        [
            "## Map",
            "",
            "```text",
            "Tactics",
            "  -> Techniques / Subtechniques",
            "       -> Detection Strategies",
            "            -> Analytics",
            "                 -> Data Components",
            "",
            "Tools -> Techniques / Subtechniques",
            "Mitigations -> Techniques / Subtechniques",
            "```",
            "",
            "## Sections",
            "",
            "- [[kb/mitre/tactics/index|Tactics]] - ATT&CK tactical goals.",
            "- [[kb/mitre/techniques/index|Techniques]] - ATT&CK techniques and subtechniques.",
            "- [[kb/mitre/mitigations/index|Mitigations]] - ATT&CK mitigations.",
            "- [[kb/mitre/tools/index|Tools]] - ATT&CK software tools excluding malware.",
            "- [[kb/mitre/data-components/index|Data Components]] - ATT&CK data components.",
            "- [[kb/mitre/detection-strategies/index|Detection Strategies]] - "
            "ATT&CK detection strategies.",
            "- [[kb/mitre/analytics/index|Analytics]] - ATT&CK analytics.",
        ]
    )


def index_body(
    title: str,
    objects: list[KnowledgeObject],
    *,
    folder: str = "",
) -> str:
    """Render an index page body."""

    lines = [f"## {title}", ""]
    if folder in INDEX_DESCRIPTIONS:
        lines.extend([INDEX_DESCRIPTIONS[folder], ""])
    if not objects:
        lines.append("No pages generated.")
        return "\n".join(lines)

    if any(obj.object_type == "subtechnique" for obj in objects):
        return technique_index_body(title, objects)

    for obj in sorted(objects, key=mitre_sort_key):
        lines.append(index_entry(obj))
    return "\n".join(lines)


def technique_index_body(title: str, objects: list[KnowledgeObject]) -> str:
    """Render techniques with subtechniques grouped under parent techniques."""

    lines = [f"## {title}", ""]
    lines.extend([INDEX_DESCRIPTIONS["techniques"], ""])
    techniques = [obj for obj in objects if obj.object_type == "technique"]
    subtechniques = [obj for obj in objects if obj.object_type == "subtechnique"]
    subtechniques_by_parent: dict[str, list[KnowledgeObject]] = {}
    for obj in subtechniques:
        parent_id = parent_technique_id(str(obj.metadata.get("mitre_id", "")))
        subtechniques_by_parent.setdefault(parent_id, []).append(obj)

    rendered_subtechniques: set[str] = set()
    for technique in sorted(techniques, key=mitre_sort_key):
        lines.append(index_entry(technique))
        technique_id = str(technique.metadata.get("mitre_id", ""))
        grouped_subtechniques = subtechniques_by_parent.get(technique_id, [])
        for subtechnique in sorted(grouped_subtechniques, key=mitre_sort_key):
            lines.append(f"  {index_entry(subtechnique)}")
            rendered_subtechniques.add(subtechnique.canonical_id)

    orphaned = [
        obj for obj in subtechniques if obj.canonical_id not in rendered_subtechniques
    ]
    if orphaned:
        lines.extend(["", "## Subtechniques Without Generated Parent", ""])
        for subtechnique in sorted(orphaned, key=mitre_sort_key):
            lines.append(index_entry(subtechnique))
    return "\n".join(lines)


def index_entry(obj: KnowledgeObject) -> str:
    """Render one index list entry."""

    label = f"{obj.metadata.get('mitre_id', '')} - {obj.title}".strip(" -")
    return f"- {wikilink(obj.kb_path.as_posix(), label)}"


def detection_strategy_index_body(
    title: str,
    strategies: list[KnowledgeObject],
    all_objects: list[KnowledgeObject],
) -> str:
    """Render detection strategies grouped by parent technique."""

    lines = [
        f"## {title}",
        "",
        INDEX_DESCRIPTIONS["detection-strategies"],
        "",
        (
            "Use this page as a coverage map. Click a technique to review its full "
            "detect section, including detection strategies, analytics, log sources, "
            "mutable elements, and data components."
        ),
        "",
    ]
    if not strategies:
        lines.append("No pages generated.")
        return "\n".join(lines)

    strategy_ids = {strategy.canonical_id for strategy in strategies}
    techniques = [obj for obj in all_objects if obj.object_type == "technique"]
    subtechniques_by_parent = subtechniques_by_parent_id(all_objects)
    tactics = [obj for obj in all_objects if obj.object_type == "tactic"]

    rendered: set[str] = set()
    rendered_techniques: set[str] = set()
    for tactic in sorted(tactics, key=mitre_sort_key):
        tactic_id = str(tactic.metadata.get("mitre_id", ""))
        tactic_rows = [
            technique
            for technique in techniques
            if tactic_id in technique.metadata.get("mitre_tactic_ids", [])
            and detection_strategy_coverage_counts(
                technique,
                strategies,
                strategy_ids,
                subtechniques_by_parent,
            )
            != (0, 0)
        ]
        if not tactic_rows:
            continue
        lines.append(f"### {wikilink(tactic.kb_path.as_posix(), tactic.title)}")
        for technique in sorted(tactic_rows, key=mitre_sort_key):
            parent_count, subtechnique_count = detection_strategy_coverage_counts(
                technique,
                strategies,
                strategy_ids,
                subtechniques_by_parent,
            )
            lines.append(
                detection_strategy_coverage_line(
                    technique,
                    parent_count,
                    subtechnique_count,
                )
            )
            rendered_techniques.add(technique.canonical_id)
            for strategy in strategies_for_technique(technique, strategies, strategy_ids):
                rendered.add(strategy.canonical_id)
            for subtechnique in subtechniques_by_parent.get(
                str(technique.metadata.get("mitre_id", "")),
                [],
            ):
                for strategy in strategies_for_technique(subtechnique, strategies, strategy_ids):
                    rendered.add(strategy.canonical_id)
        lines.append("")

    ungrouped_techniques = [
        technique
        for technique in techniques
        if technique.canonical_id not in rendered_techniques
        and detection_strategy_coverage_counts(
            technique,
            strategies,
            strategy_ids,
            subtechniques_by_parent,
        )
        != (0, 0)
    ]
    if ungrouped_techniques:
        lines.extend(["## Techniques Without Tactic Grouping", ""])
        for technique in sorted(ungrouped_techniques, key=mitre_sort_key):
            parent_count, subtechnique_count = detection_strategy_coverage_counts(
                technique,
                strategies,
                strategy_ids,
                subtechniques_by_parent,
            )
            lines.append(
                detection_strategy_coverage_line(
                    technique,
                    parent_count,
                    subtechnique_count,
                )
            )

    ungrouped = [strategy for strategy in strategies if strategy.canonical_id not in rendered]
    if ungrouped:
        lines.extend(["", "## Ungrouped Detection Strategies", ""])
        for strategy in sorted(ungrouped, key=mitre_sort_key):
            lines.append(index_entry(strategy))
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def detection_strategy_coverage_line(
    technique: KnowledgeObject,
    parent_count: int,
    subtechnique_count: int,
) -> str:
    """Render a compact detection strategy coverage line for one technique."""

    parent_summary = plural_count(parent_count, "parent strategy", "parent strategies")
    subtechnique_summary = plural_count(
        subtechnique_count,
        "subtechnique covered",
        "subtechniques covered",
    )
    return f"{index_entry(technique)} - {parent_summary}, {subtechnique_summary}"


def detection_strategy_coverage_counts(
    technique: KnowledgeObject,
    strategies: list[KnowledgeObject],
    strategy_ids: set[str],
    subtechniques_by_parent: dict[str, list[KnowledgeObject]],
) -> tuple[int, int]:
    """Return parent strategy count and covered subtechnique count for a technique."""

    parent_count = len(strategies_for_technique(technique, strategies, strategy_ids))
    technique_id = str(technique.metadata.get("mitre_id", ""))
    subtechnique_count = sum(
        1
        for subtechnique in subtechniques_by_parent.get(technique_id, [])
        if strategies_for_technique(subtechnique, strategies, strategy_ids)
    )
    return parent_count, subtechnique_count


def strategies_for_technique(
    technique: KnowledgeObject,
    strategies: list[KnowledgeObject],
    strategy_ids: set[str],
) -> list[KnowledgeObject]:
    """Return detection strategies related to a technique or subtechnique."""

    related_strategy_ids = [
        related_id
        for related_id in technique.metadata.get("mitre_related_object_ids", [])
        if related_id in strategy_ids
    ]
    return sorted(
        [strategy for strategy in strategies if strategy.canonical_id in related_strategy_ids],
        key=mitre_sort_key,
    )


def analytic_index_body(
    title: str,
    analytics: list[KnowledgeObject],
    all_objects: list[KnowledgeObject],
) -> str:
    """Render analytics grouped by detection strategy."""

    lines = [
        f"## {title}",
        "",
        INDEX_DESCRIPTIONS["analytics"],
        "",
        (
            "Use this page as a strategy coverage map. Click a detection strategy to "
            "review its analytics, log sources, mutable elements, and data components."
        ),
        "",
    ]
    if not analytics:
        lines.append("No pages generated.")
        return "\n".join(lines)

    analytic_ids = {analytic.canonical_id for analytic in analytics}
    strategies = [obj for obj in all_objects if obj.object_type == "detection_strategy"]
    rendered: set[str] = set()
    for strategy in sorted(strategies, key=mitre_sort_key):
        related = [
            analytic
            for analytic in analytics
            if analytic.canonical_id in strategy.metadata.get("mitre_related_object_ids", [])
            and analytic.canonical_id in analytic_ids
        ]
        if not related:
            continue
        families = log_source_families_for_analytics(related)
        components = data_component_domains_for_analytics(related, all_objects)
        lines.append(
            f"{index_entry(strategy)} - "
            f"{plural_count(len(related), 'analytic', 'analytics')}, "
            f"{plural_count(len(families), 'log source family', 'log source families')}, "
            f"{plural_count(len(components), 'data component family', 'data component families')}"
        )
        rendered.update(analytic.canonical_id for analytic in related)

    ungrouped = [analytic for analytic in analytics if analytic.canonical_id not in rendered]
    if ungrouped:
        lines.extend(["", "## Analytics Without Detection Strategy", ""])
        for analytic in sorted(ungrouped, key=mitre_sort_key):
            lines.append(analytic_index_entry(analytic))
    return "\n".join(lines)


def log_source_families_for_analytics(analytics: list[KnowledgeObject]) -> set[str]:
    """Return normalized log source families used by analytics."""

    families: set[str] = set()
    for analytic in analytics:
        for source in log_source_lines_from_metadata(analytic.metadata):
            family = log_source_family(source.removeprefix("- "))
            if family:
                families.add(family)
    return families


def data_component_domains_for_analytics(
    analytics: list[KnowledgeObject],
    all_objects: list[KnowledgeObject],
) -> set[str]:
    """Return normalized data component domains used by analytics."""

    component_ids = {
        related_id
        for analytic in analytics
        for related_id in analytic.metadata.get("mitre_related_object_ids", [])
    }
    return {
        data_component_domain(component)
        for component in all_objects
        if component.object_type == "data_component"
        and component.canonical_id in component_ids
    }


def analytic_index_entry(analytic: KnowledgeObject) -> str:
    """Render one analytics index entry with its useful detection summary."""

    mitre_id = str(analytic.metadata.get("mitre_id", ""))
    label_text = analytic.description if analytic.description else analytic.title
    label = f"{mitre_id} - {short_description(label_text)}".strip(" -")
    return f"- {wikilink(analytic.kb_path.as_posix(), label)}"


def data_component_index_body(
    title: str,
    components: list[KnowledgeObject],
    all_objects: list[KnowledgeObject],
) -> str:
    """Render data components grouped by normalized telemetry domain."""

    lines = [
        f"## {title}",
        "",
        INDEX_DESCRIPTIONS["data-components"],
        "",
        (
            "Use this page as a telemetry coverage map. Click a data component to "
            "review the analytics that use it, then drill into detection strategies, "
            "log sources, and mutable elements."
        ),
        "",
    ]
    if not components:
        lines.append("No pages generated.")
        return "\n".join(lines)

    grouped: dict[str, list[KnowledgeObject]] = {}
    for component in components:
        grouped.setdefault(data_component_domain(component), []).append(component)

    for domain in sorted(grouped):
        lines.append(f"### {domain}")
        for component in sorted(grouped[domain], key=mitre_sort_key):
            analytics = analytics_for_data_component(component, all_objects)
            strategies = detection_strategies_for_analytics(analytics, all_objects)
            families = {
                log_source_family(source.removeprefix("- "))
                for source in log_source_lines_from_metadata(component.metadata)
            }
            families.discard("")
            lines.append(
                f"{index_entry(component)} - "
                f"{plural_count(len(analytics), 'analytic', 'analytics')}, "
                f"{plural_count(len(strategies), 'strategy', 'strategies')}, "
                f"{plural_count(len(families), 'log source family', 'log source families')}"
            )
        lines.append("")

    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines)


def analytics_for_data_component(
    component: KnowledgeObject,
    all_objects: list[KnowledgeObject],
) -> list[KnowledgeObject]:
    """Return analytics that reference a data component."""

    return sorted(
        [
            obj
            for obj in all_objects
            if obj.object_type == "analytic"
            and component.canonical_id in obj.metadata.get("mitre_related_object_ids", [])
        ],
        key=mitre_sort_key,
    )


def detection_strategies_for_analytics(
    analytics: list[KnowledgeObject],
    all_objects: list[KnowledgeObject],
) -> list[KnowledgeObject]:
    """Return detection strategies linked to analytics."""

    analytic_ids = {analytic.canonical_id for analytic in analytics}
    return sorted(
        [
            obj
            for obj in all_objects
            if obj.object_type == "detection_strategy"
            and any(
                related_id in analytic_ids
                for related_id in obj.metadata.get("mitre_related_object_ids", [])
            )
        ],
        key=mitre_sort_key,
    )


def log_source_family(source: str) -> str:
    """Return a compact family name for a log source string."""

    name = source.split(" - ", 1)[0].strip()
    if not name:
        return ""
    return name.split(":", 1)[0].strip()


def plural_count(count: int, singular: str, plural: str) -> str:
    """Render a count with a pluralized label."""

    return f"{count} {singular if count == 1 else plural}"


DATA_COMPONENT_DOMAINS = [
    "Active Directory",
    "Application Log",
    "Certificate",
    "Cloud Service",
    "Cloud Storage",
    "Container",
    "Domain Name",
    "Drive",
    "Driver",
    "File",
    "Firewall",
    "Firmware",
    "Group",
    "Host",
    "Image",
    "Instance",
    "Internet Scan",
    "Kernel",
    "Logon Session",
    "Module",
    "Named Pipe",
    "Network Share",
    "Network Traffic",
    "OS API",
    "Persona",
    "Pod",
    "Process",
    "Scheduled Job",
    "Script",
    "Service",
    "Snapshot",
    "User Account",
    "Volume",
    "Web Credential",
    "Windows Registry",
    "WMI",
]

DATA_COMPONENT_DOMAIN_ALIASES = {
    "Active DNS": "Domain Name",
    "Domain Registration": "Domain Name",
    "Network Connection": "Network Traffic",
    "Passive DNS": "Domain Name",
    "Response Content": "Internet Scan",
    "Response Metadata": "Internet Scan",
    "Social Media": "Persona",
}


def data_component_domain(component: KnowledgeObject) -> str:
    """Return a stable telemetry domain for a data component."""

    title = component.title.strip()
    for prefix, domain in DATA_COMPONENT_DOMAIN_ALIASES.items():
        if title == prefix or title.startswith(f"{prefix} "):
            return domain
    for domain in DATA_COMPONENT_DOMAINS:
        if title == domain or title.startswith(f"{domain} "):
            return domain
    return title.split(" ", 1)[0] if title else "Other"


def tool_index_body(
    title: str,
    tools: list[KnowledgeObject],
    all_objects: list[KnowledgeObject],
) -> str:
    """Render tools grouped by tactic and technique."""

    lines = [f"## {title}", "", INDEX_DESCRIPTIONS["tools"], ""]
    if not tools:
        lines.append("No pages generated.")
        return "\n".join(lines)

    tool_ids = {tool.canonical_id for tool in tools}
    tactics = [obj for obj in all_objects if obj.object_type == "tactic"]
    techniques = [
        obj
        for obj in all_objects
        if obj.object_type in {"technique", "subtechnique"}
        and any(
            related_id in tool_ids
            for related_id in obj.metadata.get("mitre_related_object_ids", [])
        )
    ]
    rendered_tools: set[str] = set()
    for tactic in sorted(tactics, key=mitre_sort_key):
        tactic_id = str(tactic.metadata.get("mitre_id", ""))
        tactic_techniques = [
            technique
            for technique in techniques
            if tactic_id in technique.metadata.get("mitre_tactic_ids", [])
        ]
        if not tactic_techniques:
            continue
        lines.append(index_entry(tactic))
        for technique in sorted(tactic_techniques, key=mitre_sort_key):
            lines.append(f"  {index_entry(technique)}")
            for tool in tools_for_technique(technique, tools):
                lines.append(f"    {index_entry(tool)}")
                rendered_tools.add(tool.canonical_id)

    ungrouped = [tool for tool in tools if tool.canonical_id not in rendered_tools]
    if ungrouped:
        lines.extend(["", "## Tools Without Technique Grouping", ""])
        for tool in sorted(ungrouped, key=mitre_sort_key):
            lines.append(index_entry(tool))
    return "\n".join(lines)


def tools_for_technique(
    technique: KnowledgeObject,
    tools: list[KnowledgeObject],
) -> list[KnowledgeObject]:
    """Return tools related to a technique."""

    related_ids = set(technique.metadata.get("mitre_related_object_ids", []))
    return sorted(
        [tool for tool in tools if tool.canonical_id in related_ids],
        key=mitre_sort_key,
    )


def mitigation_index_body(
    title: str,
    mitigations: list[KnowledgeObject],
    all_objects: list[KnowledgeObject],
) -> str:
    """Render mitigations grouped by tactic and technique."""

    lines = [f"## {title}", "", INDEX_DESCRIPTIONS["mitigations"], ""]
    if not mitigations:
        lines.append("No pages generated.")
        return "\n".join(lines)

    mitigation_ids = {mitigation.canonical_id for mitigation in mitigations}
    tactics = [obj for obj in all_objects if obj.object_type == "tactic"]
    techniques = [
        obj
        for obj in all_objects
        if obj.object_type in {"technique", "subtechnique"}
        and any(
            related_id in mitigation_ids
            for related_id in obj.metadata.get("mitre_related_object_ids", [])
        )
    ]
    rendered_techniques: set[str] = set()
    for tactic in sorted(tactics, key=mitre_sort_key):
        tactic_id = str(tactic.metadata.get("mitre_id", ""))
        tactic_techniques = [
            technique
            for technique in techniques
            if tactic_id in technique.metadata.get("mitre_tactic_ids", [])
        ]
        if not tactic_techniques:
            continue
        lines.append(index_entry(tactic))
        for technique in sorted(tactic_techniques, key=mitre_sort_key):
            rendered_techniques.add(technique.canonical_id)
            lines.append(f"  {index_entry(technique)}")
            for mitigation in mitigations_for_technique(technique, mitigations):
                lines.append(f"    {index_entry(mitigation)}")

    ungrouped = [
        technique
        for technique in techniques
        if technique.canonical_id not in rendered_techniques
    ]
    if ungrouped:
        lines.extend(["", "## Techniques Without Tactic Grouping", ""])
        for technique in sorted(ungrouped, key=mitre_sort_key):
            lines.append(index_entry(technique))
            for mitigation in mitigations_for_technique(technique, mitigations):
                lines.append(f"  {index_entry(mitigation)}")
    return "\n".join(lines)


def mitigations_for_technique(
    technique: KnowledgeObject,
    mitigations: list[KnowledgeObject],
) -> list[KnowledgeObject]:
    """Return mitigations related to a technique."""

    related_ids = set(technique.metadata.get("mitre_related_object_ids", []))
    return sorted(
        [mitigation for mitigation in mitigations if mitigation.canonical_id in related_ids],
        key=mitre_sort_key,
    )


def subtechniques_by_parent_id(
    objects: list[KnowledgeObject],
) -> dict[str, list[KnowledgeObject]]:
    """Return generated subtechniques keyed by parent technique ID."""

    grouped: dict[str, list[KnowledgeObject]] = {}
    for obj in objects:
        if obj.object_type != "subtechnique":
            continue
        parent_id = parent_technique_id(str(obj.metadata.get("mitre_id", "")))
        grouped.setdefault(parent_id, []).append(obj)
    return grouped


def detection_strategy_description(
    strategy: KnowledgeObject,
    all_objects: list[KnowledgeObject],
) -> str:
    """Derive a useful strategy description when ATT&CK leaves it blank."""

    related_ids = set(strategy.metadata.get("mitre_related_object_ids", []))
    analytics = [
        item
        for item in all_objects
        if item.object_type == "analytic" and item.canonical_id in related_ids
    ]
    if not analytics:
        return "No description is available."
    summary = "; ".join(
        f"{item.metadata.get('mitre_id', item.title)}: {item.description}"
        for item in sorted(analytics, key=mitre_sort_key)
        if item.description
    )
    if not summary:
        return "No description is available."
    return f"Detection strategy based on these analytics: {summary}"


def tactic_technique_section(
    tactic: KnowledgeObject,
    all_objects: list[KnowledgeObject],
) -> str:
    """Render techniques and subtechniques for a tactic page."""

    tactic_id = str(tactic.metadata.get("mitre_id", ""))
    if not tactic_id:
        return ""
    matching = [
        obj
        for obj in all_objects
        if obj.object_type == "technique"
        and tactic_id in list(obj.metadata.get("mitre_tactic_ids", []))
    ]
    matching_technique_ids = {str(obj.metadata.get("mitre_id", "")) for obj in matching}
    matching.extend(
        obj
        for obj in all_objects
        if obj.object_type == "subtechnique"
        and (
            tactic_id in list(obj.metadata.get("mitre_tactic_ids", []))
            or parent_technique_id(str(obj.metadata.get("mitre_id", ""))) in matching_technique_ids
        )
    )
    if not matching:
        return ""
    lines = technique_page_lines("MITRE ATT&CK Techniques", matching)
    return callout_block("example", "techniques", lines, folded=True)


def subtechniques_section(
    technique: KnowledgeObject,
    all_objects: list[KnowledgeObject],
) -> str:
    """Render subtechniques for a parent technique page."""

    technique_id = str(technique.metadata.get("mitre_id", ""))
    if not technique_id:
        return ""
    subtechniques = [
        obj
        for obj in all_objects
        if obj.object_type == "subtechnique"
        and parent_technique_id(str(obj.metadata.get("mitre_id", ""))) == technique_id
    ]
    if not subtechniques:
        return ""
    lines = ["- MITRE ATT&CK Subtechniques"]
    for subtechnique in sorted(subtechniques, key=mitre_sort_key):
        lines.append(f"  - {wikilink(subtechnique.kb_path.as_posix(), subtechnique.title)}")
    return callout_block("example", "sub-techniques", lines, folded=True)


def parent_technique_id(mitre_id: str) -> str:
    """Return the parent technique ID for a subtechnique ID."""

    return mitre_id.split(".", 1)[0]


def mitre_sort_key(obj: KnowledgeObject) -> tuple[str, int, int, str]:
    """Sort MITRE objects by ID prefix and numeric value before title."""

    mitre_id = str(obj.metadata.get("mitre_id", ""))
    prefix, primary, secondary = parse_mitre_sort_id(mitre_id)
    return (prefix, primary, secondary, obj.title.casefold())


def parse_mitre_sort_id(mitre_id: str) -> tuple[str, int, int]:
    """Parse MITRE IDs such as TA0002, T1059.001, M1047, and S0002."""

    prefix = "".join(character for character in mitre_id if character.isalpha())
    remainder = mitre_id[len(prefix):]
    primary_text, _, secondary_text = remainder.partition(".")
    primary = int(primary_text) if primary_text.isdigit() else 999999
    secondary = int(secondary_text) if secondary_text.isdigit() else -1
    return prefix, primary, secondary


def revoked_deprecated_report(objects: list[KnowledgeObject]) -> str:
    """Render a Markdown report for revoked and deprecated MITRE objects."""

    flagged = [
        obj
        for obj in objects
        if obj.metadata.get("mitre_revoked") or obj.metadata.get("mitre_deprecated")
    ]
    lines = ["# Revoked And Deprecated MITRE Objects", ""]
    if not flagged:
        lines.append("No revoked or deprecated MITRE objects were parsed.")
        return "\n".join(lines) + "\n"
    for obj in flagged:
        status = "revoked" if obj.metadata.get("mitre_revoked") else "deprecated"
        lines.append(f"- {wikilink(obj.kb_path.as_posix(), obj.title)} - {status}")
    return "\n".join(lines) + "\n"


def short_description(description: str, max_length: int = 180) -> str:
    """Return a compact plain-text description for indexes and summaries."""

    text = " ".join(description.split())
    if not text:
        return "No description is available."
    if len(text) <= max_length:
        return text
    return text[: max_length - 3].rstrip() + "..."


def related_mitre_links(parsed: MitreParsedObject, all_objects: list[KnowledgeObject]) -> str:
    """Render simple related MITRE metadata links."""

    lines: list[str] = []
    by_mitre_id = {str(obj.metadata.get("mitre_id", "")): obj for obj in all_objects}
    for tactic, tactic_id in zip(parsed.tactics, parsed.tactic_ids, strict=False):
        obj = by_mitre_id.get(tactic_id)
        if obj:
            lines.append(f"- {wikilink(obj.kb_path.as_posix(), tactic)}")
    return "\n".join(lines)


def mitre_source_style_filename(parsed: MitreParsedObject) -> str:
    """Return filenames matching the source vault's MITRE naming style."""

    if parsed.object_type == "tool":
        return f"{slugify(parsed.title).replace('-', '_')}_{parsed.mitre_id.lower()}.md"
    return f"{parsed.mitre_id}-{slugify(parsed.title)}.md"


def description_info_block(description: str) -> str:
    """Render a top-of-page Obsidian description callout."""

    text = description.strip() or "No description is available."
    lines = ["> [!info]+ Description"]
    for line in text.splitlines():
        if line:
            lines.append(f"> {line}")
        else:
            lines.append(">")
    return "\n".join(lines)


def callout_block(kind: str, title: str, lines: list[str], *, folded: bool = True) -> str:
    """Render an Obsidian callout block."""

    if not lines:
        return ""
    marker = "-" if folded else "+"
    rendered = [f"> [!{kind}]{marker} {title}"]
    for line in lines:
        if not line:
            rendered.append(">")
            continue
        for part in line.splitlines():
            rendered.append(f"> {part}")
    return "\n".join(rendered)


def render_mitre_rich_text(
    description: str,
    objects: list[KnowledgeObject],
    parsed: MitreParsedObject,
) -> str:
    """Convert MITRE Markdown links and citations to local vault links where possible."""

    if not description:
        return ""
    text = description.replace("<code>", "`").replace("</code>", "`")
    by_url = mitre_objects_by_source_url(objects)

    def replace_link(match: re.Match[str]) -> str:
        label = match.group("label")
        url = match.group("url")
        obj = by_url.get(normalize_mitre_url(url))
        if not obj:
            return match.group(0)
        return wikilink(obj.kb_path.as_posix(), label)

    text = re.sub(
        r"\[(?P<label>[^\]]+)\]\((?P<url>https://attack\.mitre\.org/[^)]+)\)",
        replace_link,
        text,
    )
    reference_urls = {
        reference.get("source_name", ""): reference.get("url", "")
        for reference in parsed.external_references
        if reference.get("source_name") != "mitre-attack" and reference.get("url")
    }

    def replace_citation(match: re.Match[str]) -> str:
        label = match.group("label")
        url = reference_urls.get(label)
        if not url:
            return match.group(0)
        return f"([{label}]({url}))"

    return re.sub(r"\(Citation: (?P<label>[^)]+)\)", replace_citation, text)


def mitre_objects_by_source_url(objects: list[KnowledgeObject]) -> dict[str, KnowledgeObject]:
    """Return normalized MITRE source URLs keyed to objects."""

    by_url: dict[str, KnowledgeObject] = {}
    for obj in objects:
        if obj.source_url:
            by_url[normalize_mitre_url(obj.source_url)] = obj
    return by_url


def normalize_mitre_url(url: str) -> str:
    """Normalize ATT&CK URLs for local link resolution."""

    return url.rstrip("/")


def technique_context_lines(obj: KnowledgeObject, objects: list[KnowledgeObject]) -> str:
    """Render compact source-vault-style object context links."""

    lines: list[str] = []
    tactic_ids = [str(value) for value in obj.metadata.get("mitre_tactic_ids", [])]
    if tactic_ids:
        tactic_links = []
        by_mitre_id = {str(item.metadata.get("mitre_id", "")): item for item in objects}
        for tactic_id in tactic_ids:
            tactic = by_mitre_id.get(tactic_id)
            if tactic:
                tactic_links.append(wikilink(tactic.kb_path.as_posix(), tactic.title))
        if tactic_links:
            lines.append(f"**Tactics:** {', '.join(tactic_links)}  ")
    if obj.object_type in {"technique", "subtechnique"}:
        technique_link = wikilink(obj.kb_path.as_posix(), obj.title)
        lines.append(f"**Technique:** {technique_link}")
    return "\n".join(lines)


def relationship_sections_for_object(
    obj: KnowledgeObject,
    objects: list[KnowledgeObject],
) -> str:
    """Render layoutidea-style relationship callouts from parsed STIX relationships."""

    related_ids = set(obj.metadata.get("mitre_related_object_ids", []))
    related = [item for item in objects if item.canonical_id in related_ids]
    sections: list[str] = []
    tools = [item for item in related if item.object_type == "tool"]
    if tools:
        lines = nested_source_group("MITRE ATT&CK Tools", relationship_lines(tools))
        sections.append(callout_block("danger", "attack", lines))

    mitigations = [item for item in related if item.object_type == "mitigation"]
    if mitigations:
        lines = nested_source_group("MITRE ATT&CK Mitigations", relationship_lines(mitigations))
        sections.append(callout_block("info", "defend", lines))
    techniques = [
        item for item in related if item.object_type in {"technique", "subtechnique"}
    ]
    if techniques and obj.object_type == "tool":
        lines = nested_source_group("MITRE ATT&CK Techniques", relationship_lines(techniques))
        sections.append(callout_block("danger", "techniques", lines))
    detection_strategies = [
        item for item in related if item.object_type == "detection_strategy"
    ]
    if detection_strategies:
        lines = detection_strategy_lines(detection_strategies, objects)
        sections.append(callout_block("example", "detect", lines))
    analytics = [item for item in related if item.object_type == "analytic"]
    if analytics:
        lines = ["- MITRE ATT&CK Analytics"]
        lines.extend(f"  {line}" for line in analytic_summary_lines(analytics, objects))
        sections.append(callout_block("example", "analytics", lines))
    data_components = [item for item in related if item.object_type == "data_component"]
    if data_components:
        lines = nested_source_group(
            "MITRE ATT&CK Data Components",
            relationship_lines(data_components),
        )
        sections.append(callout_block("info", "data components", lines))
    if not sections:
        return ""
    return "\n\n".join(sections)


def nested_source_group(title: str, items: list[str]) -> list[str]:
    """Render a nested list using an official source name as the top level."""

    if not items:
        return []
    lines = [f"- {title}"]
    for item in items:
        if item.startswith("- "):
            lines.append(f"  {item}")
        else:
            lines.append(f"  - {item}")
    return lines


def relationship_lines(objects: list[KnowledgeObject]) -> list[str]:
    """Render relationship object wikilinks."""

    lines: list[str] = []
    for entry in sorted(objects, key=mitre_sort_key):
        lines.append(f"- {wikilink(entry.kb_path.as_posix(), entry.title)}")
    return lines


def detection_strategy_lines(
    strategies: list[KnowledgeObject],
    related_objects: list[KnowledgeObject],
) -> list[str]:
    """Render detection strategies with their analytics details inline."""

    analytics = [item for item in related_objects if item.object_type == "analytic"]
    analytics_by_id = {item.canonical_id: item for item in analytics}
    lines = ["- MITRE ATT&CK Detection Strategies"]
    for strategy in sorted(strategies, key=mitre_sort_key):
        lines.append(f"  - {wikilink(strategy.kb_path.as_posix(), strategy.title)}")
        strategy_related = strategy.metadata.get("mitre_related_object_ids", [])
        strategy_analytics = [
            analytics_by_id[related_id]
            for related_id in strategy_related
            if related_id in analytics_by_id
        ]
        for analytic in sorted(strategy_analytics, key=mitre_sort_key):
            for line in analytic_detail_lines(analytic, related_objects):
                lines.append(f"    {line}")
    return lines


def analytic_summary_lines(
    analytics: list[KnowledgeObject],
    related_objects: list[KnowledgeObject],
) -> list[str]:
    """Render analytics with useful labels instead of generic names alone."""

    lines: list[str] = []
    for analytic in sorted(analytics, key=mitre_sort_key):
        lines.extend(analytic_detail_lines(analytic, related_objects))
    return lines


def analytic_detail_lines(
    analytic: KnowledgeObject,
    related_objects: list[KnowledgeObject],
) -> list[str]:
    """Render one analytic with description, log sources, fields, and data components."""

    mitre_id = str(analytic.metadata.get("mitre_id", ""))
    label = f"{mitre_id} - {analytic.description}".strip(" -")
    lines = [f"- {wikilink(analytic.kb_path.as_posix(), label)}"]
    log_sources = log_source_lines_from_metadata(analytic.metadata)
    if log_sources:
        lines.append("  - Log Sources")
        lines.extend(f"    - {line[2:] if line.startswith('- ') else line}" for line in log_sources)
    mutable = mutable_element_lines_from_metadata(analytic.metadata)
    if mutable:
        lines.append("  - Mutable Elements")
        lines.extend(f"    - {line[2:] if line.startswith('- ') else line}" for line in mutable)
    component_lines = data_component_links_from_metadata(analytic.metadata, related_objects)
    if component_lines:
        lines.append("  - Data Components")
        lines.extend(f"    - {line}" for line in component_lines)
    return lines


def metadata_callout(
    obj: KnowledgeObject,
    parsed: MitreParsedObject,
    all_objects: list[KnowledgeObject],
) -> str:
    """Render source, object links, related pages, and references as metadata."""

    lines = [f"**Source:** {MITRE_SOURCE_NAME}"]
    if obj.object_type in {"technique", "subtechnique"}:
        lines.append(f"**Technique:** {wikilink(obj.kb_path.as_posix(), obj.title)}")
    related = related_mitre_links(parsed, all_objects)
    if related:
        lines.append("**Tactics:**")
        lines.extend(related.splitlines())
        lines.append("")
    log_sources = log_source_lines(parsed)
    if log_sources:
        lines.append("**Log Sources:**")
        lines.extend(log_sources)
        lines.append("")
    mutable = mutable_element_lines(parsed)
    if mutable:
        lines.append("**Mutable Elements:**")
        lines.extend(mutable)
        lines.append("")
    references = references_section(parsed)
    if references and references != "-":
        lines.append("**References:**")
        lines.extend(references.splitlines())
        lines.append("")
    while lines and lines[-1] == "":
        lines.pop()
    return callout_block("cite", "metadata", lines)


def log_source_lines(parsed: MitreParsedObject) -> list[str]:
    """Render analytic and data component log source metadata."""

    lines: list[str] = []
    for source in parsed.log_sources:
        rendered = render_log_source(source.get("name", ""), source.get("channel", ""))
        if rendered:
            lines.append(f"- {rendered}")
    for reference in parsed.log_source_references:
        rendered = render_log_source(reference.get("name", ""), reference.get("channel", ""))
        if rendered:
            lines.append(f"- {rendered}")
    return lines


def log_source_lines_from_metadata(metadata: dict[str, Any]) -> list[str]:
    """Render log source metadata stored on a knowledge object."""

    lines: list[str] = []
    for source in metadata.get("mitre_log_sources", []):
        rendered = render_log_source(str(source.get("name", "")), str(source.get("channel", "")))
        if rendered:
            lines.append(f"- {rendered}")
    for reference in metadata.get("mitre_log_source_references", []):
        rendered = render_log_source(
            str(reference.get("name", "")),
            str(reference.get("channel", "")),
        )
        if rendered:
            lines.append(f"- {rendered}")
    return lines


def render_log_source(name: str, channel: str) -> str:
    """Render one compact log source line."""

    if name and channel:
        return f"{name} - {channel}"
    return name or channel


def mutable_element_lines(parsed: MitreParsedObject) -> list[str]:
    """Render analytic mutable element metadata."""

    lines: list[str] = []
    for element in parsed.mutable_elements:
        field = element.get("field", "")
        description = element.get("description", "")
        if field and description:
            lines.append(f"- {field} - {description}")
        elif field or description:
            lines.append(f"- {field or description}")
    return lines


def mutable_element_lines_from_metadata(metadata: dict[str, Any]) -> list[str]:
    """Render mutable element metadata stored on a knowledge object."""

    lines: list[str] = []
    for element in metadata.get("mitre_mutable_elements", []):
        field = str(element.get("field", ""))
        description = str(element.get("description", ""))
        if field and description:
            lines.append(f"- {field} - {description}")
        elif field or description:
            lines.append(f"- {field or description}")
    return lines


def data_component_links_from_metadata(
    metadata: dict[str, Any],
    related_objects: list[KnowledgeObject],
) -> list[str]:
    """Render data component links related to an analytic."""

    related_ids = set(metadata.get("mitre_related_object_ids", []))
    components = [
        item
        for item in related_objects
        if item.object_type == "data_component" and item.canonical_id in related_ids
    ]
    return [
        wikilink(item.kb_path.as_posix(), item.title)
        for item in sorted(components, key=mitre_sort_key)
    ]


def tactic_index_body(
    title: str,
    objects: list[KnowledgeObject],
    descriptions_by_canonical_id: dict[str, str],
) -> str:
    """Render the tactic index with unlinked first-sentence summaries."""

    lines = [f"## {title}", "", INDEX_DESCRIPTIONS["tactics"], ""]
    for obj in sorted(objects, key=mitre_sort_key):
        if obj.object_type != "tactic":
            continue
        sentence = first_sentence(descriptions_by_canonical_id.get(obj.canonical_id, ""))
        if sentence:
            lines.append(f"{index_entry(obj)} - {sentence}")
        else:
            lines.append(index_entry(obj))
    return "\n".join(lines)


def references_section(parsed: MitreParsedObject) -> str:
    """Render source-vault-style external references."""

    lines: list[str] = []
    for reference in parsed.external_references:
        if reference.get("source_name") == "mitre-attack":
            continue
        name = reference.get("source_name", "")
        url = reference.get("url", "")
        if name and url:
            lines.append(f"- [{name}]({url})")
        elif url:
            lines.append(f"- {url}")
    if lines:
        return "\n".join(lines)
    return f"- {parsed.source_url}" if parsed.source_url else "-"


def remove_markdown_sections(body: str, headings: list[str]) -> str:
    """Remove generated sections that are appended in a controlled order."""

    lines = body.splitlines()
    heading_set = {f"## {heading}" for heading in headings}
    kept: list[str] = []
    skip = False
    for line in lines:
        if line in heading_set:
            skip = True
            continue
        if skip and line.startswith("## "):
            skip = False
        if not skip:
            kept.append(line)
    return "\n".join(kept).strip()


def first_sentence(text: str) -> str:
    """Return the first sentence without altering case."""

    cleaned = " ".join(text.split()).strip()
    if not cleaned:
        return ""
    match = re.match(r"^(.+?[.!?])(?:\s|$)", cleaned)
    if match:
        return match.group(1)
    return cleaned


def technique_page_lines(title: str, objects: list[KnowledgeObject]) -> list[str]:
    """Render a nested list for technique or tactic callouts."""

    techniques = [obj for obj in objects if obj.object_type == "technique"]
    subtechniques = [obj for obj in objects if obj.object_type == "subtechnique"]
    subtechniques_by_parent: dict[str, list[KnowledgeObject]] = {}
    for obj in subtechniques:
        parent_id = parent_technique_id(str(obj.metadata.get("mitre_id", "")))
        subtechniques_by_parent.setdefault(parent_id, []).append(obj)

    lines = [f"- {title}"]
    for technique in sorted(techniques, key=mitre_sort_key):
        lines.append(f"  - {wikilink(technique.kb_path.as_posix(), technique.title)}")
        technique_id = str(technique.metadata.get("mitre_id", ""))
        grouped_subtechniques = subtechniques_by_parent.get(technique_id, [])
        for subtechnique in sorted(grouped_subtechniques, key=mitre_sort_key):
            lines.append(f"    - {wikilink(subtechnique.kb_path.as_posix(), subtechnique.title)}")
    return lines
