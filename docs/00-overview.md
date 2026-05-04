# Overview

## What this is

Attackstack generates an Obsidian knowledge vault for cybersecurity reference content.

## Why it exists

Generated knowledge-base pages should be rebuildable while user workspace notes are preserved.

## How it works

MITRE ATT&CK is the only generated knowledge source.

## Example

Run `python3 -m attackstack build --no-download` when the MITRE cache is already present.

## Common mistakes

- Do not edit generated `vault/kb` files directly.
- Do not create workspace note files automatically.
- Do not require Dataview or custom Obsidian plugins.

## Related pages

- [Folder Structure](02-folder-structure.md)
- [Safety Model](08-safety-model.md)
