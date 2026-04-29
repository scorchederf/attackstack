# Project Goal

Build a static, rebuildable **MITRE ATT&CK Enterprise Obsidian vault** focused on:

```text
MITRE ATT&CK Enterprise
├── tactics
├── techniques
├── subtechniques
├── tools only
├── data sources
├── data components
├── detection guidance
└── manual workspace notes
```

Out of scope for now:

```text
malware
groups
campaigns
MITRE Defend
HackTricks
Hacker Recipes
PATT
IATT
```

---

# Folder Structure

```text
project-root/
├── build.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── .cache/
│   ├── enterprise-attack.json
│   ├── metadata.json
│   └── schema/
│       └── enterprise-attack-schema.md
│
├── logs/
│   ├── build.log
│   └── decisions.log
│
├── templates/
│   ├── tactic.md
│   ├── technique.md
│   ├── tool.md
│   ├── data_source.md
│   ├── data_component.md
│   ├── moc.md
│   ├── workspace_index.md
│   └── missing.md
│
└── vault/
    ├── README.md
    ├── kb/
    │   └── mitre/
    │       ├── tactics/
    │       ├── techniques/
    │       ├── tools/
    │       ├── data-sources/
    │       ├── data-components/
    │       ├── indexes/
    │       └── mocs/
    │
    └── ws/
        ├── attack-notes/
        ├── detection-notes/
        ├── labs/
        ├── mappings/
        └── README.md
```

---

# Main Design

```text
enterprise-attack.json
        │
        ▼
.cache/
        │
        ▼
build.py
        │
        ├── parse STIX objects
        ├── resolve relationships
        ├── scan ws notes
        ├── render templates
        ├── generate MOCs
        ├── generate missing-note links
        ├── write logs
        └── output schema
        │
        ▼
vault/kb/mitre/
```

---

# Rebuild Rule

Every build deletes and recreates:

```text
vault/kb/mitre/
```

But must **never delete**:

```text
vault/ws/
```

Ownership model:

```text
vault/kb/mitre/  = generated
vault/ws/        = user-written
```

---

# CLI Behaviour

Use a simple command:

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

Recommended defaults:

```text
--verbose         false
--force-download  false
--no-download     false
```

---

# Logging

Write timestamped logs to:

```text
logs/build.log
```

Example format:

```text
[2026-04-29 19:42:10] [INFO] Starting build
[2026-04-29 19:42:11] [INFO] Loaded cached enterprise-attack.json
[2026-04-29 19:42:12] [INFO] Parsed 14 tactics
[2026-04-29 19:42:12] [INFO] Parsed 691 techniques
[2026-04-29 19:42:12] [INFO] Parsed 44 tools
[2026-04-29 19:42:13] [INFO] Build complete
```

Verbose mode should print the same messages to console.

---

# Decision Log

Create a human-readable project decision log:

```text
logs/decisions.log
```

This is not a chat transcript. It is a record of design decisions.

Example:

```text
[2026-04-29 19:45:00] Use raw MITRE STIX JSON directly instead of mitreattack-python.
[2026-04-29 19:46:00] Generated content lives under vault/kb/mitre.
[2026-04-29 19:47:00] Manual notes live under vault/ws and are never overwritten.
[2026-04-29 19:48:00] Malware, groups, campaigns, Defend, and external offensive sources are out of scope for phase 1.
```

---

# Cache Design

Use `.cache/` for downloaded MITRE data.

```text
.cache/
├── enterprise-attack.json
├── metadata.json
└── schema/
    └── enterprise-attack-schema.md
```

The build should:

```text
if .cache/enterprise-attack.json exists:
    use cached file
else:
    download latest configured file
```

Add `--force-download` to refresh.

---

# Security / Safety Requirements

Because this vault may contain offensive security notes:

```text
Do not execute commands from notes.
Do not fetch arbitrary URLs from note content.
Do not evaluate embedded code blocks.
Do not run shell commands from YAML/frontmatter.
Treat all workspace content as untrusted text.
Only parse metadata fields explicitly needed.
Use pathlib for path handling.
Prevent path traversal.
Only write inside configured vault/build/cache/log directories.
```

Also:

```text
No automatic execution of offensive procedures.
No generated exploit runners.
No active scanning.
No payload generation.
No credential handling.
```

This is a **documentation generator**, not an execution framework.

---

# Internal Data Model

Build these indexes:

```text
by_stix_id
by_mitre_id
by_type
relationships_by_source
relationships_by_target
```

ASCII model:

