from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path

import pytest

from attackstack.build import (
    BuildOptions,
    clean_generated_content,
    enabled_module_names,
    run_build,
    validate_project,
)
from attackstack.config import DEFAULT_CONFIG, Config
from attackstack.paths import build_project_paths


def make_config(root: Path, *, mitre_enabled: bool = True) -> Config:
    data = deepcopy(DEFAULT_CONFIG)
    data["paths"] = {
        "vault": "vault",
        "kb": "vault/kb",
        "ws": "vault/ws",
        "assets": "vault/assets",
        "cache": ".cache",
        "logs": "logs",
        "templates": "templates",
    }
    data["downloads"]["no_download"] = True
    data["modules"]["mitre"]["enabled"] = mitre_enabled
    return Config(data=data, source_path=root / "config.yml")


def create_required_project_files(root: Path) -> None:
    for path in [
        root / "docs" / "index.md",
        root / "docs" / "09-writing-a-module.md",
        root / "vault" / "kb" / "help" / "index.md",
    ]:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Doc\n", encoding="utf-8")
    mitre_template = root / "templates" / "default" / "mitre" / "page.md"
    mitre_template.parent.mkdir(parents=True, exist_ok=True)
    mitre_template.write_text(
        "{description_block}\n",
        encoding="utf-8",
    )


def create_cached_sources(root: Path) -> None:
    mitre_cache = root / ".cache" / "mitre"
    mitre_cache.mkdir(parents=True, exist_ok=True)
    mitre_cache.joinpath("enterprise-attack.json").write_text(
        json.dumps(
            {
                "objects": [
                    mitre_object(
                        "x-mitre-tactic",
                        "TA0011",
                        "Command and Control",
                    ),
                    mitre_object("attack-pattern", "T1105", "Ingress Tool Transfer"),
                    mitre_object("attack-pattern", "T1027", "Obfuscated Files"),
                ]
            }
        ),
        encoding="utf-8",
    )


def mitre_object(stix_type: str, mitre_id: str, name: str) -> dict:
    item = {
        "type": stix_type,
        "id": f"{stix_type}--11111111-1111-4111-8111-{mitre_id.lower().replace('.', '0'):0<12}",
        "name": name,
        "description": f"{name} description.",
        "external_references": [
            {
                "source_name": "mitre-attack",
                "external_id": mitre_id,
                "url": f"https://attack.mitre.org/techniques/{mitre_id}/",
            }
        ],
    }
    if stix_type == "x-mitre-tactic":
        item["description"] = (
            "Adversaries may establish and maintain command and control communications "
            "with compromised systems."
        )
        item["x_mitre_shortname"] = "command-and-control"
        item["external_references"][0]["url"] = "https://attack.mitre.org/tactics/TA0011/"
    return item


def test_validate_project_passes_for_fixture_project(tmp_path: Path) -> None:
    create_required_project_files(tmp_path)
    config = make_config(tmp_path)
    paths = build_project_paths(config, root=tmp_path)

    result = validate_project(config, paths)

    assert result.ok


def test_validate_project_keeps_mitre_enabled_as_core(tmp_path: Path) -> None:
    create_required_project_files(tmp_path)
    config = make_config(tmp_path, mitre_enabled=False)
    paths = build_project_paths(config, root=tmp_path)

    result = validate_project(config, paths)

    assert result.ok
    assert enabled_module_names(config) == ["mitre"]


def test_enabled_module_names_are_ordered(tmp_path: Path) -> None:
    config = make_config(tmp_path)

    assert enabled_module_names(config) == ["mitre"]


def test_run_build_generates_vault_reports_indexes_and_workspace(tmp_path: Path) -> None:
    create_required_project_files(tmp_path)
    create_cached_sources(tmp_path)
    config = make_config(tmp_path)
    paths = build_project_paths(config, root=tmp_path)

    report = run_build(config, paths, BuildOptions(no_download=True))

    assert (tmp_path / "vault" / "kb" / "index.md").is_file()
    assert (tmp_path / "vault" / "kb" / "mitre" / "techniques").is_dir()
    assert (tmp_path / "vault" / "ws" / "mitre" / "techniques" / ".gitkeep").is_file()
    assert not list((tmp_path / "vault" / "ws").rglob("*.md"))
    assert (tmp_path / ".cache" / "indexes" / "object_index.json").is_file()
    assert (tmp_path / ".cache" / "indexes" / "link_index.json").is_file()
    assert (tmp_path / "logs" / "build-report.json").is_file()
    assert (tmp_path / "logs" / "last-build-manifest.json").is_file()
    provenance = json.loads((tmp_path / "logs" / "source-provenance.json").read_text())
    assert [source["name"] for source in provenance["sources"]] == ["MITRE ATT&CK Enterprise"]
    assert "mitre" in report.source_hashes

    mitre_page = (
        tmp_path
        / "vault"
        / "kb"
        / "mitre"
        / "techniques"
        / "T1105-ingress-tool-transfer.md"
    )
    mitre_content = mitre_page.read_text(encoding="utf-8")
    assert "> [!abstract]- detect" not in mitre_content

    tactics_index = tmp_path / "vault" / "kb" / "mitre" / "tactics" / "index.md"
    tactics_index_content = tactics_index.read_text(encoding="utf-8")
    assert (
        "Adversaries may establish and maintain command and control communications "
        "with compromised systems."
    ) in tactics_index_content
    assert "[[Adversaries may establish" not in tactics_index_content


def test_run_build_can_disable_code_snippets(tmp_path: Path) -> None:
    create_required_project_files(tmp_path)
    create_cached_sources(tmp_path)
    config = make_config(tmp_path)
    paths = build_project_paths(config, root=tmp_path)

    run_build(config, paths, BuildOptions(no_download=True, include_code_snippets=False))


def test_clean_generated_content_preserves_workspace_and_help(tmp_path: Path) -> None:
    create_required_project_files(tmp_path)
    create_cached_sources(tmp_path)
    config = make_config(tmp_path)
    paths = build_project_paths(config, root=tmp_path)
    run_build(config, paths, BuildOptions(no_download=True))
    user_note = tmp_path / "vault" / "ws" / "mitre" / "techniques" / "user.md"
    user_note.write_text("user note", encoding="utf-8")

    result = clean_generated_content(paths)

    assert result.deleted_files
    assert user_note.exists()
    assert (tmp_path / "vault" / "kb" / "help" / "index.md").exists()
    assert not (tmp_path / "vault" / "kb" / "mitre" / "index.md").exists()


def test_clean_generated_content_fails_on_unmarked_generated_area_file(tmp_path: Path) -> None:
    create_required_project_files(tmp_path)
    config = make_config(tmp_path)
    paths = build_project_paths(config, root=tmp_path)
    unmarked = tmp_path / "vault" / "kb" / "mitre" / "index.md"
    unmarked.parent.mkdir(parents=True)
    unmarked.write_text("user content", encoding="utf-8")

    with pytest.raises(ValueError, match="unmarked"):
        clean_generated_content(paths)
