import json

import pytest

from attackstack.config import load_config
from attackstack.modules.mitre.module import (
    DEFAULT_MITRE_CACHE_FILENAME,
    build_mitre_object_index,
    download_allowlisted_https,
    load_mitre_source,
    parse_mitre_source,
)
from attackstack.modules.mitre.parser import parse_mitre_stix
from attackstack.modules.mitre.writer import MitreWriter
from tests.modules.mitre.test_parser import sample_stix


def test_load_mitre_source_uses_existing_cache_without_download(tmp_path) -> None:
    cache_path = tmp_path / ".cache" / "mitre" / DEFAULT_MITRE_CACHE_FILENAME
    cache_path.parent.mkdir(parents=True)
    cache_path.write_text(json.dumps({"objects": []}), encoding="utf-8")
    config = load_config(tmp_path / "missing.yml")

    source = load_mitre_source(config, tmp_path / ".cache", no_download=True)

    assert source.path == cache_path
    assert source.source_sha256


def test_load_mitre_source_fails_when_cache_missing_and_download_disabled(tmp_path) -> None:
    config = load_config(tmp_path / "missing.yml")

    with pytest.raises(FileNotFoundError, match="downloads are disabled"):
        load_mitre_source(config, tmp_path / ".cache", no_download=True)


def test_parse_mitre_source_reads_json_file(tmp_path) -> None:
    source = tmp_path / "enterprise-attack.json"
    source.write_text(json.dumps({"objects": []}), encoding="utf-8")

    assert parse_mitre_source(source) == []


def test_download_allowlisted_https_rejects_http() -> None:
    with pytest.raises(PermissionError, match="Only HTTPS"):
        download_allowlisted_https("http://example.invalid/source.json", ["example.invalid"])


def test_download_allowlisted_https_rejects_unlisted_domain() -> None:
    with pytest.raises(PermissionError, match="not allowlisted"):
        download_allowlisted_https("https://example.invalid/source.json", ["allowed.invalid"])


def test_build_mitre_object_index_supports_link_resolution(tmp_path) -> None:
    writer = MitreWriter(
        vault_root=tmp_path / "vault",
        kb_root=tmp_path / "vault" / "kb",
        ws_root=tmp_path / "vault" / "ws",
        template_root=tmp_path / "templates",
    )
    objects = [writer.to_knowledge_object(item) for item in parse_mitre_stix(sample_stix())]

    index = build_mitre_object_index(objects)

    assert index.resolve_mitre_id("T1059") is not None
    assert index.resolve_source_url("https://attack.mitre.org/techniques/T1059/") is not None
