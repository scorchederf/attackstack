# Codex Build Plan: Modular Obsidian Cyber Knowledge Vault Generator

## Role and coding style

You are building this as a senior Python developer who mentors junior staff.

The project must prioritise:

* simple Python
* clear structure
* modular design
* strong safety controls
* readable code
* maintainability by junior developers
* clear documentation
* deterministic rebuilds
* offline-friendly generated vault content

Avoid clever abstractions. Prefer plain functions, dataclasses, small modules, obvious names, and direct control flow.

The generated vault will contain cybersecurity content, including offensive security examples and code snippets. The system must treat all ingested source content as untrusted text.

---

# 1. Project goal

Build a Python 3 Obsidian knowledge vault generator based on the MITRE ATT&CK framework.

The base vault should follow the same conceptual model as the existing `attackstack` project:

```text
vault/
├── kb/
└── ws/
```

Where:

* `kb/` contains generated knowledge-base pages.
* `ws/` contains user-created workspace notes.
* generated `kb` content can be safely rebuilt.
* user `ws` content must be preserved.
* `ws` directories should be created automatically.
* individual `ws` notes should not be created automatically.
* generated pages should embed or link to their matching workspace note path so users can click through and create notes manually.

The generator must support additional data sources through modules. Each module builds on top of the base MITRE knowledge base and links back to existing generated pages.

MITRE is the base ontology. Other modules enrich it.

The first real enrichment module after MITRE should be **LOLBAS**.

Future modules should include:

* Sigma
* NIST
* Information Security Manual controls
* PayloadsAllTheThings
* internal SOC manuals
* detection rules
* vendor threat reports
* Palo Alto mappings
* CrowdStrike NG-SIEM detections
* Atomic Red Team
* YARA
* Splunk detections
* purple-team procedures

Malware should be left out for now.

---

# 2. High-level architecture

Use this project layout:

```text
attackstack/
├── README.md
├── pyproject.toml
├── requirements.txt
├── requirements-dev.txt
├── config.yml
├── .gitignore
├── docs/
│   ├── index.md
│   ├── 00-overview.md
│   ├── 01-how-the-build-works.md
│   ├── 02-folder-structure.md
│   ├── 03-configuration.md
│   ├── 04-templates.md
│   ├── 05-template-overrides.md
│   ├── 06-link-resolution.md
│   ├── 07-cache-and-offline-mode.md
│   ├── 08-safety-model.md
│   ├── 09-writing-a-module.md
│   ├── 10-module-checklist.md
│   ├── 11-testing.md
│   ├── 12-troubleshooting.md
│   ├── source-attribution.md
│   └── decisions/
│       ├── 0001-use-kb-and-ws.md
│       ├── 0002-use-canonical-id-for-filenames.md
│       ├── 0003-no-dataview.md
│       ├── 0004-template-overrides.md
│       ├── 0005-offensive-content-safety.md
│       └── 0006-workspace-directories-only.md
├── src/
│   └── attackstack/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── config.py
│       ├── context.py
│       ├── logging_setup.py
│       ├── paths.py
│       ├── models.py
│       ├── markdown.py
│       ├── templates.py
│       ├── links.py
│       ├── relationships.py
│       ├── safety.py
│       ├── cache.py
│       ├── assets.py
│       ├── indexes.py
│       ├── reports.py
│       ├── workspace.py
│       ├── modules.py
│       └── modules/
│           ├── mitre/
│           │   ├── __init__.py
│           │   ├── module.py
│           │   ├── parser.py
│           │   ├── writer.py
│           │   └── manifest.py
│           └── lolbas/
│               ├── __init__.py
│               ├── module.py
│               ├── parser.py
│               ├── writer.py
│               └── manifest.py
├── templates/
│   ├── default/
│   │   ├── common/
│   │   ├── indexes/
│   │   ├── mitre/
│   │   └── lolbas/
│   └── custom/
│       ├── common/
│       ├── indexes/
│       ├── mitre/
│       └── lolbas/
├── vault/
│   ├── .gitignore
│   ├── assets/
│   ├── kb/
│   │   ├── index.md
│   │   ├── help/
│   │   ├── mitre/
│   │   └── lolbas/
│   └── ws/
│       ├── mitre/
│       └── lolbas/
├── .cache/
├── logs/
└── tests/
    ├── test_paths.py
    ├── test_slugify.py
    ├── test_templates.py
    ├── test_link_resolver.py
    ├── test_relationships.py
    ├── test_safety.py
    ├── test_workspace.py
    ├── test_config.py
    ├── modules/
    │   ├── mitre/
    │   └── lolbas/
    └── docs/
        └── test_required_docs.py
```

---

# 3. Core design principles

## 3.1 MITRE is the base ontology

MITRE ATT&CK Enterprise is the first and foundational module.

Other modules should link to MITRE pages where possible.

Example:

```text
LOLBAS Certutil.exe
→ links to MITRE T1218 System Binary Proxy Execution
→ links to MITRE T1105 Ingress Tool Transfer
```

## 3.2 Modules enrich the base vault

Each module should:

1. fetch or load source data
2. cache source data
3. parse source data into internal Python objects
4. create canonical IDs
5. resolve links to existing KB objects
6. register relationships
7. write pages from templates
8. write index/MOC pages
9. write reports and logs

## 3.3 Do not use Dataview

The vault must use **pure Markdown and wikilinks only**.

Do not depend on:

```text
Dataview
DataviewJS
Templater
Obsidian Bases
custom Obsidian plugins
```

All indexes, MOCs, backlinks, relationship maps, and navigation pages must be generated during the build.

## 3.4 Use templates, but no Jinja

