"""Shared data models for generated knowledge objects."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Relationship:
    """A typed relationship between two generated objects."""

    source_id: str
    source_label: str
    relationship_type: str
    target_id: str
    target_label: str
    description: str = ""


@dataclass(frozen=True)
class KnowledgeObject:
    """Normalised object used by module writers."""

    title: str
    canonical_id: str
    object_type: str
    module: str
    description: str
    kb_path: Path
    ws_path: Path
    source_name: str
    source_url: str
    source_version: str
    source_sha256: str
    aliases: list[str] = field(default_factory=list)
    tags: list[str] = field(default_factory=list)
    related_mitre_ids: list[str] = field(default_factory=list)
    related_canonical_ids: list[str] = field(default_factory=list)
    related_pages: list[str] = field(default_factory=list)
    relationships: list[Relationship] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
    body: dict[str, Any] = field(default_factory=dict)
    contains_code: bool = False
    contains_offensive_content: bool = False


@dataclass(frozen=True)
class SourceRecord:
    """Cached source provenance details."""

    name: str
    url: str
    local_path: Path
    version: str
    retrieved_at: str
    sha256: str
