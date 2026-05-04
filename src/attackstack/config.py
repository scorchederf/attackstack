"""Configuration loading for attackstack.

The project keeps runtime dependencies empty in Stage 1, so this module includes
a small YAML reader for the simple mapping/list/scalar shape used by config.yml.
It is deliberately narrow and fails on unsupported structures.
"""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path
from typing import Any

DEFAULT_CONFIG: dict[str, Any] = {
    "project": {"name": "attackstack", "generator_version": "0.1.0"},
    "paths": {
        "vault": "vault",
        "kb": "vault/kb",
        "ws": "vault/ws",
        "assets": "vault/assets",
        "cache": ".cache",
        "logs": "logs",
        "templates": "templates",
    },
    "build": {
        "clean_generated": True,
        "preserve_workspace": True,
        "write_reports": True,
        "dry_run": False,
        "fail_on_warning": False,
    },
    "workspace": {
        "create_directories": True,
        "create_gitkeep": True,
        "create_empty_notes": False,
    },
    "templates": {"allow_overrides": True, "fail_on_missing_placeholders": True},
    "downloads": {
        "allow_downloads": True,
        "no_download": False,
        "force_download": False,
        "allowed_domains": [
            "raw.githubusercontent.com",
            "github.com",
            "codeload.github.com",
            "attack.mitre.org",
        ],
    },
    "safety": {
        "include_code_snippets": True,
        "strip_unsafe_html": True,
        "fail_on_unsafe_html": True,
        "preserve_safe_html_fallback": True,
        "cache_external_images": True,
        "fail_on_unresolved_mitre_links": True,
        "redact_snippets_in_logs": True,
    },
    "limits": {
        "max_source_file_mb": 50,
        "max_download_mb": 25,
        "max_markdown_page_kb": 500,
        "max_image_mb": 10,
        "max_filename_length": 120,
    },
    "modules": {
        "mitre": {
            "enabled": True,
            "order": 10,
            "source_url": (
                "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/"
                "master/enterprise-attack/enterprise-attack.json"
            ),
            "domain": "enterprise-attack",
        },
    },
}


@dataclass(frozen=True)
class Config:
    """Loaded attackstack configuration."""

    data: dict[str, Any]
    source_path: Path | None = None

    def section(self, name: str) -> dict[str, Any]:
        value = self.data.get(name, {})
        if not isinstance(value, dict):
            raise TypeError(f"Config section {name!r} must be a mapping.")
        return value


def load_config(config_path: Path | None = None) -> Config:
    """Load defaults and merge an optional config.yml file."""

    data = deepcopy(DEFAULT_CONFIG)
    path = config_path or Path("config.yml")
    if path.exists():
        file_data = load_simple_yaml(path)
        deep_merge(data, file_data)
        return Config(data=data, source_path=path)
    return Config(data=data, source_path=None)


def deep_merge(base: dict[str, Any], overlay: dict[str, Any]) -> None:
    """Merge overlay into base recursively."""

    for key, value in overlay.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            deep_merge(base[key], value)
        else:
            base[key] = value


def load_simple_yaml(path: Path) -> dict[str, Any]:
    """Load a small YAML subset used by this repository's config file."""

    entries: list[tuple[int, str, int]] = []
    for line_number, raw_line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        if indent % 2:
            raise ValueError(f"{path}:{line_number}: indentation must use multiples of two spaces.")
        entries.append((indent, raw_line.strip(), line_number))

    index = 0

    def parse_block(indent: int) -> Any:
        nonlocal index
        if index >= len(entries):
            return {}

        current_indent, current_text, _line_number = entries[index]
        if current_indent != indent:
            raise ValueError(f"{path}:{entries[index][2]}: unexpected indentation.")

        if current_text.startswith("- "):
            values: list[Any] = []
            while index < len(entries) and entries[index][0] == indent:
                _item_indent, item_text, line_number = entries[index]
                if not item_text.startswith("- "):
                    message = f"{path}:{line_number}: cannot mix list items and mapping keys."
                    raise ValueError(message)
                values.append(parse_scalar(item_text[2:].strip()))
                index += 1
            return values

        values: dict[str, Any] = {}
        while index < len(entries) and entries[index][0] == indent:
            _entry_indent, text, line_number = entries[index]
            if text.startswith("- "):
                raise ValueError(f"{path}:{line_number}: cannot mix mapping keys and list items.")
            if ":" not in text:
                raise ValueError(f"{path}:{line_number}: expected 'key: value'.")
            key, raw_value = text.split(":", 1)
            key = key.strip()
            raw_value = raw_value.strip()
            index += 1
            if raw_value:
                values[key] = parse_scalar(raw_value)
                continue
            if index < len(entries) and entries[index][0] > indent:
                values[key] = parse_block(entries[index][0])
            else:
                values[key] = {}
        return values

    if not entries:
        return {}
    loaded = parse_block(entries[0][0])
    if index != len(entries):
        line_number = entries[index][2]
        raise ValueError(f"{path}:{line_number}: could not parse remaining content.")
    if not isinstance(loaded, dict):
        raise ValueError(f"{path}: root YAML value must be a mapping.")
    return loaded


def parse_scalar(value: str) -> Any:
    """Parse basic YAML scalar values."""

    if value in {"true", "True"}:
        return True
    if value in {"false", "False"}:
        return False
    if value in {"null", "Null", "~"}:
        return None
    if (value.startswith('"') and value.endswith('"')) or (
        value.startswith("'") and value.endswith("'")
    ):
        return value[1:-1]
    try:
        return int(value)
    except ValueError:
        return value
