"""Build context placeholder for later stages."""

from __future__ import annotations

from dataclasses import dataclass
from logging import Logger

from attackstack.config import Config
from attackstack.paths import ProjectPaths


@dataclass(frozen=True)
class BuildContext:
    """Shared objects passed through the build lifecycle."""

    config: Config
    paths: ProjectPaths
    logger: Logger