Templates must be plain Markdown files.

Use simple placeholders such as:

```text
{title}
{summary}
{workspace_embed}
{related_wikilinks}
```

Do not use Jinja.

Do not execute template code.

Use a safe Python formatter such as `str.format_map()` with a controlled dictionary.

Missing required template variables must fail the build.

Allow template overrides.

---

# 4. Folder model: `kb` and `ws`

## 4.1 `kb`

`vault/kb/` contains generated knowledge-base pages.

These pages are disposable and may be rebuilt.

Generated files must contain:

```yaml
generated: true
generated_by: "attackstack"
```

Also add a hidden generated marker near the top of the Markdown body:

```markdown
<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->
```

The generator may only delete or overwrite generated files that contain this marker.

If a file in a generated `kb` folder does not contain the generated marker, the build must fail rather than deleting it.

## 4.2 `ws`

`vault/ws/` contains user workspace notes.

These notes must never be deleted or overwritten by the generator.

When a module is enabled, create the matching `ws` directory structure.

Do not create individual workspace note files by default.

Use `.gitkeep` files in empty `ws` directories so the directory structure can be committed to Git.

Example:

```text
vault/ws/lolbas/binaries/.gitkeep
vault/ws/lolbas/scripts/.gitkeep
vault/ws/lolbas/libraries/.gitkeep
```

Generated KB pages should include an embedded workspace note reference.

Example:

```markdown
## Workspace Notes

![[ws/lolbas/binaries/lolbas-binary-certutil-exe]]
```

If the note does not exist, Obsidian should allow the user to click and create it.

Do not auto-create empty workspace notes unless an explicit future flag is added:

```bash
python -m attackstack build --create-empty-ws-notes
```

This flag should not be implemented unless requested. The default is directories only.

---

# 5. Canonical IDs and filenames

Every object must have a stable `canonical_id`.

Filenames are derived from `canonical_id`.

Titles are display labels only and must not control object identity.

## 5.1 Canonical ID format

Use:

```text
<module>:<object_type>:<stable_source_id>
```

Examples:

```text
mitre:technique:T1059
mitre:subtechnique:T1059.001
mitre:tactic:TA0002
mitre:mitigation:M1047
mitre:tool:S0002
lolbas:binary:certutil.exe
lolbas:script:some-script
sigma:rule:proc_creation_win_certutil_download
nist:csf:PR.AA-01
manual:ism:1234
payloadsallthethings:page:windows-privilege-escalation
```

## 5.2 Filename rules

Filenames must be deterministic.

Convert canonical IDs into lowercase slugs.

Add a short title slug when useful, but keep filenames stable.

Recommended examples:

```text
mitre-technique-t1059-command-and-scripting-interpreter.md
mitre-subtechnique-t1059-001-powershell.md
lolbas-binary-certutil-exe.md
sigma-rule-proc-creation-win-certutil-download.md
nist-csf-pr-aa-01.md
```

Max filename length:

```text
120 characters before .md
```

Use safe filename characters only.

Block:

```text
/
\
..
~
absolute paths
control characters
```

All generated paths must remain inside the configured vault directory.

---

# 6. Metadata schema

Every generated page must include a strict common YAML front matter block.

Metadata is for provenance, auditability, future tooling, and consistency.

It is not for Dataview.

Navigation must be generated as Markdown and wikilinks.

## 6.1 Required common metadata

Every generated page must include:

```yaml
title:
canonical_id:
object_type:
module:
kb_path:
ws_path:
generated:
generated_at:
generated_by:
generator_version:
source_name:
source_url:
source_version:
source_retrieved_at:
source_sha256:
tags:
aliases:
content_safety:
contains_code:
contains_offensive_content:
execution_allowed:
html_sanitized:
external_images_cached:
unsafe_content_removed:
unsafe_content_notes:
related_mitre_ids:
related_canonical_ids:
related_pages:
relationships:
```

## 6.2 Common metadata example

```yaml
---
title: "Command and Scripting Interpreter"
canonical_id: "mitre:technique:T1059"
object_type: "technique"
module: "mitre"
kb_path: "kb/mitre/techniques/mitre-technique-t1059-command-and-scripting-interpreter.md"
ws_path: "ws/mitre/techniques/mitre-technique-t1059-command-and-scripting-interpreter.md"
generated: true
generated_at: "2026-05-03T16:00:00+10:00"
generated_by: "attackstack"
generator_version: "0.1.0"
source_name: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
source_version: "19.0"
source_retrieved_at: "2026-05-03T16:00:00+10:00"
source_sha256: "..."
tags:
  - attackstack
  - kb
  - mitre
  - technique
aliases:
  - "T1059"
  - "Command and Scripting Interpreter"
content_safety: "documentation_only"
contains_code: false
contains_offensive_content: false
execution_allowed: false
html_sanitized: true
external_images_cached: false
unsafe_content_removed: false
unsafe_content_notes: []
related_mitre_ids:
  - "T1059"
related_canonical_ids:
  - "mitre:technique:T1059"
related_pages: []
relationships: []
---
```

## 6.3 Security metadata

Every page must explicitly record safety handling:

```yaml
content_safety: "documentation_only"
contains_code: true
contains_offensive_content: true
execution_allowed: false
html_sanitized: true
external_images_cached: true
unsafe_content_removed: false
unsafe_content_notes:
  - "Removed script tag from source HTML"
  - "Copied external image to local vault asset path"
```

Do not use vague fields like:

```yaml
safe: true
```

Use precise metadata.

## 6.4 MITRE-specific metadata

MITRE fields must be prefixed with `mitre_`.

Example:

