"""MITRE core module adapter."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from attackstack.indexes import ObjectIndex
from attackstack.models import SourceRecord
from attackstack.modules.base import ModuleBuildContext, ModuleBuildResult
from attackstack.modules.mitre.manifest import MODULE_MANIFEST
from attackstack.modules.mitre.module import load_mitre_source, parse_mitre_source
from attackstack.modules.mitre.writer import MitreWriter
from attackstack.workspace import default_workspace_dirs


@dataclass(frozen=True)
class MitreCoreModule:
    """Build adapter for the MITRE ATT&CK core module."""

    name: str = "mitre"
    manifest: dict[str, Any] = field(default_factory=lambda: MODULE_MANIFEST)

    def workspace_dirs(self) -> list[str]:
        """Return MITRE workspace directories."""

        return default_workspace_dirs(self.name)

    def build(self, context: ModuleBuildContext, core_index: ObjectIndex) -> ModuleBuildResult:
        """Build MITRE as the immutable core knowledge layer."""

        mitre_source = load_mitre_source(
            context.config,
            context.paths.cache,
            no_download=context.no_download,
            force_download=context.force_download,
        )
        parsed_mitre = parse_mitre_source(mitre_source.path)
        mitre_writer = MitreWriter(
            vault_root=context.paths.vault,
            kb_root=context.paths.kb,
            ws_root=context.paths.ws,
            template_root=context.paths.templates,
            generator_version=context.generator_version,
            source_version=mitre_source.source_version,
            source_retrieved_at=mitre_source.retrieved_at,
            source_sha256=mitre_source.source_sha256,
        )
        mitre_result = mitre_writer.write(parsed_mitre)
        return ModuleBuildResult(
            knowledge_objects=mitre_result.knowledge_objects,
            generated_files=mitre_result.generated_files,
            generated_dirs=mitre_result.generated_dirs,
            source_record=SourceRecord(
                name="MITRE ATT&CK Enterprise",
                url=mitre_source.source_url,
                local_path=mitre_source.path,
                version=mitre_source.source_version,
                retrieved_at=mitre_source.retrieved_at,
                sha256=mitre_source.source_sha256,
            ),
            unsafe_html_notes=mitre_result.unsafe_html_notes,
        )
