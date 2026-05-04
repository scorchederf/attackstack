# Cache And Offline Mode

## What this is

The cache stores downloaded source data, source metadata, checksums, and generated indexes.

## Why it exists

Builds should be respectful, deterministic, and offline-friendly.

## How it works

The build reuses existing cache by default. Use `--force-download` to refresh and `--no-download` to require fully offline operation.

## Example

MITRE Enterprise STIX JSON is cached under `.cache/mitre/enterprise-attack.json`.

## Common mistakes

- Do not commit `.cache`.
- Do not download from URLs discovered inside source content.
- Do not allow redirects to leave the configured domain allowlist.

## Related pages

- [Source Attribution](source-attribution.md)
- [Configuration](03-configuration.md)
