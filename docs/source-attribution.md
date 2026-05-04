# Source Attribution

## What this is

This page tracks how generated pages should attribute source data.

## Why it exists

Generated pages must be auditable and clear about provenance.

## How it works

Page metadata records source name, URL, version, retrieval time, and SHA256. Reports also write `logs/source-provenance.json` and `logs/source-provenance.md`.

## Example

MITRE pages identify MITRE ATT&CK Enterprise and include source URLs/resources where available.

## Common mistakes

- Do not put long source descriptions into YAML metadata.
- Do not omit source hashes from generated pages or build reports.

## Related pages

- [Cache And Offline Mode](07-cache-and-offline-mode.md)
