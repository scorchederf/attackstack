"""MITRE module lifecycle helpers."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import urlopen

from attackstack.cache import SourceCache
from attackstack.config import Config
from attackstack.indexes import ObjectIndex
from attackstack.models import KnowledgeObject
from attackstack.modules.mitre.parser import (
    MITRE_SOURCE_NAME,
    MitreParsedObject,
    parse_mitre_stix,
    revoked_mitre_ids,
)

DEFAULT_MITRE_CACHE_FILENAME = "enterprise-attack.json"


@dataclass(frozen=True)
class MitreSource:
    """Loaded MITRE source data and provenance fields."""

    path: Path
    source_url: str
    source_version: str
    source_sha256: str
    retrieved_at: str


def load_mitre_source(
    config: Config,
    cache_root: Path,
    *,
    no_download: bool = False,
    force_download: bool = False,
) -> MitreSource:
    """Load MITRE source JSON from cache or download it when allowed."""

    module_config = config.section("modules").get("mitre", {})
    downloads_config = config.section("downloads")
    source_url = str(module_config.get("source_url", ""))
    source_version = str(module_config.get("version", ""))
    cache = SourceCache(cache_root, "mitre")
    cached_path = cache.source_path(DEFAULT_MITRE_CACHE_FILENAME)

    if cached_path.exists() and not force_download:
        record = cache.build_source_record(
            local_path=cached_path,
            source_name=MITRE_SOURCE_NAME,
            source_url=source_url,
            version=source_version,
        )
        return MitreSource(
            path=cached_path,
            source_url=source_url,
            source_version=source_version,
            source_sha256=record.sha256,
            retrieved_at=record.retrieved_at,
        )

    if no_download or bool(downloads_config.get("no_download", False)):
        raise FileNotFoundError(f"MITRE cache is missing and downloads are disabled: {cached_path}")
    if not bool(downloads_config.get("allow_downloads", True)):
        raise PermissionError("MITRE download requested but downloads.allow_downloads is false.")

    allowed_domains = [str(domain) for domain in downloads_config.get("allowed_domains", [])]
    source_bytes = download_allowlisted_https(source_url, allowed_domains)
    cached_path.parent.mkdir(parents=True, exist_ok=True)
    cached_path.write_bytes(source_bytes)
    record = cache.build_source_record(
        local_path=cached_path,
        source_name=MITRE_SOURCE_NAME,
        source_url=source_url,
        version=source_version,
    )
    cache.write_source_metadata(record)
    cache.write_checksums({DEFAULT_MITRE_CACHE_FILENAME: record.sha256})
    return MitreSource(
        path=cached_path,
        source_url=source_url,
        source_version=source_version,
        source_sha256=record.sha256,
        retrieved_at=record.retrieved_at,
    )


def parse_mitre_source(path: Path) -> list[MitreParsedObject]:
    """Read and parse MITRE STIX JSON from a local file."""

    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("MITRE STIX source must be a JSON object.")
    return parse_mitre_stix(payload)


def revoked_mitre_ids_from_source(path: Path) -> set[str]:
    """Read MITRE STIX JSON and return revoked external IDs."""

    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("MITRE STIX source must be a JSON object.")
    return revoked_mitre_ids(payload)


def build_mitre_object_index(objects: list[KnowledgeObject]) -> ObjectIndex:
    """Build an object/link index for generated MITRE objects."""

    index = ObjectIndex()
    for obj in objects:
        index.add(obj)
    return index


def download_allowlisted_https(url: str, allowed_domains: list[str]) -> bytes:
    """Download a URL only when it is HTTPS and domain allowlisted."""

    parsed = urlparse(url)
    if parsed.scheme != "https":
        raise PermissionError(f"Only HTTPS downloads are allowed: {url}")
    if parsed.netloc not in allowed_domains:
        raise PermissionError(f"Download domain is not allowlisted: {parsed.netloc}")
    with urlopen(url, timeout=30) as response:  # noqa: S310 - URL is HTTPS and allowlisted.
        final_url = response.geturl()
        final_domain = urlparse(final_url).netloc
        if urlparse(final_url).scheme != "https" or final_domain not in allowed_domains:
            raise PermissionError(f"Redirect target is not allowlisted: {final_url}")
        return response.read()
