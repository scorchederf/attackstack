"""Deterministic link resolver."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from urllib.parse import urlparse

from attackstack.indexes import ObjectIndex, ObjectIndexEntry

MITRE_ID_RE = re.compile(r"^(T\d{4}(?:\.\d{3})?|TA\d{4}|M\d{4}|S\d{4})$")
STIX_ID_RE = re.compile(r"^[a-z-]+--[0-9a-fA-F-]{36}$")


@dataclass(frozen=True)
class LinkResolution:
    """Resolved link details."""

    query: str
    canonical_id: str
    title: str
    kb_path: str


@dataclass(frozen=True)
class UnresolvedLink:
    """Unresolved link details for reports and build failure decisions."""

    query: str
    source_id: str = ""
    reason: str = ""
    is_mitre: bool = False


class LinkResolver:
    """Resolve source references to local generated pages."""

    def __init__(self, object_index: ObjectIndex) -> None:
        self.object_index = object_index
        self.unresolved_links: list[UnresolvedLink] = []

    def resolve(self, query: str, source_id: str = "") -> LinkResolution | None:
        """Resolve a query or record it as unresolved."""

        entry = self._resolve_entry(query)
        if entry:
            return entry_to_resolution(query, entry)
        unresolved = UnresolvedLink(
            query=query,
            source_id=source_id,
            reason="No deterministic local target found.",
            is_mitre=is_mitre_reference(query),
        )
        self.unresolved_links.append(unresolved)
        return None

    def unresolved_mitre_links(self) -> list[UnresolvedLink]:
        """Return unresolved MITRE references."""

        return [link for link in self.unresolved_links if link.is_mitre]

    def assert_no_unresolved_mitre_links(self) -> None:
        """Fail when unresolved MITRE links were recorded."""

        unresolved = self.unresolved_mitre_links()
        if unresolved:
            queries = ", ".join(link.query for link in unresolved)
            raise ValueError(f"Unresolved MITRE links: {queries}")

    def unresolved_to_json(self) -> list[dict[str, object]]:
        """Return JSON-safe unresolved link data."""

        return [asdict(link) for link in self.unresolved_links]

    def _resolve_entry(self, query: str) -> ObjectIndexEntry | None:
        normalized_query = query.strip()
        if not normalized_query:
            return None

        mitre_url_id = mitre_id_from_url(normalized_query)
        if mitre_url_id:
            return self.object_index.resolve_mitre_id(mitre_url_id)

        if normalized_query in self.object_index.entries:
            return self.object_index.get(normalized_query)

        if MITRE_ID_RE.match(normalized_query):
            return self.object_index.resolve_mitre_id(normalized_query)

        if STIX_ID_RE.match(normalized_query):
            return self.object_index.resolve_stix_id(normalized_query)

        if normalized_query.startswith("http://") or normalized_query.startswith("https://"):
            return self.object_index.resolve_source_url(normalized_query)

        return self.object_index.resolve_alias(normalized_query)


def entry_to_resolution(query: str, entry: ObjectIndexEntry) -> LinkResolution:
    """Convert an object index entry to a link resolution."""

    return LinkResolution(
        query=query,
        canonical_id=entry.canonical_id,
        title=entry.title,
        kb_path=entry.kb_path,
    )


def is_mitre_reference(query: str) -> bool:
    """Return True when a query is a MITRE ID, STIX ID, or ATT&CK URL."""

    stripped = query.strip()
    return bool(
        MITRE_ID_RE.match(stripped)
        or STIX_ID_RE.match(stripped)
        or mitre_id_from_url(stripped)
    )


def mitre_id_from_url(url: str) -> str:
    """Extract a MITRE external ID from supported ATT&CK URL forms."""

    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        return ""
    if parsed.netloc != "attack.mitre.org":
        return ""
    parts = [part for part in parsed.path.split("/") if part]
    if len(parts) < 2:
        return ""
    category, first_id = parts[0], parts[1]
    if category == "techniques" and re.fullmatch(r"T\d{4}", first_id):
        if len(parts) >= 3 and re.fullmatch(r"\d{3}", parts[2]):
            return f"{first_id}.{parts[2]}"
        return first_id
    if category == "tactics" and re.fullmatch(r"TA\d{4}", first_id):
        return first_id
    if category == "mitigations" and re.fullmatch(r"M\d{4}", first_id):
        return first_id
    if category == "software" and re.fullmatch(r"S\d{4}", first_id):
        return first_id
    return ""
