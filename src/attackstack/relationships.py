"""Relationship index and controlled relationship vocabulary."""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from attackstack.cache import write_json
from attackstack.models import Relationship
from attackstack.paths import safe_join

CONTROLLED_RELATIONSHIP_TYPES = {
    "uses",
    "implements",
    "detects",
    "mitigates",
    "references",
    "related_to",
    "subtechnique_of",
    "parent_of",
    "maps_to",
    "derived_from",
    "observed_in",
}


class RelationshipIndex:
    """Store explicit relationships between generated objects."""

    def __init__(self) -> None:
        self.relationships: list[Relationship] = []

    def add(self, relationship: Relationship) -> None:
        """Add a relationship after validating its type."""

        if relationship.relationship_type not in CONTROLLED_RELATIONSHIP_TYPES:
            raise ValueError(f"Unknown relationship type: {relationship.relationship_type}")
        self.relationships.append(relationship)

    def for_source(self, canonical_id: str) -> list[Relationship]:
        """Return relationships with the given source ID."""

        return [
            relationship
            for relationship in self.relationships
            if relationship.source_id == canonical_id
        ]

    def for_target(self, canonical_id: str) -> list[Relationship]:
        """Return relationships with the given target ID."""

        return [
            relationship
            for relationship in self.relationships
            if relationship.target_id == canonical_id
        ]

    def to_json(self) -> list[dict[str, str]]:
        """Return JSON-safe relationship data."""

        return [asdict(relationship) for relationship in self.relationships]

    def write(self, indexes_dir: Path) -> None:
        """Write relationships under a cache indexes directory."""

        indexes_dir.mkdir(parents=True, exist_ok=True)
        write_json(safe_join(indexes_dir, "relationships.json"), self.to_json())

    @classmethod
    def read(cls, indexes_dir: Path) -> RelationshipIndex:
        """Read relationships from a cache indexes directory."""

        relationships_path = safe_join(indexes_dir, "relationships.json")
        payload = json.loads(relationships_path.read_text(encoding="utf-8"))
        index = cls()
        for item in payload:
            index.add(Relationship(**item))
        return index
