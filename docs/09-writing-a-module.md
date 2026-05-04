# Writing A Module

## What this is

This page explains how to add a new source module.

## Why it exists

Modules should be predictable enough for junior developers to maintain.

## How it works

Each module fetches or loads source data, caches it, parses source data into normal Python objects, resolves links to existing KB pages, registers relationships, writes Markdown pages from templates, writes indexes, and reports warnings and errors.

## Example

This repository currently builds only MITRE. Any future module should resolve MITRE references through the object index and register explicit relationships.

## Common mistakes

- Do not dynamically import arbitrary module code.
- Do not bypass central relationship handling.
- Do not let a module write into another module's files directly; use relationships and regenerate pages.

## Related pages

- [New Module Checklist](10-module-checklist.md)
- [Templates](04-templates.md)
