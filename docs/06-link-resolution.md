# Link Resolution

## What this is

Link resolution maps external source IDs and URLs to generated local pages.

## Why it exists

Modules need deterministic links and unresolved MITRE links must fail the build.

## How it works

The object index supports canonical IDs, MITRE IDs, STIX IDs, MITRE URLs, source URLs, local KB paths, and deterministic aliases. Ambiguous aliases are not resolved.

## Example

`T1105` resolves to the generated MITRE technique page for Ingress Tool Transfer.

## Common mistakes

- Do not use fuzzy matching in v1.
- Do not hide unresolved MITRE links.
- Do not infer relationships only from body links; register them explicitly.

## Related pages

- [How The Build Works](01-how-the-build-works.md)
- [Writing A Module](09-writing-a-module.md)
