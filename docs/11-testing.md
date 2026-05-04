# Testing

## What this is

Tests verify CLI behavior, config loading, paths, docs, and later build safety.

## Why it exists

The generator must be safe to rebuild and simple to change.

## How it works

Run `python3 -m pytest` for tests and `.venv/bin/python -m ruff check .` for linting.

## Example

Current tests cover CLI commands, config parsing, path safety, templates, cache, reports, object/link/relationship indexes, workspace handling, MITRE, build orchestration, and docs.

## Common mistakes

- Do not test only happy paths once safety code exists.
- Do not skip tests for clean, unresolved MITRE links, or workspace preservation.

## Related pages

- [Troubleshooting](12-troubleshooting.md)
