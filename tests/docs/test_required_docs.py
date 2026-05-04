from pathlib import Path

REQUIRED_DOCS = [
    "docs/index.md",
    "docs/00-overview.md",
    "docs/01-how-the-build-works.md",
    "docs/02-folder-structure.md",
    "docs/03-configuration.md",
    "docs/04-templates.md",
    "docs/05-template-overrides.md",
    "docs/06-link-resolution.md",
    "docs/07-cache-and-offline-mode.md",
    "docs/08-safety-model.md",
    "docs/09-writing-a-module.md",
    "docs/10-module-checklist.md",
    "docs/11-testing.md",
    "docs/12-troubleshooting.md",
    "docs/13-agent-module-build-instructions.md",
    "docs/source-attribution.md",
]

REQUIRED_HEADINGS = [
    "## What this is",
    "## Why it exists",
    "## How it works",
    "## Example",
    "## Common mistakes",
    "## Related pages",
]


def test_required_docs_exist() -> None:
    for doc_path in REQUIRED_DOCS:
        assert Path(doc_path).exists(), doc_path


def test_required_docs_have_standard_headings() -> None:
    for doc_path in REQUIRED_DOCS:
        content = Path(doc_path).read_text(encoding="utf-8")
        for heading in REQUIRED_HEADINGS:
            assert heading in content, f"{doc_path} missing {heading}"


def test_readme_documents_current_cli_commands() -> None:
    content = Path("README.md").read_text(encoding="utf-8")

    for command in [
        "python3 -m attackstack build",
        "python3 -m attackstack validate",
        "python3 -m attackstack clean",
        "python3 -m attackstack list-modules",
        "python3 -m attackstack show-config",
    ]:
        assert command in content


def test_docs_describe_current_module_and_safety_model() -> None:
    overview = Path("docs/00-overview.md").read_text(encoding="utf-8")
    safety = Path("docs/08-safety-model.md").read_text(encoding="utf-8")
    modules = Path("docs/09-writing-a-module.md").read_text(encoding="utf-8")
    agent_instructions = Path("docs/13-agent-module-build-instructions.md").read_text(
        encoding="utf-8"
    )

    assert "MITRE ATT&CK is the only generated knowledge source" in overview
    assert "unsafe HTML is stripped" in safety
    assert "currently builds MITRE as core" in modules
    assert "Classify every resource type" in agent_instructions
    assert "`attack`, `defend`, `detect`" in agent_instructions
