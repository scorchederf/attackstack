# How Links Work

## What this is

Generated pages use plain Markdown links and Obsidian wikilinks.

## Why it exists

The vault should work without Dataview or custom plugins.

## How it works

Indexes and relationship sections are generated as normal Markdown. MITRE IDs, STIX IDs, ATT&CK URLs, canonical IDs, source URLs, and deterministic aliases can resolve to generated pages during the build.

## Example

A MITRE page can link to another generated MITRE page by local wikilink such as `[[kb/mitre/techniques/...|T1105 - Ingress Tool Transfer]]`.

## Common mistakes

- Do not add Dataview queries to generated pages.
- Do not manually fix generated links in `kb`; fix the source mapping or generator.

## Related pages

- [[vault/kb/help/how-to-read-generated-pages]]
