# How kb And ws Work

## What this is

`kb` contains generated pages. `ws` contains user notes.

## Why it exists

The generator can rebuild `kb` while preserving `ws`.

## How it works

Generated pages link to matching workspace paths but do not create empty note files. Rebuilds can replace marked generated `kb` files, but they must not delete or overwrite `ws`.

## Example

`vault/ws/mitre/techniques/` can hold local notes about MITRE techniques such as Command and Scripting Interpreter.

## Common mistakes

- Do not store user notes in generated module folders.
- Do not delete `.gitkeep` files unless the directory contains another tracked note.

## Related pages

- [[vault/kb/help/how-workspace-notes-work]]
