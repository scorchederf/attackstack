# Writing A Module

## What this is

This page explains how to add a new source module.

## Why it exists

Modules should be predictable enough for junior developers to maintain.

## How it works

MITRE is the core module. It builds first, creates the base ATT&CK object index, and should be treated as the stable reference layer for every other module.

Each additional module fetches or loads source data, caches it, parses source data into normal Python objects, resolves links to the MITRE core through the object index, registers relationships, writes Markdown pages from templates, writes indexes, and reports warnings and errors.

## Example

This repository currently builds MITRE as core. Any future module should implement the shared `SourceModule` lifecycle, depend on MITRE through the core object index, and avoid modifying MITRE pages directly.

## Common mistakes

- Do not dynamically import arbitrary module code.
- Do not make a module bypass the MITRE core object index.
- Do not bypass central relationship handling.
- Do not let a module write into MITRE files directly; use relationships and regenerate the module's own pages.

## Related pages

- [New Module Checklist](10-module-checklist.md)
- [Agent Module Build Instructions](13-agent-module-build-instructions.md)
- [Templates](04-templates.md)
