"""Object and link indexes for generated knowledge objects."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from attackstack.cache import write_json
from attackstack.models import KnowledgeObject
from attackstack.paths import safe_join


@dataclass(frozen=True)
class ObjectIndexEntry:
    """Indexable details for a generated knowledge object."""

    canonical_id: str
    title: str
    object_type: str
    module: str
    kb_path: str
    ws_path: str
    source_url: str
    aliases: list[str]
    mitre_id: str = ""
    mitre_stix_id: str = ""


class ObjectIndex:
    """Lookup table for generated objects."""

    def __init__(self) -> None:
        self.entries: dict[str, ObjectIndexEntry] = {}
        self.by_mitre_id: dict[str, str] = {}
        self.by_stix_id: dict[str, str] = {}
        self.by_source_url: dict[str, str] = {}
        self.by_kb_path: dict[str, str] = {}
        self.by_alias: dict[str, str] = {}
        self.ambiguous_mitre_ids: set[str] = set()
        self.ambiguous_aliases: set[str] = set()

    def add(self, obj: KnowledgeObject) -> ObjectIndexEntry:
        """Add a knowledge object to the index."""

        if obj.canonical_id in self.entries:
            raise ValueError(f"Duplicate canonical ID: {obj.canonical_id}")
        metadata = obj.metadata
        entry = ObjectIndexEntry(
            canonical_id=obj.canonical_id,
            title=obj.title,
            object_type=obj.object_type,
            module=obj.module,
            kb_path=obj.kb_path.as_posix(),
            ws_path=obj.ws_path.as_posix(),
            source_url=obj.source_url,
            aliases=list(obj.aliases),
            mitre_id=str(metadata.get("mitre_id", "")),
            mitre_stix_id=str(metadata.get("mitre_stix_id", "")),
        )
        self.entries[obj.canonical_id] = entry
        self._add_unique(self.by_source_url, obj.source_url, obj.canonical_id)
        self._add_unique(self.by_kb_path, entry.kb_path, obj.canonical_id)
        if entry.mitre_id:
            self._add_mitre_id(entry)
        if entry.mitre_stix_id:
            self._add_unique(self.by_stix_id, entry.mitre_stix_id, obj.canonical_id)
        for alias in [obj.title, *obj.aliases]:
            self._add_alias(alias, obj.canonical_id)
        return entry

    def get(self, canonical_id: str) -> ObjectIndexEntry | None:
        """Return an entry by canonical ID."""

        return self.entries.get(canonical_id)

    def resolve_mitre_id(self, mitre_id: str) -> ObjectIndexEntry | None:
        """Resolve a MITRE external ID."""

        canonical_id = self.by_mitre_id.get(mitre_id)
        if mitre_id in self.ambiguous_mitre_ids:
            return None
        return self.get(canonical_id) if canonical_id else None

    def resolve_stix_id(self, stix_id: str) -> ObjectIndexEntry | None:
        """Resolve a STIX ID."""

        canonical_id = self.by_stix_id.get(stix_id)
        return self.get(canonical_id) if canonical_id else None

    def resolve_source_url(self, source_url: str) -> ObjectIndexEntry | None:
        """Resolve a source URL."""

        canonical_id = self.by_source_url.get(source_url)
        return self.get(canonical_id) if canonical_id else None

    def resolve_alias(self, alias: str) -> ObjectIndexEntry | None:
        """Resolve a deterministic title or alias."""

        key = normalize_lookup_key(alias)
        if key in self.ambiguous_aliases:
            return None
        canonical_id = self.by_alias.get(key)
        return self.get(canonical_id) if canonical_id else None

    def to_json(self) -> dict[str, Any]:
        """Return JSON-safe object and link index data."""

        return {
            "objects": {key: asdict(value) for key, value in sorted(self.entries.items())},
            "links": {
                "mitre_id": dict(sorted(self.by_mitre_id.items())),
                "ambiguous_mitre_ids": sorted(self.ambiguous_mitre_ids),
                "stix_id": dict(sorted(self.by_stix_id.items())),
                "source_url": dict(sorted(self.by_source_url.items())),
                "kb_path": dict(sorted(self.by_kb_path.items())),
                "alias": dict(sorted(self.by_alias.items())),
                "ambiguous_aliases": sorted(self.ambiguous_aliases),
            },
        }

    def write(self, indexes_dir: Path) -> None:
        """Write object and link indexes under a cache indexes directory."""

        indexes_dir.mkdir(parents=True, exist_ok=True)
        payload = self.to_json()
        write_json(safe_join(indexes_dir, "object_index.json"), payload["objects"])
        write_json(safe_join(indexes_dir, "link_index.json"), payload["links"])

    @classmethod
    def read(cls, indexes_dir: Path) -> ObjectIndex:
        """Read object and link indexes from disk."""

        index = cls()
        objects_path = safe_join(indexes_dir, "object_index.json")
        links_path = safe_join(indexes_dir, "link_index.json")
        objects = json.loads(objects_path.read_text(encoding="utf-8"))
        links = json.loads(links_path.read_text(encoding="utf-8"))
        index.entries = {
            canonical_id: ObjectIndexEntry(**entry)
            for canonical_id, entry in objects.items()
        }
        index.by_mitre_id = dict(links.get("mitre_id", {}))
        index.ambiguous_mitre_ids = set(links.get("ambiguous_mitre_ids", []))
        index.by_stix_id = dict(links.get("stix_id", {}))
        index.by_source_url = dict(links.get("source_url", {}))
        index.by_kb_path = dict(links.get("kb_path", {}))
        index.by_alias = dict(links.get("alias", {}))
        index.ambiguous_aliases = set(links.get("ambiguous_aliases", []))
        return index

    def _add_unique(self, lookup: dict[str, str], key: str, canonical_id: str) -> None:
        if not key:
            return
        existing = lookup.get(key)
        if existing and existing != canonical_id:
            raise ValueError(f"Duplicate index key {key!r}: {existing} and {canonical_id}")
        lookup[key] = canonical_id

    def _add_alias(self, alias: str, canonical_id: str) -> None:
        key = normalize_lookup_key(alias)
        if not key:
            return
        existing = self.by_alias.get(key)
        if existing and existing != canonical_id:
            self.ambiguous_aliases.add(key)
            self.by_alias.pop(key, None)
            return
        if key not in self.ambiguous_aliases:
            self.by_alias[key] = canonical_id

    def _add_ambiguous_allowed(
        self,
        lookup: dict[str, str],
        ambiguous: set[str],
        key: str,
        canonical_id: str,
    ) -> None:
        """Add a lookup key, marking it ambiguous when more than one object uses it."""

        if not key:
            return
        existing = lookup.get(key)
        if existing and existing != canonical_id:
            ambiguous.add(key)
            lookup.pop(key, None)
            return
        if key not in ambiguous:
            lookup[key] = canonical_id

    def _add_mitre_id(self, entry: ObjectIndexEntry) -> None:
        """Add a MITRE ID, preferring the object type implied by its prefix."""

        key = entry.mitre_id
        existing_id = self.by_mitre_id.get(key)
        if not existing_id:
            if key not in self.ambiguous_mitre_ids:
                self.by_mitre_id[key] = entry.canonical_id
            return
        if existing_id == entry.canonical_id:
            return

        existing = self.entries[existing_id]
        existing_rank = mitre_id_type_rank(key, existing.object_type)
        new_rank = mitre_id_type_rank(key, entry.object_type)
        if new_rank < existing_rank:
            self.by_mitre_id[key] = entry.canonical_id
            self.ambiguous_mitre_ids.discard(key)
            return
        if existing_rank < new_rank:
            return
        self.ambiguous_mitre_ids.add(key)
        self.by_mitre_id.pop(key, None)


def normalize_lookup_key(value: str) -> str:
    """Normalize a deterministic title or alias lookup key."""

    return " ".join(value.casefold().split())


def mitre_id_type_rank(mitre_id: str, object_type: str) -> int:
    """Rank object types for a MITRE ID prefix. Lower is better."""

    if mitre_id.startswith("TA"):
        return 0 if object_type == "tactic" else 10
    if mitre_id.startswith("T"):
        return 0 if object_type in {"technique", "subtechnique"} else 10
    if mitre_id.startswith("M"):
        return 0 if object_type == "mitigation" else 10
    if mitre_id.startswith("S"):
        return 0 if object_type == "tool" else 10
    return 5
