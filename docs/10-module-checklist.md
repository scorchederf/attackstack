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

## Required integration

- [ ] Analyse the source before implementation
- [ ] Classify each resource type as `attack`, `defend`, or `detect`
- [ ] Ask the user to approve the proposed module structure
- [ ] Implement the `SourceModule` lifecycle
- [ ] Register the module in `src/attackstack/modules/__init__.py`
- [ ] Run after the MITRE core module
- [ ] Resolve ATT&CK references through the core object index
- [ ] Write only into the module's own KB and workspace folders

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

## What this is

This checklist keeps new modules consistent.

## Why it exists

Every module needs the same safety and documentation baseline.

## How it works

Copy the checklist into the module work item and complete it before review.

## Example

Any future module should include parser, writer, manifest, templates, and tests.

## Common mistakes

- Do not skip tests for path and safety behavior.

## Related pages

- [Writing A Module](09-writing-a-module.md)
- [Agent Module Build Instructions](13-agent-module-build-instructions.md)
