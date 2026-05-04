"""Fixed module registry for the MITRE-only generator."""

from __future__ import annotations

from typing import Any

from attackstack.config import Config
from attackstack.modules.mitre.manifest import MODULE_MANIFEST as MITRE_MANIFEST

AVAILABLE_MODULES: dict[str, dict[str, Any]] = {
    "mitre": MITRE_MANIFEST,
}


def list_module_rows(config: Config) -> list[dict[str, Any]]:
    """Return module details sorted by configured order."""

    module_config = config.section("modules")
    rows = []
    for name, manifest in AVAILABLE_MODULES.items():
        configured = module_config.get(name, {})
        rows.append(
            {
                "name": name,
                "display_name": manifest["display_name"],
                "enabled": bool(configured.get("enabled", manifest["enabled_by_default"])),
                "order": int(configured.get("order", 999)),
                "requires": manifest["requires"],
                "object_types": manifest["object_types"],
                "contains_offensive_content": manifest["contains_offensive_content"],
            }
        )
    return sorted(rows, key=lambda row: (row["order"], row["name"]))
