# Folder Structure

## What this is

This page explains the repository and vault folders.

## Why it exists

Generated content and user notes have different safety rules.

## How it works

`vault/kb` is generated. `vault/ws` is for user workspace notes and must be preserved. The generator creates workspace directories and `.gitkeep` files, but it does not create empty workspace note files.

## Example

A generated MITRE technique page can embed `![[ws/mitre/techniques/T1059-command-and-scripting-interpreter]]`.

## Common mistakes

- Do not delete `vault/ws`.
- Do not ignore all generated `vault/kb` content in Git.
- Do not place user notes under generated module folders in `vault/kb`.

## Related pages

- [Configuration](03-configuration.md)
- [Workspace Notes](../vault/kb/help/how-workspace-notes-work.md)
