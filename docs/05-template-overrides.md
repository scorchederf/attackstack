# Template Overrides

## What this is

Template overrides let users change page bodies without changing Python code.

## Why it exists

Local vaults may need different layouts while keeping safe metadata generation.

## How it works

Custom templates take priority over default templates when present. Resolution order is module custom, custom common, module default, default common.

## Example

`templates/custom/mitre/page.md` overrides `templates/default/mitre/page.md`.

## Common mistakes

- Do not depend on executable template features.
- Do not remove required placeholders without updating tests.
- Do not place unsafe HTML in templates unless the writer sanitizes the relevant content.

## Related pages

- [Templates](04-templates.md)