```yaml
mitre_id: "T1059"
mitre_stix_id: "attack-pattern--..."
mitre_type: "attack-pattern"
mitre_domain: "enterprise-attack"
mitre_version: "2.7"
mitre_created: "2017-05-31T21:30:48.728Z"
mitre_modified: "2025-04-15T19:59:00.000Z"
mitre_revoked: false
mitre_deprecated: false
mitre_platforms:
  - "Windows"
  - "Linux"
  - "macOS"
mitre_tactics:
  - "Execution"
mitre_tactic_ids:
  - "TA0002"
mitre_data_sources:
  - "Command"
  - "Process"
mitre_data_components:
  - "Command Execution"
  - "Process Creation"
mitre_mitigations:
  - "M1049"
  - "M1038"
```

Do not put full MITRE descriptions in YAML. Long prose belongs in the Markdown body.

## 6.5 LOLBAS-specific metadata

LOLBAS fields must be prefixed with `lolbas_`.

Example:

```yaml
lolbas_name: "Certutil.exe"
lolbas_filename: "Certutil.exe"
lolbas_category: "Binaries"
lolbas_paths:
  - "C:\\Windows\\System32\\certutil.exe"
  - "C:\\Windows\\SysWOW64\\certutil.exe"
lolbas_commands_available: true
lolbas_functions:
  - "Download"
  - "Encode"
  - "Decode"
lolbas_acknowledgements:
  - "Researcher name if present"
lolbas_resources:
  - "https://lolbas-project.github.io/lolbas/Binaries/Certutil/"
```

## 6.6 Future module metadata prefixes

Use module-specific prefixes:

```text
mitre_*
lolbas_*
sigma_*
nist_*
manual_*
payloadsallthethings_*
atomic_*
yara_*
splunk_*
crowdstrike_*
paloalto_*
```

Common fields should not be prefixed.

Module-specific fields must be prefixed.

---

# 7. Relationships and backlinks

Relationships must be explicit.

Do not infer relationships only from body links.

Relationships must be stored in:

```text
.cache/indexes/relationships.json
```

And rendered into:

* page YAML
* page body sections
* generated index/MOC pages
* backlink sections

## 7.1 Relationship object

Use a simple structure:

```json
{
  "source_id": "lolbas:binary:certutil.exe",
  "source_label": "Certutil.exe",
  "type": "implements",
  "target_id": "mitre:technique:T1218",
  "target_label": "System Binary Proxy Execution"
}
```

## 7.2 Controlled relationship types

Use this initial vocabulary:

```text
uses
implements
detects
mitigates
references
related_to
subtechnique_of
parent_of
maps_to
derived_from
observed_in
```

Do not allow arbitrary relationship type strings unless explicitly added to the controlled vocabulary.

## 7.3 Backlinks

Enrichment modules may create backlinks into MITRE pages.

However, modules should not directly edit each other’s files.

Instead:

1. modules register relationships
2. central relationship index stores them
3. page writers render relationships when generating pages

Example MITRE technique section:

```markdown
## Related LOLBAS Entries

- [[kb/lolbas/binaries/lolbas-binary-certutil-exe|Certutil.exe]] — LOLBAS binary that can be used for download, encode, decode, and proxy execution behaviours.
```

Every generated backlink index entry must include a short human-readable description.

---

# 8. Link resolver

The link resolver is a core component.

It must resolve:

```text
MITRE URL -> local page
MITRE ID -> local page
STIX ID -> local page
canonical_id -> local page
source URL -> local page
title/name -> local page only if deterministic
```

Support MITRE URL forms:

```text
https://attack.mitre.org/techniques/T1059/
https://attack.mitre.org/techniques/T1059/001/
https://attack.mitre.org/tactics/TA0002/
https://attack.mitre.org/mitigations/M1047/
https://attack.mitre.org/software/S0002/
```

Support IDs:

```text
T1059
T1059.001
TA0002
M1047
S0002
attack-pattern--...
```

## 8.1 Fuzzy matching

Do not use fuzzy matching in v1.

Decisions:

* fuzzy name matching: no
* unresolved links: log yes
* unresolved links: keep external only if not MITRE
* unresolved MITRE links: fail build
* unresolved link report: yes

## 8.2 Link reports

Generate:

```text
logs/unresolved-links.md
logs/unresolved-links.json
```

Unresolved MITRE links must fail the build.

---

# 9. Templates

## 9.1 Template engine

Use simple Markdown templates.

No Jinja.

No executable templates.

No Python code inside templates.

Use simple placeholders.

Example:

```markdown
> [!info] Summary
> {summary}

## Workspace Notes

{workspace_embed}

## Related MITRE Techniques

{related_mitre_wikilinks}

## References

{references}
```

## 9.2 Template override support

Allow template overrides.

Use this structure:

```text
templates/
├── default/
│   ├── common/
│   ├── indexes/
│   ├── mitre/
│   └── lolbas/
└── custom/
    ├── common/
    ├── indexes/
    ├── mitre/
    └── lolbas/
```

Template resolution order:

```text
1. templates/custom/<module>/<template>.md
2. templates/custom/common/<template>.md
3. templates/default/<module>/<template>.md
4. templates/default/common/<template>.md
```

If a custom template exists, use it.

If no custom template exists, use the default.

Missing required placeholders must fail the build.

Unknown extra data in the rendering context may be ignored.

## 9.3 YAML generation

YAML front matter must be generated by Python, not by templates.

Templates control body content only.

This keeps metadata consistent across modules.

## 9.4 Page title rule

Generated content pages must not repeat the page title as a top-level heading.

Obsidian already displays the note title.

Do not start every generated page with:

