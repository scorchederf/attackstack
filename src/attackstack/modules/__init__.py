"""Module registry with MITRE as the core build layer."""

from __future__ import annotations

from typing import Any

from attackstack.config import Config
from attackstack.modules.base import SourceModule
from attackstack.modules.mitre.core import MitreCoreModule

CORE_MODULE_NAME = "mitre"

AVAILABLE_MODULES: dict[str, SourceModule] = {
    CORE_MODULE_NAME: MitreCoreModule(),
}


def get_module(name: str) -> SourceModule:
    """Return a registered source module by name."""

    return AVAILABLE_MODULES[name]


def core_module_names() -> list[str]:
    """Return module names that always form the base build."""

    return [CORE_MODULE_NAME]


def list_module_rows(config: Config) -> list[dict[str, Any]]:
    """Return module details sorted by configured order."""

    module_config = config.section("modules")
    rows = []
    for name, module in AVAILABLE_MODULES.items():
        manifest = module.manifest
        configured = module_config.get(name, {})
        rows.append(
            {
                "name": name,
                "display_name": manifest["display_name"],
                "enabled": bool(configured.get("enabled", manifest["enabled_by_default"])),
                "order": int(configured.get("order", 999)),
                "requires": manifest["requires"],
                "core": name in core_module_names(),
                "object_types": manifest["object_types"],
                "contains_offensive_content": manifest["contains_offensive_content"],
            }
        )
    return sorted(rows, key=lambda row: (row["order"], row["name"]))
