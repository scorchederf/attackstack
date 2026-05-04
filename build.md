# MITRE-Only Build Scope

This project builds an Obsidian knowledge vault from MITRE ATT&CK Enterprise.

## Scope

- Generate `vault/kb/mitre/` pages from MITRE ATT&CK Enterprise STIX data.
- Generate matching `vault/ws/mitre/` workspace directories and `.gitkeep` files.
- Preserve user-created workspace notes.
- Write pure Markdown and wikilinks only.
- Keep generated `vault/kb` content safely rebuildable.
- Write source provenance, build, security, and manifest reports.

## Out Of Scope

- Analytics and detection-rule generation.
- Sigma, YARA, Splunk, Atomic Red Team, CAR, or vendor detection modules.
- LOLBAS or other enrichment modules.
- Malware-specific modules.

## Commands

```bash
python3 -m attackstack build
python3 -m attackstack build --no-download
python3 -m attackstack build --force-download
python3 -m attackstack build --module mitre
python3 -m attackstack validate
python3 -m attackstack clean
python3 -m attackstack list-modules
python3 -m attackstack show-config
```