```markdown
# Page Title
```

Instead, start with useful content:

```markdown
> [!info] Summary
> ...

## Workspace Notes

![[ws/...]]
```

Index/MOC pages may have headings where useful, but avoid pointless duplication.

## 9.5 Index description rule

Every generated index/MOC must include a short description beside each child page link.

Avoid:

```markdown
- [[kb/mitre/techniques/mitre-technique-t1059-command-and-scripting-interpreter|T1059 - Command and Scripting Interpreter]]
```

Prefer:

```markdown
- [[kb/mitre/techniques/mitre-technique-t1059-command-and-scripting-interpreter|T1059 - Command and Scripting Interpreter]] — Abuse of command-line interfaces and scripting engines to execute commands.
```

Every child page index entry needs a short description.

---

# 10. Indexes and MOCs

Because the vault must not depend on Dataview, generate all indexes explicitly.

Create root and module index pages.

Example:

```text
vault/kb/index.md
vault/kb/all-pages.md
vault/kb/all-modules.md
vault/kb/relationship-map.md
vault/kb/help/index.md
vault/kb/mitre/index.md
vault/kb/mitre/tactics/index.md
vault/kb/mitre/techniques/index.md
vault/kb/mitre/tools/index.md
vault/kb/mitre/mitigations/index.md
vault/kb/mitre/data-sources/index.md
vault/kb/lolbas/index.md
vault/kb/lolbas/binaries/index.md
vault/kb/lolbas/scripts/index.md
vault/kb/lolbas/libraries/index.md
```

Each index should:

* use pure Markdown
* use wikilinks
* include a short description for each child page
* include links to parent indexes
* avoid Dataview
* avoid plugin syntax

Example:

```markdown
## Techniques

- [[kb/mitre/techniques/mitre-technique-t1059-command-and-scripting-interpreter|T1059 - Command and Scripting Interpreter]] — Abuse of command-line interfaces and scripting engines to execute commands.
- [[kb/mitre/techniques/mitre-technique-t1003-os-credential-dumping|T1003 - OS Credential Dumping]] — Techniques for obtaining credentials from operating system stores and memory.
```

---

# 11. Security model

The generator will ingest content that may contain offensive security examples.

Security is paramount.

The generator must treat all source data as hostile.

## 11.1 Hard rules

The generator must never:

* execute ingested code snippets
* run commands from source data
* eval content
* import modules from ingested content
* run shell commands found in content
* install dependencies from source content
* follow arbitrary URLs found inside source content
* preserve active script tags
* render unsafe HTML as active content
* write files outside the vault/cache/log folders
* delete user workspace notes
* delete unmarked files
* log full offensive snippets by default

## 11.2 Offensive snippets

Offensive code snippets are included by default.

They must be included only as inert fenced Markdown code blocks.

They must never be executed.

There must be a config option to disable them:

```yaml
safety:
  include_code_snippets: true
```

CLI override:

```bash
python -m attackstack build --no-code-snippets
```

## 11.3 HTML handling

HTML should be preserved only as safe fallback.

Unsafe active HTML must be stripped and reported.

Examples of unsafe content:

```text
<script>
<iframe>
<object>
<embed>
event handlers such as onclick=
javascript: URLs
remote script references
```

Decision:

* preserve safe inert HTML where possible
* strip unsafe HTML
* report stripped HTML
* safety failures should fail the build where configured
* default should be strict enough for security-sensitive use

Recommended config:

```yaml
safety:
  strip_unsafe_html: true
  fail_on_unsafe_html: true
  preserve_safe_html_fallback: true
```

## 11.4 Logs and redaction

Do not log raw offensive snippets.

Log:

* object ID
* source file
* source URL
* hash
* type of issue
* sanitized summary

If dangerous-looking commands are redacted, redact them in logs only. Do not redact generated documentation unless code snippets are disabled.

## 11.5 Source URL allowlist

Downloads must only occur from trusted configured URLs/domains.

Only HTTPS.

No implicit downloads from URLs discovered inside source data.

If redirects occur, final URL must still be allowlisted.

Example:

```yaml
downloads:
  allowed_domains:
    - raw.githubusercontent.com
    - github.com
    - attack.mitre.org
    - lolbas-project.github.io
```

## 11.6 External images

External images must be copied locally and referenced from the vault.

Do not hotlink external images in generated vault pages.

Recommended structure:

```text
vault/assets/<module>/images/
.cache/assets/<module>/
```

Example:

```text
vault/assets/lolbas/images/certutil-example.png
```

Reference using Obsidian wikilink syntax:

```markdown
![[assets/lolbas/images/certutil-example.png]]
```

Record in metadata:

```yaml
external_images_cached: true
```

---

# 12. Cache model

Cache all source data.

Use:

```text
.cache/
├── mitre/
│   ├── enterprise-attack.json
│   ├── checksums.json
│   └── source-metadata.json
├── lolbas/
│   ├── source/
│   ├── checksums.json
│   └── source-metadata.json
├── assets/
│   └── ...
└── indexes/
    ├── object_index.json
    ├── link_index.json
    ├── relationships.json
    └── last-build-manifest.json
```

Decisions:

* cached files should not be committed to Git
* build should be offline-capable
* downloads require allowlisted trusted URLs
* support `--force-download`
* support `--no-download`
* write SHA256 checksums
* cache latest only
* cache respectfully

Respectful caching means:

* do not redownload if cache is present unless requested
* avoid repeated unnecessary requests
* store retrieval timestamp
* store source URL
* store source SHA256

---

# 13. Reports and logs

Reports must go to `logs/`, not into the vault.

Write both Markdown and JSON where useful.