```text
STIX Object
   │
   ├── attack-pattern
   │     ├── technique
   │     └── subtechnique
   │
   ├── x-mitre-tactic
   │     └── tactic
   │
   ├── tool
   │     └── software excluding malware
   │
   ├── x-mitre-data-source
   │     └── data source
   │
   ├── x-mitre-data-component
   │     └── data component
   │
   └── relationship
         └── links objects together
```

---

# Relationship Model

```text
TACTIC
  │
  └── contains
        ▼
TECHNIQUE
  │
  ├── has child
  │     ▼
  │   SUBTECHNIQUE
  │
  ├── used by
  │     ▼
  │   TOOL
  │
  ├── detected by
  │     ▼
  │   DATA COMPONENT
  │       │
  │       ▼
  │   DATA SOURCE
  │
  └── enriched by
        ▼
      WS NOTES
```

---

# Generated Pages

Generate these page types:

```text
kb/mitre/tactics/
kb/mitre/techniques/
kb/mitre/tools/
kb/mitre/data-sources/
kb/mitre/data-components/
kb/mitre/indexes/
kb/mitre/mocs/
```

Each page should include:

```text
YAML frontmatter
title
summary
MITRE metadata
relationships
references
workspace links
missing note links
```

---

# Missing Note Link Feature

Add a standard link to create related notes.

Example on a technique page:

```markdown
## Workspace

- [Attack note does not exist, click to create](../../ws/attack-notes/T1059.001-powershell.md)
- [Detection note does not exist, click to create](../../ws/detection-notes/T1059.001-powershell.md)
- [Lab note does not exist, click to create](../../ws/labs/T1059.001-powershell.md)
```

If the file already exists, render:

```markdown
- [Attack note](../../ws/attack-notes/T1059.001-powershell.md)
- [Detection note](../../ws/detection-notes/T1059.001-powershell.md)
- [Lab note](../../ws/labs/T1059.001-powershell.md)
```

---

# MOCs

Generate static MOCs.

```text
kb/mitre/mocs/
├── README.md
├── tactics.md
├── techniques.md
├── tools.md
├── data-sources.md
├── data-components.md
├── detection-coverage.md
└── workspace-links.md
```

Main MOC:

```text
MITRE ATT&CK KB
├── Tactics
├── Techniques
├── Tools
├── Data Sources
├── Data Components
├── Detection Coverage
└── Workspace Links
```

---

# README Files

Create:

```text
README.md
vault/README.md
vault/ws/README.md
```

They should explain:

```text
what this project is
what is generated
what is manual
how to build
how cache works
how logs work
how to add notes
how to modify templates
what is out of scope
```

---

# Templates

Use simple placeholder templates.

Example style:

```text
{{title}}
{{mitre_id}}
{{description}}
{{tactics}}
{{tools}}
{{data_sources}}
{{workspace_links}}
{{references}}
```

Do not hardcode large markdown layouts inside Python functions.

Python should:

```text
load template
replace placeholders
write markdown
```

---

# JSON Schema Output

At the end of each build, generate:

```text
.cache/schema/enterprise-attack-schema.md
vault/kb/mitre/indexes/json-schema.md
```

Purpose:

```text
Show observed field names by STIX object type.
Help understand what fields exist.
Help debug future parser changes.
```

Example output:

```markdown
# Enterprise ATT&CK JSON Schema Summary

## attack-pattern

Fields observed:

- id
- type
- spec_version
- created
- modified
- name
- description
- kill_chain_phases
- external_references
- x_mitre_platforms
- x_mitre_detection
- x_mitre_is_subtechnique
- x_mitre_deprecated
- revoked

## relationship

Fields observed:

- id
- type
- created
- modified
- relationship_type
- source_ref
- target_ref
- description
```

---

# Build Flow

```text
START
  │
  ├── load config
  ├── setup logging
  ├── ensure folders
  ├── load or download STIX JSON
  ├── parse objects
  ├── build indexes
  ├── resolve relationships
  ├── scan ws notes
  ├── delete kb/mitre
  ├── recreate kb/mitre
  ├── render pages
  ├── render MOCs
  ├── render README files
  ├── render schema summary
  ├── write decision log if missing
  └── END
```

---

# Suggested First Milestone

Codex should build in this order:

```text
1. Folder creation
2. Cache loader
3. Logger
4. JSON parser
5. Slug/file naming helpers
6. Technique renderer
7. Tactic renderer
8. Tool renderer
9. Data source/component renderer
10. MOC renderer
11. Workspace scanner
12. Missing-note links
13. Schema output
14. README generation
```

The folder structure of kb must be replicated in ws so that these links work ![[ws/attack/tactics/TA0003-persistence-note|create note]]

page names must include the TA or mitre appropriate identifer then a - then the technique name.

