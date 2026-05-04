"""MITRE ATT&CK STIX parser."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

MITRE_SOURCE_NAME = "MITRE ATT&CK Enterprise"


@dataclass(frozen=True)
class MitreParsedObject:
    """Normalised MITRE object parsed from STIX."""

    title: str
    canonical_id: str
    object_type: str
    description: str
    mitre_id: str
    stix_id: str
    stix_type: str
    source_url: str
    created: str
    modified: str
    revoked: bool
    deprecated: bool
    platforms: list[str] = field(default_factory=list)
    tactics: list[str] = field(default_factory=list)
    tactic_ids: list[str] = field(default_factory=list)
    data_components: list[str] = field(default_factory=list)
    analytic_refs: list[str] = field(default_factory=list)
    log_source_references: list[dict[str, str]] = field(default_factory=list)
    log_sources: list[dict[str, str]] = field(default_factory=list)
    mutable_elements: list[dict[str, str]] = field(default_factory=list)
    contributors: list[str] = field(default_factory=list)
    external_references: list[dict[str, str]] = field(default_factory=list)
    related_object_ids: list[str] = field(default_factory=list)
    aliases: list[str] = field(default_factory=list)
    raw: dict[str, Any] = field(default_factory=dict)


def parse_mitre_stix(stix_data: dict[str, Any]) -> list[MitreParsedObject]:
    """Parse supported MITRE ATT&CK Enterprise STIX objects."""

    tactic_ids_by_shortname = build_tactic_lookup(stix_data)
    parsed: list[MitreParsedObject] = []
    for item in stix_data.get("objects", []):
        if not isinstance(item, dict):
            continue
        parsed_object = parse_stix_object(item, tactic_ids_by_shortname)
        if parsed_object:
            parsed.append(parsed_object)
    add_relationship_links(parsed, stix_data)
    add_analytic_reference_links(parsed)
    add_log_source_reference_links(parsed)
    return parsed


def revoked_mitre_ids(stix_data: dict[str, Any]) -> set[str]:
    """Return MITRE IDs for revoked STIX objects."""

    revoked: set[str] = set()
    for item in stix_data.get("objects", []):
        if not isinstance(item, dict) or not item.get("revoked"):
            continue
        mitre_id = external_id(item)
        if mitre_id:
            revoked.add(mitre_id)
    return revoked


def build_tactic_lookup(stix_data: dict[str, Any]) -> dict[str, str]:
    """Build a tactic shortname to ATT&CK ID lookup."""

    lookup: dict[str, str] = {}
    for item in stix_data.get("objects", []):
        if not isinstance(item, dict) or item.get("type") != "x-mitre-tactic":
            continue
        shortname = str(item.get("x_mitre_shortname", ""))
        mitre_id = external_id(item)
        if shortname and mitre_id:
            lookup[shortname] = mitre_id
    return lookup


def parse_stix_object(
    item: dict[str, Any],
    tactic_ids_by_shortname: dict[str, str],
) -> MitreParsedObject | None:
    """Parse one supported STIX object."""

    stix_type = str(item.get("type", ""))
    object_type = mitre_object_type(item)
    if not object_type:
        return None
    if item.get("revoked"):
        return None

    mitre_id = external_id(item)
    if not mitre_id:
        return None
    if item.get("x_mitre_deprecated"):
        return None

    tactics = kill_chain_tactics(item)
    tactic_ids = [
        tactic_ids_by_shortname[tactic]
        for tactic in tactics
        if tactic in tactic_ids_by_shortname
    ]
    title = str(item.get("name", mitre_id)).strip()
    aliases = sorted({mitre_id, title, *[str(alias) for alias in item.get("x_mitre_aliases", [])]})
    return MitreParsedObject(
        title=title,
        canonical_id=f"mitre:{object_type}:{mitre_id}",
        object_type=object_type,
        description=str(item.get("description", "")).strip(),
        mitre_id=mitre_id,
        stix_id=str(item.get("id", "")),
        stix_type=stix_type,
        source_url=external_url(item),
        created=str(item.get("created", "")),
        modified=str(item.get("modified", "")),
        revoked=bool(item.get("revoked", False)),
        deprecated=bool(item.get("x_mitre_deprecated", False)),
        platforms=[str(platform) for platform in item.get("x_mitre_platforms", [])],
        tactics=tactics,
        tactic_ids=tactic_ids,
        data_components=[str(value) for value in item.get("x_mitre_data_components", [])],
        analytic_refs=[str(value) for value in item.get("x_mitre_analytic_refs", [])],
        log_source_references=log_source_references(item),
        log_sources=log_sources(item),
        mutable_elements=mutable_elements(item),
        contributors=[str(value) for value in item.get("x_mitre_contributors", [])],
        external_references=external_references(item),
        aliases=aliases,
        raw=item,
    )


def mitre_object_type(item: dict[str, Any]) -> str:
    """Return the supported internal MITRE object type for a STIX object."""

    stix_type = item.get("type")
    if stix_type == "x-mitre-tactic":
        return "tactic"
    if stix_type == "attack-pattern":
        if item.get("x_mitre_is_subtechnique"):
            return "subtechnique"
        return "technique"
    if stix_type == "course-of-action":
        return "mitigation"
    if stix_type == "tool":
        return "tool"
    if stix_type == "malware":
        return ""
    if stix_type == "x-mitre-data-source":
        return ""
    if stix_type == "x-mitre-data-component":
        return "data_component"
    if stix_type == "x-mitre-detection-strategy":
        return "detection_strategy"
    if stix_type == "x-mitre-analytic":
        return "analytic"
    return ""


def external_id(item: dict[str, Any]) -> str:
    """Return the first mitre-attack external ID."""

    for reference in item.get("external_references", []):
        if not isinstance(reference, dict):
            continue
        if reference.get("source_name") == "mitre-attack" and reference.get("external_id"):
            return str(reference["external_id"])
    return ""


def external_url(item: dict[str, Any]) -> str:
    """Return the first mitre-attack URL."""

    for reference in item.get("external_references", []):
        if not isinstance(reference, dict):
            continue
        if reference.get("source_name") == "mitre-attack" and reference.get("url"):
            return str(reference["url"])
    return ""


def external_references(item: dict[str, Any]) -> list[dict[str, str]]:
    """Return normalized external references."""

    references: list[dict[str, str]] = []
    for reference in item.get("external_references", []):
        if not isinstance(reference, dict):
            continue
        normalized = {
            "source_name": str(reference.get("source_name", "")),
            "external_id": str(reference.get("external_id", "")),
            "url": str(reference.get("url", "")),
        }
        if any(normalized.values()):
            references.append(normalized)
    return references


def log_source_references(item: dict[str, Any]) -> list[dict[str, str]]:
    """Return normalized analytic log source references."""

    references: list[dict[str, str]] = []
    for reference in item.get("x_mitre_log_source_references", []):
        if not isinstance(reference, dict):
            continue
        normalized = {
            "x_mitre_data_component_ref": str(reference.get("x_mitre_data_component_ref", "")),
            "name": str(reference.get("name", "")),
            "channel": str(reference.get("channel", "")),
        }
        if any(normalized.values()):
            references.append(normalized)
    return references


def log_sources(item: dict[str, Any]) -> list[dict[str, str]]:
    """Return normalized data component log sources."""

    sources: list[dict[str, str]] = []
    for source in item.get("x_mitre_log_sources", []):
        if not isinstance(source, dict):
            continue
        normalized = {
            "name": str(source.get("name", "")),
            "channel": str(source.get("channel", "")),
        }
        if any(normalized.values()):
            sources.append(normalized)
    return sources


def mutable_elements(item: dict[str, Any]) -> list[dict[str, str]]:
    """Return normalized analytic mutable elements."""

    elements: list[dict[str, str]] = []
    for element in item.get("x_mitre_mutable_elements", []):
        if not isinstance(element, dict):
            continue
        normalized = {
            "field": str(element.get("field", "")),
            "description": str(element.get("description", "")),
        }
        if any(normalized.values()):
            elements.append(normalized)
    return elements


def kill_chain_tactics(item: dict[str, Any]) -> list[str]:
    """Return ATT&CK kill chain phase names for a STIX object."""

    tactics: list[str] = []
    for phase in item.get("kill_chain_phases", []):
        if not isinstance(phase, dict):
            continue
        if phase.get("kill_chain_name") == "mitre-attack" and phase.get("phase_name"):
            tactics.append(str(phase["phase_name"]))
    return tactics


def add_relationship_links(
    parsed: list[MitreParsedObject],
    stix_data: dict[str, Any],
) -> None:
    """Attach supported STIX relationship endpoints to parsed objects."""

    by_stix_id = {item.stix_id: item for item in parsed if item.stix_id}
    for item in stix_data.get("objects", []):
        if not isinstance(item, dict) or item.get("type") != "relationship":
            continue
        source = by_stix_id.get(str(item.get("source_ref", "")))
        target = by_stix_id.get(str(item.get("target_ref", "")))
        if not source or not target:
            continue
        if target.canonical_id not in source.related_object_ids:
            source.related_object_ids.append(target.canonical_id)
        if source.canonical_id not in target.related_object_ids:
            target.related_object_ids.append(source.canonical_id)


def add_analytic_reference_links(parsed: list[MitreParsedObject]) -> None:
    """Attach detection strategy analytic refs to both endpoints."""

    by_stix_id = {item.stix_id: item for item in parsed if item.stix_id}
    for item in parsed:
        for analytic_ref in item.analytic_refs:
            analytic = by_stix_id.get(analytic_ref)
            if not analytic:
                continue
            if analytic.canonical_id not in item.related_object_ids:
                item.related_object_ids.append(analytic.canonical_id)
            if item.canonical_id not in analytic.related_object_ids:
                analytic.related_object_ids.append(item.canonical_id)


def add_log_source_reference_links(parsed: list[MitreParsedObject]) -> None:
    """Attach analytic log source data component refs to both endpoints."""

    by_stix_id = {item.stix_id: item for item in parsed if item.stix_id}
    for item in parsed:
        for reference in item.log_source_references:
            component = by_stix_id.get(reference.get("x_mitre_data_component_ref", ""))
            if not component:
                continue
            if component.canonical_id not in item.related_object_ids:
                item.related_object_ids.append(component.canonical_id)
            if item.canonical_id not in component.related_object_ids:
                component.related_object_ids.append(item.canonical_id)
