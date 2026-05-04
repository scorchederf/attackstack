# Developer Documentation

## What this is

This folder explains how the attackstack generator is built, run, tested, and extended.

## Why it exists

The generator handles untrusted cybersecurity source content, so its behavior needs to be explicit and reviewable.

## How it works

Read the pages in order when changing build behavior. Use `09-writing-a-module.md`, `10-module-checklist.md`, and `13-agent-module-build-instructions.md` when adding a source.

## Example

Start with `00-overview.md`, run `python3 -m attackstack validate`, then read `09-writing-a-module.md` and `13-agent-module-build-instructions.md` before adding a source.

## Common mistakes

- Do not add plugin-dependent vault features.
- Do not execute source content.
- Do not edit generated pages instead of changing writers or templates.

## Related pages

- [Overview](00-overview.md)
- [How The Build Works](01-how-the-build-works.md)
- [Writing a Module](09-writing-a-module.md)
- [Agent Module Build Instructions](13-agent-module-build-instructions.md)