Required reports:

```text
logs/build-report.md
logs/build-report.json
logs/unresolved-links.md
logs/unresolved-links.json
logs/source-provenance.md
logs/source-provenance.json
logs/metadata-schema.generated.md
logs/metadata-schema.generated.json
logs/relationship-summary.md
logs/relationship-summary.json
logs/security-report.md
logs/security-report.json
logs/moved-pages.md
logs/revoked-and-deprecated.md
logs/last-build-manifest.json
```

Reports should include:

* build started timestamp
* build completed timestamp
* enabled modules
* source versions
* source hashes
* pages generated
* indexes generated
* workspace directories created
* `.gitkeep` files created
* external images cached
* unsafe HTML stripped
* unresolved links
* unresolved MITRE links
* warnings
* errors
* failed safety checks

Warnings should be counted and summarized.

Failed safety checks should fail the build where configured.

Unresolved MITRE links must fail the build.

---

# 14. CLI design

Use `argparse`.

Commands:

```bash
python -m attackstack build
python -m attackstack validate
python -m attackstack clean
python -m attackstack list-modules
python -m attackstack show-config
```

## 14.1 `build`

Generates the vault.

Useful flags:

```bash
python -m attackstack build --verbose
python -m attackstack build --module mitre
python -m attackstack build --module mitre --module lolbas
python -m attackstack build --no-download
python -m attackstack build --force-download
python -m attackstack build --clean
python -m attackstack build --config config.yml
python -m attackstack build --no-code-snippets
python -m attackstack build --dry-run
```

## 14.2 `validate`

Checks without writing generated content.

Validate:

* config
* paths
* templates
* required docs
* cache availability
* source availability
* metadata schema
* link resolver
* unsafe HTML
* unresolved MITRE links
* module manifests

## 14.3 `clean`

Deletes only safe generated content.

Rules:

* delete generated `kb` files only if marker exists
* never delete `ws`
* never delete unmarked files
* fail on suspicious files

## 14.4 `list-modules`

Shows:

```text
module name
display name
enabled status
dependencies
source
object types
contains offensive content
```

## 14.5 `show-config`

Prints the effective config after:

1. defaults
2. config file
3. CLI overrides

---

# 15. Configuration

Use YAML config plus CLI overrides.

`config.yml` should be optional because the program should have sensible defaults.

Example:

```yaml
project:
  name: attackstack
  generator_version: "0.1.0"

paths:
  vault: vault
  kb: vault/kb
  ws: vault/ws
  assets: vault/assets
  cache: .cache
  logs: logs
  templates: templates

build:
  clean_generated: true
  preserve_workspace: true
  write_reports: true
  dry_run: false
  fail_on_warning: false

workspace:
  create_directories: true
  create_gitkeep: true
  create_empty_notes: false

templates:
  allow_overrides: true
  fail_on_missing_placeholders: true

downloads:
  allow_downloads: true
  no_download: false
  force_download: false
  allowed_domains:
    - raw.githubusercontent.com
    - github.com
    - attack.mitre.org
    - lolbas-project.github.io

safety:
  include_code_snippets: true
  strip_unsafe_html: true
  fail_on_unsafe_html: true
  preserve_safe_html_fallback: true
  cache_external_images: true
  fail_on_unresolved_mitre_links: true
  redact_snippets_in_logs: true

limits:
  max_source_file_mb: 50
  max_download_mb: 25
  max_markdown_page_kb: 500
  max_image_mb: 10
  max_filename_length: 120

modules:
  mitre:
    enabled: true
    order: 10
    source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
    domain: enterprise-attack
  lolbas:
    enabled: true
    order: 20
    requires:
      - mitre
    source_url: "https://github.com/LOLBAS-Project/LOLBAS"
```

Module order should be configurable.

MITRE must run first.

If a module depends on MITRE and MITRE is disabled, fail validation.

---

# 16. Module manifests

Each module should define a simple manifest.

This can be Python data in `manifest.py`.

Example:

```python
MODULE_MANIFEST = {
    "name": "lolbas",
    "display_name": "LOLBAS",
    "description": "Living Off The Land Binaries, Scripts and Libraries.",
    "enabled_by_default": True,
    "requires": ["mitre"],
    "object_types": ["binary", "script", "library"],
    "creates_workspace_dirs": True,
    "creates_backlinks": True,
    "contains_offensive_content": True,
    "default_templates": ["page.md", "index.md"],
}
```

Use manifests for:

* `list-modules`
* docs
* validation
* module ordering
* report generation

---

# 17. Module lifecycle

Use a fixed module lifecycle.

Do not allow modules to invent their own build order.

Lifecycle:

```text
1. prepare
2. fetch
3. parse
4. index
5. resolve
6. write
7. report
```

For junior-friendly code, each module can expose simple functions or a simple class.

Avoid dynamic plugin loading in v1.

Use a fixed registry:

```python
AVAILABLE_MODULES = {
    "mitre": MitreModule,
    "lolbas": LolbasModule,
}
```

Do not load arbitrary Python modules from the filesystem.

---

# 18. Data models

Use dataclasses.

Keep them simple.

Suggested models:

```python
@dataclass
class KnowledgeObject:
    title: str
    canonical_id: str
    object_type: str
    module: str
    description: str
    kb_path: Path
    ws_path: Path
    source_name: str
    source_url: str
    source_version: str
    source_sha256: str
    aliases: list[str]
    tags: list[str]
    related_mitre_ids: list[str]
    related_canonical_ids: list[str]
    related_pages: list[str]
    relationships: list["Relationship"]
    metadata: dict[str, Any]
    body: dict[str, Any]
    contains_code: bool = False
    contains_offensive_content: bool = False
```

