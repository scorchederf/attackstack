# Troubleshooting

## What this is

This page lists common build and validation problems.

## Why it exists

Failures should be actionable without reading all source code.

## How it works

Read CLI errors, inspect `logs/` when available, then check configuration, cache state, templates, and unresolved MITRE links.

## Example

If `build --no-download` fails because cache is missing, populate `.cache/mitre/enterprise-attack.json`, or rerun without `--no-download`.

## Common mistakes

- Do not ignore unresolved MITRE link failures.
- Do not delete `.cache/indexes` while expecting offline relationship reports to remain available.

## Related pages

- [Configuration](03-configuration.md)
