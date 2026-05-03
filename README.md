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

The vault root also gets `vault/index.md`, which links to the MITRE overview and each generated section.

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

When MITRE ATT&CK URLs point at an object generated in this vault, the builder rewrites them to internal wiki links. External URLs remain normal markdown links only when there is no local generated page.

MITRE inline citation markers are resolved from each object's `external_references` list:

```markdown
(Citation: WMI 1-3)
```

If `WMI 1-3` matches an `external_references[].source_name`, the description renders it as a markdown link. If that reference URL points at another generated ATT&CK page, the link is internal; otherwise it stays external. Unmatched citation markers are left unchanged so missing or unusual MITRE source names stay visible.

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
external_references:
generated_by:
tags:
```

`external_references` is normalized to a compact list of `source_name`, `external_id`, and `url` values. The full ATT&CK description stays in the page body rather than front matter.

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

Relationship sections render as markdown lists with linked names. Tool and data-component relationships prefer internal wiki links when the target object exists locally.

Technique pages include a compact relationship summary after the description:

```markdown
**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]
**Technique:** [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]
```

Subtechniques remain separate pages, but indexes and relationship lists nest subtechniques under their parent techniques. Parent technique pages roll up tools from their subtechniques so a parent such as `T1053 Scheduled Task/Job` shows tools attached to `T1053.*` child techniques as well as tools directly attached to the parent.

References are built from `external_references`. If a description cites specific references, the page-level References section is limited to those cited entries. The page's own MITRE ATT&CK URL is omitted from References to avoid self-links.

## Indexes

The build generates focused folder indexes:

```text
vault/kb/mitre/tactics/index.md
vault/kb/mitre/techniques/index.md
vault/kb/mitre/tools/index.md
vault/kb/mitre/data-sources/index.md
vault/kb/mitre/data-components/index.md
```

## Templates

Templates live in `templates/`. Edit those files to change generated page body layout. Front matter is generated in Python so structured list values remain valid YAML.

## Safety

Out of scope for this project: malware, groups, campaigns, MITRE Defend, HackTricks, Hacker Recipes, PATT, and IATT.

This is a documentation generator only. It does not execute commands from notes, run offensive procedures, fetch arbitrary URLs from note content, evaluate embedded code blocks, generate payloads, handle credentials, or perform scanning.