```python
@dataclass
class Relationship:
    source_id: str
    source_label: str
    relationship_type: str
    target_id: str
    target_label: str
    description: str = ""
```

```python
@dataclass
class SourceRecord:
    name: str
    url: str
    local_path: Path
    version: str
    retrieved_at: str
    sha256: str
```

```python
@dataclass
class BuildContext:
    config: Config
    paths: ProjectPaths
    logger: logging.Logger
    object_index: ObjectIndex
    link_resolver: LinkResolver
    relationships: RelationshipIndex
    reports: ReportCollector
```

---

# 19. MITRE module

## 19.1 Source

Use MITRE ATT&CK Enterprise STIX JSON.

Default source:

```text
https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json
```

Cache to:

```text
.cache/mitre/enterprise-attack.json
```

## 19.2 Required MITRE page types

Generate pages for:

```text
tactics
techniques
subtechniques
mitigations
tools
data sources
data components
groups if feasible
software excluding malware
```

Malware should be excluded for now.

Software handling:

* include tools
* exclude malware
* if type is ambiguous, log and skip or classify safely

## 19.3 MITRE folders

Recommended:

```text
vault/kb/mitre/
├── index.md
├── tactics/
├── techniques/
├── mitigations/
├── tools/
├── data-sources/
├── data-components/
└── indexes/
```

Workspace:

```text
vault/ws/mitre/
├── tactics/
├── techniques/
├── mitigations/
├── tools/
├── data-sources/
├── data-components/
└── indexes/
```

## 19.4 MITRE index pages

Generate:

```text
vault/kb/mitre/index.md
vault/kb/mitre/tactics/index.md
vault/kb/mitre/techniques/index.md
vault/kb/mitre/mitigations/index.md
vault/kb/mitre/tools/index.md
vault/kb/mitre/data-sources/index.md
vault/kb/mitre/data-components/index.md
```

Every index link must include a short description.

## 19.5 Revoked and deprecated MITRE objects

Do not silently delete revoked or deprecated MITRE pages.

Keep them, but mark them clearly.

Add metadata:

```yaml
mitre_revoked: true
mitre_deprecated: false
```

Render a warning in the page body.

Generate:

```text
logs/revoked-and-deprecated.md
```

---

# 20. LOLBAS module

LOLBAS is the first enrichment module.

It depends on MITRE.

It should:

* ingest trusted LOLBAS source data
* cache it
* parse binaries/scripts/libraries
* generate pages under `vault/kb/lolbas/`
* generate workspace directories under `vault/ws/lolbas/`
* link to MITRE techniques where mappings exist
* register backlinks from MITRE techniques to LOLBAS pages
* include offensive command examples by default as inert fenced code blocks
* allow snippets to be disabled by config/CLI
* cache external images locally if any exist
* write source provenance

Recommended folders:

```text
vault/kb/lolbas/
├── index.md
├── binaries/
├── scripts/
├── libraries/
└── indexes/
```

Workspace:

```text
vault/ws/lolbas/
├── binaries/
├── scripts/
├── libraries/
└── indexes/
```

Example LOLBAS page should include:

````markdown
> [!info] Summary
> Short description of the binary/script/library.

## Workspace Notes

![[ws/lolbas/binaries/lolbas-binary-certutil-exe]]

## Functions

- Download
- Encode
- Decode

## Paths

```text
C:\Windows\System32\certutil.exe
C:\Windows\SysWOW64\certutil.exe
````

## Commands

```cmd
certutil.exe ...
```

## Related MITRE Techniques

* [[kb/mitre/techniques/mitre-technique-t1218-system-binary-proxy-execution|T1218 - System Binary Proxy Execution]] — Abuse of signed binaries to proxy execution.

````

Do not execute commands.

Do not log full commands unless safe and configured.

---

# 21. Generated documentation

Documentation is first-class.

The project must include developer documentation under:

```text
docs/
````

And user-facing vault documentation under:

```text
vault/kb/help/
```

Documentation must be clear and simple.

Avoid dense architecture essays.

Explain:

* how the process works
* how the folder structure works
* how `kb` and `ws` work
* how templates work
* how template overrides work
* how links are resolved
* how caching works
* how safety controls work
* how to build the vault
* how to add a new source
* how to write a new module
* how to test a module
* how to troubleshoot failed builds

## 21.1 Documentation style

Every documentation page should follow this pattern:

```markdown
# Clear Page Title

## What this is

Plain-English explanation.

## Why it exists

Short explanation.

## How it works

Step-by-step explanation.

## Example

Small concrete example.

## Common mistakes

Short list of things to avoid.

## Related pages

- [[some-related-page]]
```

## 21.2 Required project docs

Create:

```text
docs/index.md
docs/00-overview.md
docs/01-how-the-build-works.md
docs/02-folder-structure.md
docs/03-configuration.md
docs/04-templates.md
docs/05-template-overrides.md
docs/06-link-resolution.md
docs/07-cache-and-offline-mode.md
docs/08-safety-model.md
docs/09-writing-a-module.md
docs/10-module-checklist.md
docs/11-testing.md
docs/12-troubleshooting.md
docs/source-attribution.md
```

## 21.3 Required vault help docs

Create:

```text
vault/kb/help/index.md
vault/kb/help/how-to-use-this-vault.md
vault/kb/help/how-kb-and-ws-work.md
vault/kb/help/how-links-work.md
vault/kb/help/how-workspace-notes-work.md
vault/kb/help/how-to-read-generated-pages.md
vault/kb/help/safety-notes.md
```

These are generated or maintained as part of the project.

