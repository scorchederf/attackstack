import json
from pathlib import Path

import pytest

from attackstack.cache import SourceCache, sha256_file, sha256_text


def test_sha256_text_is_deterministic() -> None:
    assert sha256_text("attackstack") == sha256_text("attackstack")
    assert sha256_text("attackstack") != sha256_text("AttackStack")


def test_sha256_file_matches_text_digest(tmp_path: Path) -> None:
    path = tmp_path / "source.txt"
    path.write_text("attackstack", encoding="utf-8")

    assert sha256_file(path) == sha256_text("attackstack")


def test_source_cache_writes_and_reads_metadata(tmp_path: Path) -> None:
    source = tmp_path / "enterprise-attack.json"
    source.write_text('{"objects": []}', encoding="utf-8")
    cache = SourceCache(tmp_path / ".cache", "mitre")

    record = cache.cache_file(
        source,
        "enterprise-attack.json",
        source_name="MITRE ATT&CK Enterprise",
        source_url="https://example.invalid/enterprise-attack.json",
        version="19.0",
        retrieved_at="2026-05-03T08:00:00+00:00",
    )
    loaded = cache.read_source_metadata()

    assert record == loaded
    assert loaded.sha256 == sha256_file(cache.source_path("enterprise-attack.json"))
    assert json.loads(cache.metadata_path().read_text(encoding="utf-8"))["version"] == "19.0"


def test_source_cache_writes_checksums(tmp_path: Path) -> None:
    source = tmp_path / "enterprise-attack.json"
    source.write_text('{"objects": []}\n', encoding="utf-8")
    cache = SourceCache(tmp_path / ".cache", "mitre")

    record = cache.cache_file(
        source,
        "enterprise-attack.json",
        source_name="MITRE ATT&CK Enterprise",
        source_url="https://example.invalid/enterprise-attack.json",
    )

    assert cache.read_checksums() == {"enterprise-attack.json": record.sha256}


def test_source_cache_reuses_existing_cache_without_force(tmp_path: Path) -> None:
    source = tmp_path / "source.txt"
    source.write_text("first", encoding="utf-8")
    cache = SourceCache(tmp_path / ".cache", "mitre")

    first = cache.cache_file(source, "source.txt", source_name="Source", source_url="https://a")
    source.write_text("second", encoding="utf-8")
    second = cache.cache_file(source, "source.txt", source_name="Source", source_url="https://a")

    assert first.sha256 == second.sha256
    assert cache.source_path("source.txt").read_text(encoding="utf-8") == "first"


def test_source_cache_force_replaces_existing_cache(tmp_path: Path) -> None:
    source = tmp_path / "source.txt"
    source.write_text("first", encoding="utf-8")
    cache = SourceCache(tmp_path / ".cache", "mitre")

    first = cache.cache_file(source, "source.txt", source_name="Source", source_url="https://a")
    source.write_text("second", encoding="utf-8")
    second = cache.cache_file(
        source,
        "source.txt",
        source_name="Source",
        source_url="https://a",
        force=True,
    )

    assert first.sha256 != second.sha256
    assert cache.source_path("source.txt").read_text(encoding="utf-8") == "second"


def test_source_cache_rejects_unsafe_cached_filename(tmp_path: Path) -> None:
    cache = SourceCache(tmp_path / ".cache", "mitre")

    with pytest.raises(ValueError, match="traversal"):
        cache.source_path("../outside.json")
