# Configuration

## What this is

Configuration controls paths, safety behavior, downloads, and enabled modules.

## Why it exists

Defaults should work while still allowing local changes.

## How it works

The CLI loads built-in defaults and merges `config.yml` when present. CLI flags can select the MITRE module, disable downloads, force cache refresh, clean generated files, and run dry runs.

## Example

Run `python3 -m attackstack show-config` to inspect the effective configuration. Run `python3 -m attackstack build --module mitre --no-download` to build only MITRE from cache.

## Common mistakes

- Do not commit local secrets.
- Do not use absolute paths for generated output.
- Do not disable MITRE; it is the required generated module.

## Related pages

- [Safety Model](08-safety-model.md)
- [Cache And Offline Mode](07-cache-and-offline-mode.md)