Do not require Dataview.

All help index pages must use explicit wikilinks with descriptions.

## 21.4 New module documentation

`docs/09-writing-a-module.md` must explain that each module:

1. fetches or loads source data
2. caches the source data
3. parses source data into normal Python objects
4. resolves links to existing KB pages
5. registers relationships
6. writes Markdown pages from templates
7. writes indexes/MOCs
8. reports warnings and errors

Use LOLBAS as the concrete example.

## 21.5 New module checklist

Create `docs/10-module-checklist.md`.

Include:

```markdown
# New Module Checklist

## Required files

- [ ] `src/attackstack/modules/<module_name>/module.py`
- [ ] `src/attackstack/modules/<module_name>/parser.py`
- [ ] `src/attackstack/modules/<module_name>/writer.py`
- [ ] `src/attackstack/modules/<module_name>/manifest.py`
- [ ] `templates/default/<module_name>/page.md`
- [ ] `templates/default/<module_name>/index.md`
- [ ] `tests/modules/<module_name>/test_parser.py`
- [ ] `tests/modules/<module_name>/test_writer.py`

## Required metadata

- [ ] `canonical_id`
- [ ] `title`
- [ ] `module`
- [ ] `object_type`
- [ ] `source_name`
- [ ] `source_url`
- [ ] `source_sha256`
- [ ] `related_mitre_ids`
- [ ] `relationships`

## Required safety checks

- [ ] No source content is executed
- [ ] Paths are sanitized
- [ ] HTML is stripped or safely preserved
- [ ] External images are cached locally
- [ ] Offensive snippets are fenced as inert Markdown
- [ ] All unresolved MITRE links fail the build
```

## 21.6 Documentation tests

Tests must fail if required docs are missing.

Tests should check required headings exist.

---

# 22. Git handling

## 22.1 Project `.gitignore`

Create a project root `.gitignore`:

```gitignore
# Python
__pycache__/
*.py[cod]
*.pyo
*.pyd
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
htmlcov/
.tox/
.venv/
venv/
env/

# Build and cache output
.cache/
logs/
dist/
build/
*.egg-info/

# OS/editor noise
.DS_Store
Thumbs.db
.vscode/
.idea/

# Local config overrides
config.local.yml
config.local.yaml
.env
```

Do not ignore `vault/kb/` by default.

The generated KB should be commit-friendly so the repo can be browsed as a knowledge base.

Ignore `.cache/` and `logs/`.

## 22.2 Vault `.gitignore`

Create `vault/.gitignore`:

```gitignore
# Obsidian workspace state
.obsidian/workspace.json
.obsidian/workspace-mobile.json
.obsidian/app.json
.obsidian/appearance.json
.obsidian/hotkeys.json

# Obsidian cache/plugin state
.obsidian/cache/
.obsidian/plugins/*/data.json

# System files
.DS_Store
Thumbs.db
```

Do not ignore all of `.obsidian/` because users may want to commit themes, snippets, and useful settings.

## 22.3 `.gitkeep`

Use `.gitkeep` in empty generated workspace directories when configured.

Default:

```yaml
workspace:
  create_gitkeep: true
```

---

# 23. Local assets

Use a central vault asset folder.

```text
vault/assets/<module>/
```

Examples:

```text
vault/assets/lolbas/images/
vault/assets/mitre/images/
vault/assets/manuals/files/
```

Cache originals under:

```text
.cache/assets/<module>/
```

Only cleaned and vault-safe assets go into:

```text
vault/assets/
```

All generated Markdown should reference local assets.

No external hotlinked images.

---

# 24. Build safety and deletion rules

Before rebuilding generated content:

1. scan generated `kb` folders
2. only delete files with generated marker
3. never delete `ws`
4. never delete `vault/assets` unless explicitly safe and tracked
5. fail if unmarked files are found in generated folders
6. write `logs/last-build-manifest.json`

Generated marker must be present in all generated files.

Example marker:

```markdown
<!-- GENERATED BY ATTACKSTACK. DO NOT EDIT THIS FILE DIRECTLY. USE ws/ NOTES INSTEAD. -->
```

---

# 25. Build manifest

Write:

```text
logs/last-build-manifest.json
```

Include:

```json
{
  "build_started_at": "",
  "build_finished_at": "",
  "generated_files": [],
  "generated_dirs": [],
  "workspace_dirs": [],
  "gitkeep_files": [],
  "source_hashes": {},
  "modules": [],
  "warnings": [],
  "errors": []
}
```

This supports auditability.

---

# 26. Testing requirements

Use `pytest`.

Use `ruff`.

Mypy may be optional. Do not make strict type checking a blocker in v1.

Minimum tests:

```text
tests/
├── test_paths.py
├── test_slugify.py
├── test_templates.py
├── test_link_resolver.py
├── test_relationships.py
├── test_safety.py
├── test_workspace.py
├── test_config.py
├── modules/
│   ├── mitre/
│   └── lolbas/
└── docs/
    └── test_required_docs.py
```

Required test cases:

* path traversal is blocked
* absolute paths are blocked
* filenames are sanitized
* canonical IDs generate stable filenames
* generated files contain generated marker
* unmarked files are not deleted
* workspace directories are created
* workspace notes are not auto-created
* `.gitkeep` is added where configured
* missing template placeholder fails
* custom templates override default templates
* no Jinja syntax is evaluated
* unresolved MITRE link fails
* unresolved non-MITRE external link is logged
* unsafe HTML is stripped and reported
* external image is copied locally
* offensive snippets are fenced as inert Markdown
* code snippets can be disabled
* index entries include short descriptions
* generated content pages do not repeat title as top heading
* required docs exist
* required docs contain expected headings
* module dependency validation works
* MITRE runs before LOLBAS
* module failure fails whole build

