# Safety Model

## What this is

The safety model treats all ingested source content as untrusted text.

## Why it exists

Cybersecurity sources can contain offensive examples that must never be executed.

## How it works

Source snippets are written as inert Markdown, unsafe HTML is stripped, generated-file overwrite and deletion require a marker, and logs avoid raw offensive snippets.

## Example

MITRE source text is rendered as Markdown after unsafe HTML is stripped or safely preserved.

## Common mistakes

- Do not use `eval` or `exec`.
- Do not preserve active script tags.
- Do not overwrite or delete unmarked files in generated folders.

## Related pages

- [Troubleshooting](12-troubleshooting.md)
- [Cache And Offline Mode](07-cache-and-offline-mode.md)
