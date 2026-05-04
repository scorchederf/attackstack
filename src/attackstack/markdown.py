"""Markdown rendering helpers."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from attackstack.safety import GENERATED_MARKER


def utc_now_iso() -> str:
    """Return the current UTC time in ISO 8601 format."""

    return datetime.now(tz=UTC).isoformat()


def render_generated_markdown(metadata: dict[str, Any], body: str) -> str:
    """Render YAML front matter, generated marker, and Markdown body."""

    front_matter = render_yaml(metadata)
    clean_body = body.strip()
    return f"---\n{front_matter}---\n\n{GENERATED_MARKER}\n\n{clean_body}\n"


def render_yaml(data: dict[str, Any]) -> str:
    """Render a small deterministic YAML subset."""

    lines: list[str] = []
    for key in sorted(data):
        value = data[key]
        lines.extend(render_yaml_value(key, value))
    return "\n".join(lines) + "\n"


def render_yaml_value(key: str, value: Any) -> list[str]:
    """Render one YAML key/value pair."""

    if isinstance(value, bool):
        return [f"{key}: {str(value).lower()}"]
    if value is None:
        return [f"{key}: null"]
    if isinstance(value, int | float):
        return [f"{key}: {value}"]
    if isinstance(value, list):
        if not value:
            return [f"{key}: []"]
        lines = [f"{key}:"]
        for item in value:
            if isinstance(item, dict):
                lines.append("  -")
                for child_key in sorted(item):
                    child_value = yaml_scalar(item[child_key])
                    lines.append(f"    {child_key}: {child_value}")
            else:
                lines.append(f"  - {yaml_scalar(item)}")
        return lines
    if isinstance(value, dict):
        if not value:
            return [f"{key}: {{}}"]
        lines = [f"{key}:"]
        for child_key in sorted(value):
            lines.append(f"  {child_key}: {yaml_scalar(value[child_key])}")
        return lines
    return [f"{key}: {yaml_scalar(value)}"]


def yaml_scalar(value: Any) -> str:
    """Render a YAML scalar safely enough for generated metadata."""

    if isinstance(value, bool):
        return str(value).lower()
    if value is None:
        return "null"
    if isinstance(value, int | float):
        return str(value)
    text = str(value)
    escaped = text.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def wikilink(path: str, label: str | None = None) -> str:
    """Render an Obsidian wikilink."""

    target = path.removesuffix(".md")
    if label:
        return f"[[{target}|{label}]]"
    return f"[[{target}]]"