---

# 27. Python implementation standards

Use Python 3 best practices.

Prefer:

```text
pathlib
dataclasses
argparse
logging
json
yaml
hashlib
datetime
typing
requests only if needed
```

Keep dependencies minimal.

Use clear code comments.

Use docstrings where they help junior developers.

Avoid:

```text
lambdas
metaprogramming
dynamic imports
eval
exec
shell=True
complex inheritance
plugin magic
global mutable state
large functions
```

Functions should be short and named clearly.

Example style:

```python
def write_text_file(path: Path, content: str) -> None:
    """Write a text file after creating its parent directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
```

---

# 28. Build stages

Do not attempt one giant uncontrolled implementation.

Implement in stages.

## Stage 1: Project skeleton

Create:

* package layout
* CLI shell
* config loader
* logging setup
* paths helper
* `.gitignore`
* base docs
* basic tests

Commands should exist:

```bash
python -m attackstack show-config
python -m attackstack list-modules
```

## Stage 2: Safety, paths, templates

Implement:

* safe path handling
* slugify
* canonical ID to filename
* generated marker checks
* template loader
* template override resolution
* missing placeholder failure
* no Jinja execution
* safety sanitizer
* HTML stripping/reporting
* tests

## Stage 3: Cache and reports

Implement:

* source cache
* SHA256 checksums
* source metadata
* report collector
* Markdown and JSON report output
* build manifest
* logs

## Stage 4: Object index and link resolver

Implement:

* `KnowledgeObject`
* `Relationship`
* object index
* link index
* MITRE ID resolver
* canonical ID resolver
* URL resolver
* unresolved link tracking
* unresolved MITRE failure

## Stage 5: Workspace handling

Implement:

* automatic `ws` directory creation
* `.gitkeep`
* workspace embed generation
* no automatic workspace note creation
* tests

## Stage 6: MITRE module

Implement:

* MITRE source download/cache
* MITRE STIX parser
* tactics
* techniques
* subtechniques
* mitigations
* tools excluding malware
* data sources
* data components
* MITRE page writer
* MITRE indexes
* revoked/deprecated report
* MITRE link index

## Stage 7: LOLBAS module

Implement:

* LOLBAS source cache
* LOLBAS parser
* binaries/scripts/libraries pages
* LOLBAS indexes
* MITRE relationship mapping
* backlinks into MITRE pages through central relationship index
* offensive command snippets as fenced Markdown
* snippet disable option
* image caching if required

## Stage 8: Full build and validation

Implement:

* `build`
* `validate`
* `clean`
* `list-modules`
* `show-config`
* reports
* docs validation
* end-to-end tests

## Stage 9: Documentation polish

Ensure docs explain:

* what the project does
* how to build
* how to configure
* how `kb` and `ws` work
* how to write a module
* how template overrides work
* how safety controls work
* how caching works
* how to troubleshoot

---

# 29. Acceptance criteria

The build is acceptable when all of the following are true.

## 29.1 Functional acceptance

* `python -m attackstack build` creates a vault.
* `python -m attackstack validate` validates without writing generated content.
* `python -m attackstack clean` removes only safe generated files.
* `python -m attackstack list-modules` lists MITRE and LOLBAS.
* `python -m attackstack show-config` prints effective config.
* MITRE KB pages are generated.
* LOLBAS KB pages are generated.
* LOLBAS pages link to MITRE pages.
* MITRE pages include generated backlinks to LOLBAS where relationships exist.
* All navigation works through pure Markdown and wikilinks.
* No Dataview is required.
* No generated content page repeats its title as a top-level heading.
* Indexes include short descriptions beside child page links.

## 29.2 Safety acceptance

* Source content is never executed.
* Offensive snippets are fenced as inert Markdown.
* Code snippets can be disabled.
* Unsafe HTML is stripped and reported.
* External images are copied locally.
* Downloads are allowlisted.
* Path traversal is blocked.
* Generated files cannot escape the vault.
* Unmarked files are not deleted.
* `ws` notes are never deleted or overwritten.
* Unresolved MITRE links fail the build.
* Logs do not contain raw offensive snippets by default.

## 29.3 Documentation acceptance

* README exists and is clear.
* `docs/` explains the project and developer workflow.
* `vault/kb/help/` explains the vault to Obsidian users.
* Module-writing docs are present.
* Template override docs are present.
* Safety model docs are present.
* Required documentation tests pass.

## 29.4 Test acceptance

* `pytest` passes.
* `ruff` passes.
* Key safety tests exist.
* Key template tests exist.
* Key workspace tests exist.
* Key link resolver tests exist.
* Key documentation tests exist.

---

# 30. Important implementation reminders

Keep the code simple.

Do not over-engineer plugin loading.

Do not add Dataview.

Do not use Jinja.

Do not execute ingested content.

Do not hide unresolved MITRE links.

Do not generate thousands of empty workspace notes.

Do not delete user content.

Do not assume titles are stable.

Do not hotlink external images.

Do not bury important behavior in undocumented magic.

Document everything clearly enough that a junior developer can add a new module by following the docs.

---

# 31. Recommended first implementation target

Start with a minimal but real working path:

```text
MITRE source → cache → parse → object index → write MITRE pages → write indexes → create ws dirs → write reports
```

Then add LOLBAS:

```text
LOLBAS source → cache → parse → map to MITRE → write LOLBAS pages → register backlinks → regenerate MITRE backlinks → write reports
```

Do not start by building every future module.

Build the architecture so future modules are straightforward.
