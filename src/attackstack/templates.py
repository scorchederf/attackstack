"""Plain Markdown template loading and rendering."""

from __future__ import annotations

import string
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from attackstack.paths import safe_join


class MissingTemplatePlaceholder(KeyError):
    """Raised when a template references a missing required placeholder."""


@dataclass(frozen=True)
class TemplateLoader:
    """Load templates using the project override order."""

    template_root: Path
    allow_overrides: bool = True

    def resolve_template(self, module: str, template_name: str) -> Path:
        """Return the first matching template path for a module."""

        candidates = []
        if self.allow_overrides:
            candidates.extend(
                [
                    ("custom", module, template_name),
                    ("custom", "common", template_name),
                ]
            )
        candidates.extend(
            [
                ("default", module, template_name),
                ("default", "common", template_name),
            ]
        )

        for parts in candidates:
            candidate = safe_join(self.template_root, *parts)
            if candidate.exists():
                return candidate
        raise FileNotFoundError(f"No template found for module={module!r}, name={template_name!r}.")

    def load_template(self, module: str, template_name: str) -> str:
        """Load template text."""

        return self.resolve_template(module, template_name).read_text(encoding="utf-8")


class StrictFormatMap(dict[str, Any]):
    """Format mapping that fails when a placeholder is missing."""

    def __missing__(self, key: str) -> str:
        raise MissingTemplatePlaceholder(f"Missing template placeholder: {key}") from None


def render_template(template_text: str, context: Mapping[str, Any]) -> str:
    """Render a simple str.format_map template with required-placeholder checks."""

    required = extract_placeholders(template_text)
    missing = sorted(name for name in required if name not in context)
    if missing:
        joined = ", ".join(missing)
        raise MissingTemplatePlaceholder(f"Missing template placeholder(s): {joined}")
    return template_text.format_map(StrictFormatMap(context))


def extract_placeholders(template_text: str) -> set[str]:
    """Return named placeholders referenced by a format string."""

    formatter = string.Formatter()
    names: set[str] = set()
    for _literal_text, field_name, _format_spec, _conversion in formatter.parse(template_text):
        if field_name:
            names.add(field_name.split(".", 1)[0].split("[", 1)[0])
    return names
