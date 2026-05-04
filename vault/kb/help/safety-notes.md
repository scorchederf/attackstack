# Safety Notes

## What this is

Safety notes explain how source content is handled.

## Why it exists

Some sources include offensive examples that must remain documentation only.

## How it works

The generator treats source content as untrusted text and never runs snippets. Unsafe active HTML is stripped, external downloads are allowlisted, and clean operations require generated markers.

## Example

MITRE source text is rendered as Markdown after unsafe HTML is stripped or safely preserved.

## Common mistakes

- Do not copy commands into a shell unless you understand and authorize them.
- Do not remove safety metadata from generated pages.

## Related pages

- [[vault/kb/help/how-to-read-generated-pages]]
