# Agent Module Build Instructions

## What this is

This page gives an agent the required workflow for proposing and building a new attackstack source module.

## Why it exists

New modules must build on the MITRE core without changing it, and source material needs to be understood before code is written. The agent must first analyse the source, classify the resource types, and ask how to proceed.

## How it works

Start by treating MITRE as the core build. Do not modify MITRE parser, writer, generated pages, or object semantics unless the user explicitly asks for a MITRE core update.

Before proposing implementation, inspect the source that will become the module. Identify:

- Source format, access method, license, versioning, and update cadence
- Resource types present in the source
- Stable identifiers and URLs
- Existing ATT&CK technique, tactic, mitigation, software, data component, analytic, or detection references
- Whether source content includes commands, code, payloads, offensive procedure details, or unsafe HTML
- Whether source content should be cached, normalized, summarized, or preserved verbatim

Classify every resource type into one of these categories:

- `attack`: adversary behavior, offensive tooling, procedures, payload references, emulation steps, tests, exploits, or abuse primitives
- `defend`: mitigations, controls, hardening guidance, response actions, recovery steps, policy, or configuration baselines
- `detect`: detection rules, analytics, telemetry, log sources, data components, hunting logic, signals, or alert logic

After source analysis, stop and ask the user how to proceed. The prompt should include:

- Proposed module name
- Resource categories found: `attack`, `defend`, `detect`
- Proposed object types and folder layout
- How resources should link to MITRE core objects
- Safety concerns and content that needs special handling
- Build plan and tests to add

Only implement after the user approves the direction. Implement the module through the shared `SourceModule` lifecycle, register it in `src/attackstack/modules/__init__.py`, and make it run after the MITRE core. The new module must write only to its own KB and workspace folders. Relationships to MITRE must use canonical IDs, related MITRE IDs, and the core object index instead of editing MITRE pages directly.

## Example

If the source contains adversary emulation tests, Sigma-like detection rules, and hardening guidance, classify them as:

- `attack`: emulation tests and procedure steps
- `detect`: detection rules, log sources, and field mappings
- `defend`: hardening guidance and mitigations

Then ask:

```text
I found attack, detect, and defend resources. I propose a module named example_source with object types tests, rules, and mitigations. Tests will link to MITRE techniques, rules will link to analytics/data components when possible, and mitigations will link to MITRE mitigations or techniques. Some test content contains commands, so I will render it as inert Markdown and mark it as offensive documentation. Do you want me to proceed with this structure?
```

## Common mistakes

- Do not start coding before source analysis.
- Do not skip the attack, defend, detect classification.
- Do not modify MITRE core files to make another module work.
- Do not invent ATT&CK links when the source does not support them.
- Do not execute source commands, payloads, scripts, or examples.
- Do not store generated module content outside the module's own folders.

## Related pages

- [Writing A Module](09-writing-a-module.md)
- [New Module Checklist](10-module-checklist.md)
- [Safety Model](08-safety-model.md)
