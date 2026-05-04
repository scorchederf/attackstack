"""Source cache helpers."""

from __future__ import annotations

import hashlib
import json
import shutil
from dataclasses import asdict
from datetime import UTC, datetime
from pathlib import Path

from attackstack.models import SourceRecord
from attackstack.paths import safe_join, slugify

CHECKSUMS_FILENAME = "checksums.json"
SOURCE_METADATA_FILENAME = "source-metadata.json"


def utc_now_iso() -> str:
    """Return the current UTC time in ISO 8601 format."""

    return datetime.now(tz=UTC).isoformat()


def sha256_file(path: Path) -> str:
    """Calculate a file SHA256 digest."""

    digest = hashlib.sha256()
    with path.open("rb") as file_handle:
        for chunk in iter(lambda: file_handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sha256_text(text: str) -> str:
    """Calculate a SHA256 digest for UTF-8 text."""

    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class SourceCache:
    """Manage local cached source files for one module."""

    def __init__(self, cache_root: Path, module_name: str) -> None:
        self.cache_root = cache_root
        self.module_name = slugify(module_name)
        self.module_cache_dir = safe_join(cache_root, self.module_name)

    def source_path(self, filename: str) -> Path:
        """Return a safe path for a cached source file."""

        return safe_join(self.module_cache_dir, filename)

    def metadata_path(self) -> Path:
        """Return the module source metadata path."""

        return safe_join(self.module_cache_dir, SOURCE_METADATA_FILENAME)

    def checksums_path(self) -> Path:
        """Return the module checksums path."""

        return safe_join(self.module_cache_dir, CHECKSUMS_FILENAME)

    def has_cached_source(self, filename: str) -> bool:
        """Return True when a cached source file exists."""

        return self.source_path(filename).is_file()

    def cache_file(
        self,
        source_file: Path,
        cached_filename: str,
        *,
        source_name: str,
        source_url: str,
        version: str = "",
        force: bool = False,
        retrieved_at: str | None = None,
    ) -> SourceRecord:
        """Copy a local source file into cache and write metadata/checksums."""

        destination = self.source_path(cached_filename)
        destination.parent.mkdir(parents=True, exist_ok=True)
        if force or not destination.exists():
            shutil.copyfile(source_file, destination)
        record = self.build_source_record(
            local_path=destination,
            source_name=source_name,
            source_url=source_url,
            version=version,
            retrieved_at=retrieved_at,
        )
        self.write_source_metadata(record)
        self.write_checksums({cached_filename: record.sha256})
        return record

    def build_source_record(
        self,
        *,
        local_path: Path,
        source_name: str,
        source_url: str,
        version: str = "",
        retrieved_at: str | None = None,
    ) -> SourceRecord:
        """Build provenance metadata for a cached local source file."""

        return SourceRecord(
            name=source_name,
            url=source_url,
            local_path=local_path,
            version=version,
            retrieved_at=retrieved_at or utc_now_iso(),
            sha256=sha256_file(local_path),
        )

    def write_source_metadata(self, record: SourceRecord) -> None:
        """Write source metadata JSON."""

        self.module_cache_dir.mkdir(parents=True, exist_ok=True)
        payload = source_record_to_json(record)
        write_json(self.metadata_path(), payload)

    def read_source_metadata(self) -> SourceRecord:
        """Read source metadata JSON."""

        payload = json.loads(self.metadata_path().read_text(encoding="utf-8"))
        return source_record_from_json(payload)

    def write_checksums(self, checksums: dict[str, str]) -> None:
        """Write source checksum JSON."""

        self.module_cache_dir.mkdir(parents=True, exist_ok=True)
        write_json(self.checksums_path(), checksums)

    def read_checksums(self) -> dict[str, str]:
        """Read source checksum JSON, or return an empty mapping when absent."""

        path = self.checksums_path()
        if not path.exists():
            return {}
        payload = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(payload, dict):
            raise ValueError(f"Checksum file must contain a JSON object: {path}")
        return {str(key): str(value) for key, value in payload.items()}


def source_record_to_json(record: SourceRecord) -> dict[str, str]:
    """Convert a SourceRecord into JSON-safe data."""

    payload = asdict(record)
    payload["local_path"] = str(record.local_path)
    return payload


def source_record_from_json(payload: dict[str, str]) -> SourceRecord:
    """Convert JSON metadata into a SourceRecord."""

    return SourceRecord(
        name=str(payload["name"]),
        url=str(payload["url"]),
        local_path=Path(payload["local_path"]),
        version=str(payload.get("version", "")),
        retrieved_at=str(payload["retrieved_at"]),
        sha256=str(payload["sha256"]),
    )


def write_json(path: Path, payload: object) -> None:
    """Write deterministic JSON."""

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
