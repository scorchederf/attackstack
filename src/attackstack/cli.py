"""Command line interface for attackstack."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from attackstack.build import (
    BuildOptions,
    clean_generated_content,
    run_build,
    validate_project,
    validation_to_text,
)
from attackstack.config import Config, load_config
from attackstack.logging_setup import configure_logging
from attackstack.modules import list_module_rows
from attackstack.paths import build_project_paths


def build_parser() -> argparse.ArgumentParser:
    """Create the top-level CLI parser."""

    parser = argparse.ArgumentParser(prog="attackstack")
    parser.add_argument("--config", default="config.yml", help="Path to a config YAML file.")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging.")

    subparsers = parser.add_subparsers(dest="command", required=True)

    build_parser_command = subparsers.add_parser("build", help="Generate the vault.")
    build_parser_command.add_argument(
        "--module", action="append", default=[], help="Module to build."
    )
    build_parser_command.add_argument(
        "--no-download", action="store_true", help="Disable downloads."
    )
    build_parser_command.add_argument(
        "--force-download", action="store_true", help="Refresh cache."
    )
    build_parser_command.add_argument(
        "--clean", action="store_true", help="Clean generated content first."
    )
    build_parser_command.add_argument(
        "--dry-run", action="store_true", help="Validate without writing pages."
    )

    validate_parser = subparsers.add_parser(
        "validate", help="Validate without writing generated pages."
    )
    validate_parser.add_argument(
        "--module", action="append", default=[], help="Module to validate."
    )

    subparsers.add_parser("clean", help="Delete generated kb files with safety checks.")
    subparsers.add_parser("list-modules", help="List available modules.")
    subparsers.add_parser("show-config", help="Print the effective configuration.")

    return parser


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint."""

    parser = build_parser()
    args = parser.parse_args(argv)
    configure_logging(verbose=args.verbose)
    config = load_config(Path(args.config))
    paths = build_project_paths(config)

    if args.command == "show-config":
        return run_show_config(config)
    if args.command == "list-modules":
        return run_list_modules(config)
    if args.command == "validate":
        result = validate_project(config, paths, selected_modules=args.module)
        print(validation_to_text(result))
        return 0 if result.ok else 1
    if args.command == "clean":
        result = clean_generated_content(paths)
        print(f"Deleted {len(result.deleted_files)} generated file(s).")
        return 0
    if args.command == "build":
        options = BuildOptions(
            modules=args.module,
            no_download=args.no_download,
            force_download=args.force_download,
            clean=args.clean,
            dry_run=args.dry_run,
            include_code_snippets=True,
        )
        report = run_build(config, paths, options)
        print(f"Build complete. Generated {len(report.generated_files)} file record(s).")
        return 0

    parser.error(f"Unsupported command: {args.command}")
    return 2


def run_show_config(config: Config) -> int:
    """Print the effective config as deterministic JSON."""

    paths = build_project_paths(config)
    payload: dict[str, Any] = {
        "config_source": str(config.source_path) if config.source_path else "defaults",
        "project_root": str(paths.root),
        "config": config.data,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


def run_list_modules(config: Config) -> int:
    """Print available modules in a simple table."""

    rows = list_module_rows(config)
    print("name    enabled  core  order  requires  object_types")
    print("------  -------  ----  -----  --------  ------------")
    for row in rows:
        requires = ", ".join(row["requires"]) if row["requires"] else "-"
        object_types = ", ".join(row["object_types"])
        enabled = "yes" if row["enabled"] else "no"
        core = "yes" if row["core"] else "no"
        print(
            f"{row['name']:<6}  {enabled:<7}  {core:<4}  "
            f"{row['order']:<5}  {requires:<8}  {object_types}"
        )
    return 0
