# attackstack

`attackstack` is a Python 3 generator for an Obsidian cyber knowledge vault.

It builds generated knowledge-base pages from MITRE ATT&CK source data while
preserving user workspace notes.

## Commands

```bash
python3 -m attackstack build
python3 -m attackstack validate
python3 -m attackstack clean
python3 -m attackstack list-modules
python3 -m attackstack show-config
```

Useful build flags:

```bash
python3 -m attackstack build --no-download
python3 -m attackstack build --force-download
python3 -m attackstack build --module mitre
python3 -m attackstack build --clean
```

## Vault model

- `vault/kb/` contains generated knowledge-base pages and indexes.
- `vault/ws/` contains user workspace notes and is never deleted by the generator.
- Generated pages include workspace note embeds so users can click through and create notes manually.
- The vault uses pure Markdown and wikilinks only; it does not require Dataview or Obsidian plugins.

## Safety model

Source content is treated as untrusted text. Generated files include a marker,
and clean/rebuild operations only overwrite or delete marked generated files.

## Development

```bash
python3 -m pytest
.venv/bin/python -m ruff check .
```

Developer documentation starts at `docs/index.md`.
