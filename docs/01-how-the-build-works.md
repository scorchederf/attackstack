# How The Build Works

## What this is

This page describes the build pipeline behind `python3 -m attackstack build`.

## Why it exists

A predictable lifecycle keeps modules simple, testable, and safe.

## How it works

The build validates configuration, optionally cleans marked generated files, creates workspace directories, loads cached or downloaded MITRE source data, writes pages and indexes, writes object/link indexes, then writes reports.

## Example

MITRE pages are generated from ATT&CK Enterprise STIX data and linked through the generated object index.

## Common mistakes

- Do not let modules invent their own lifecycle.
- Do not download from unconfigured domains.
- Do not continue after unresolved MITRE links when strict safety is enabled.

## Related pages

- [Cache And Offline Mode](07-cache-and-offline-mode.md)
- [Link Resolution](06-link-resolution.md)
