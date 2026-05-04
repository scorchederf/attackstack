"""Project path helpers."""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from attackstack.config import Config

SAFE_FILENAME_RE = re.compile(r"[^a-z0-9.-]+")
MAX_FILENAME_LENGTH = 120


@dataclass(frozen=True)
class ProjectPaths:
    """Resolved project paths used by the generator."""

    root: Path
    vault: Path
    kb: Path
    ws: Path
    assets: Path
    cache: Path
    logs: Path
    templates: Path


def build_project_paths(config: Config, root: Path | None = None) -> ProjectPaths:
    """Build absolute paths from config."""

    project_root = (root or Path.cwd()).resolve()
    path_config = config.section("paths")
    return ProjectPaths(
        root=project_root,
        vault=resolve_under_root(project_root, str(path_config["vault"])),
        kb=resolve_under_root(project_root, str(path_config["kb"])),
        ws=resolve_under_root(project_root, str(path_config["ws"])),
        assets=resolve_under_root(project_root, str(path_config["assets"])),
        cache=resolve_under_root(project_root, str(path_config["cache"])),
        logs=resolve_under_root(project_root, str(path_config["logs"])),
        templates=resolve_under_root(project_root, str(path_config["templates"])),
    )


def resolve_under_root(root: Path, value: str) -> Path:
    """Resolve a configured path and require it to stay under the project root."""

    if contains_control_character(value):
        raise ValueError(f"Configured path contains a control character: {value!r}")
    candidate = Path(value)
    if candidate.is_absolute():
        raise ValueError(f"Configured paths must be relative to the project root: {value}")
    resolved = (root / candidate).resolve()
    if resolved != root and root not in resolved.parents:
        raise ValueError(f"Configured path escapes the project root: {value}")
    return resolved


def contains_control_character(value: str) -> bool:
    """Return True when a string contains ASCII control characters."""

    return any(ord(character) < 32 or ord(character) == 127 for character in value)


def slugify(value: str, max_length: int = MAX_FILENAME_LENGTH) -> str:
    """Convert text to a deterministic lowercase filename slug."""

    if contains_control_character(value):
        raise ValueError("Slug input contains a control character.")
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    slug = normalized.lower().strip()
    slug = slug.replace("\\", "-").replace("/", "-")
    slug = SAFE_FILENAME_RE.sub("-", slug)
    slug = re.sub(r"-{2,}", "-", slug).strip(".-")
    if not slug:
        raise ValueError("Slug input did not contain any safe filename characters.")
    if slug in {".", "..", "~"} or ".." in slug:
        raise ValueError(f"Unsafe slug value: {slug}")
    return slug[:max_length].rstrip(".-")


def canonical_id_to_filename(
    canonical_id: str,
    title: str | None = None,
    max_length: int = MAX_FILENAME_LENGTH,
) -> str:
    """Create a stable Markdown filename from a canonical ID and optional title."""

    if not canonical_id or ":" not in canonical_id:
        raise ValueError("Canonical ID must use '<module>:<object_type>:<stable_source_id>'.")
    if any(blocked in canonical_id for blocked in ("/", "\\", "~")):
        raise ValueError(f"Canonical ID contains unsafe path characters: {canonical_id}")
    if ".." in canonical_id:
        raise ValueError(f"Canonical ID contains parent traversal: {canonical_id}")

    base = slugify(canonical_id.replace(":", "-").replace(".", "-"), max_length=max_length)
    if title:
        title_slug = slugify(title.replace(".", "-"), max_length=max_length)
        candidate = f"{base}-{title_slug}"
    else:
        candidate = base
    stem = candidate[:max_length].rstrip(".-")
    if not stem:
        raise ValueError(f"Canonical ID produced an empty filename: {canonical_id}")
    return f"{stem}.md"


def safe_join(base: Path, *parts: str) -> Path:
    """Join path parts and require the final path to stay inside base."""

    current = base.resolve()
    for part in parts:
        if contains_control_character(part):
            raise ValueError(f"Path part contains a control character: {part!r}")
        candidate = Path(part)
        if candidate.is_absolute():
            raise ValueError(f"Path part must be relative: {part}")
        if any(piece in {"..", "~"} for piece in candidate.parts):
            raise ValueError(f"Path part contains unsafe traversal: {part}")
        current = current / candidate
    resolved = current.resolve()
    if resolved != base.resolve() and base.resolve() not in resolved.parents:
        raise ValueError(f"Path escapes base directory: {resolved}")
    return resolved
