# attackstack

Static, rebuildable MITRE ATT&CK Enterprise Obsidian vault.

Generated knowledge-base content is written to `vault/kb/mitre/`. Manual workspace notes live under `vault/ws/mitre/` and are preserved by normal rebuilds.

## Build

```bash
python build.py
```

Useful flags:

```bash
python build.py --verbose
python build.py --force-download
python build.py --no-download
python build.py --vault-path vault
python build.py --cache-path .cache
python build.py --log-path logs/build.log
```

The builder downloads MITRE Enterprise ATT&CK STIX JSON into `.cache/enterprise-attack.json` unless a cached copy already exists. Use `--no-download` for repeatable local rebuilds from cache, or `--force-download` to refresh MITRE data.

Logs are written to `logs/build.log`; first-run design decisions are written to `logs/decisions.log`.

## Generated Vault

The generated MITRE vault lives under:

```text
vault/kb/mitre/
├── index.md
├── all.md
├── tactics/
│   └── index.md
├── techniques/
│   └── index.md
├── tools/
│   └── index.md
├── data-sources/
│   └── index.md
├── data-components/
│   └── index.md
└── indexes/
    ├── index.md
    └── json-schema.md
```

Every rebuild deletes and recreates `vault/kb/mitre/`. It does not delete existing workspace notes.

The vault root also gets `vault/index.md`, which links to the MITRE overview, all-items index, and each generated section.

## Workspace Notes

Workspace folders mirror the generated MITRE categories:

```text
vault/ws/mitre/
├── tactics/
├── techniques/
├── tools/
├── data-sources/
├── data-components/
└── indexes/
```

Generated pages include one workspace note link near the top of the page, before the first heading.

If the workspace note exists, it is embedded:

```markdown
- ![[ws/mitre/techniques/T1053.005-scheduled-task-note|Note]]
```

If the note is missing, the page renders a creation link:

```markdown
- [[ws/mitre/techniques/T1059-command-and-scripting-interpreter-note|Note does not exist, click to create]]
```

## Links

Internal vault links use Obsidian wiki-link syntax with vault-root paths:

```markdown
[[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]
[[kb/mitre/tools/certutil_s0160|certutil (S0160)]]
```

External MITRE and reference URLs remain normal markdown links.

## Page Naming

Tactics, techniques, data sources, and data components use MITRE ID first:

```text
TA0002-execution.md
T1059-command-and-scripting-interpreter.md
T1059.001-powershell.md
DS0022-file.md
DC0009-process-creation.md
```

Tools use name first, then MITRE software ID:

```text
certutil_s0160.md
empire_s0363.md
donut_s0695.md
```

Tool links are displayed as `Name (S0123)` and are ordered alphabetically by tool name.

## Front Matter

Generated pages move MITRE metadata into YAML front matter. Common fields include:

```yaml
title:
mitre_id:
type:
stix_id:
created:
modified:
version:
domains:
contributors:
source:
source_url:
mitre_url:
generated_by:
tags:
```

Technique and subtechnique pages also include:

```yaml
is_subtechnique:
parent_technique:
tactics:
platforms:
data_sources:
data_components:
tools:
```

Tool pages include:

```yaml
aliases:
platforms:
techniques:
```

Data-source and data-component pages include relationship metadata such as `data_components`, `data_source`, and `detects`.

Tags are lowercase and slugged for filtering, while raw MITRE values keep MITRE casing in structured fields.

## Page Body

Generated object pages do not include a duplicate title heading, summary heading, or MITRE metadata section. They start with the MITRE description, then the workspace note link, then relationship sections such as tools, detection, data components, and references.

Technique pages include a compact relationship summary after the description:

```markdown
**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]
**Technique:** [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]
```

Subtechniques remain separate pages, but indexes and relationship lists nest subtechniques under their parent techniques.

## Indexes

The build generates focused folder indexes and one grouped all-items index:

```text
vault/kb/mitre/all.md
vault/kb/mitre/tactics/index.md
vault/kb/mitre/techniques/index.md
vault/kb/mitre/tools/index.md
vault/kb/mitre/data-sources/index.md
vault/kb/mitre/data-components/index.md
```

The all-items index groups tactics, techniques/subtechniques, tools, data sources, and data components in one page.

## Templates

Templates live in `templates/`. Edit those files to change generated page body layout. Front matter is generated in Python so structured list values remain valid YAML.

## Safety

Out of scope for this project: malware, groups, campaigns, MITRE Defend, HackTricks, Hacker Recipes, PATT, and IATT.

This is a documentation generator only. It does not execute commands from notes, run offensive procedures, fetch arbitrary URLs from note content, evaluate embedded code blocks, generate payloads, handle credentials, or perform scanning.
