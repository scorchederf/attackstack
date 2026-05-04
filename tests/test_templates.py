from pathlib import Path

import pytest

from attackstack.templates import (
    MissingTemplatePlaceholder,
    TemplateLoader,
    extract_placeholders,
    render_template,
)


def write_template(root: Path, relative_path: str, content: str) -> None:
    path = root / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def test_template_loader_uses_module_custom_override_first(tmp_path: Path) -> None:
    write_template(tmp_path, "default/common/page.md", "default common")
    write_template(tmp_path, "default/mitre/page.md", "default mitre")
    write_template(tmp_path, "custom/common/page.md", "custom common")
    write_template(tmp_path, "custom/mitre/page.md", "custom mitre")

    loader = TemplateLoader(tmp_path)

    assert loader.load_template("mitre", "page.md") == "custom mitre"


def test_template_loader_falls_back_to_default_common(tmp_path: Path) -> None:
    write_template(tmp_path, "default/common/page.md", "default common")

    loader = TemplateLoader(tmp_path)

    assert loader.load_template("mitre", "page.md") == "default common"


def test_template_loader_can_disable_overrides(tmp_path: Path) -> None:
    write_template(tmp_path, "default/common/page.md", "default common")
    write_template(tmp_path, "custom/mitre/page.md", "custom mitre")

    loader = TemplateLoader(tmp_path, allow_overrides=False)

    assert loader.load_template("mitre", "page.md") == "default common"


def test_template_loader_rejects_path_traversal(tmp_path: Path) -> None:
    loader = TemplateLoader(tmp_path)

    with pytest.raises(ValueError, match="traversal"):
        loader.resolve_template("mitre", "../secret.md")


def test_render_template_replaces_known_placeholders() -> None:
    rendered = render_template(
        "{title}\n\n{summary}",
        {"title": "Certutil.exe", "summary": "Windows certificate utility."},
    )

    assert rendered == "Certutil.exe\n\nWindows certificate utility."


def test_render_template_fails_on_missing_placeholder() -> None:
    with pytest.raises(MissingTemplatePlaceholder, match="summary"):
        render_template("{title}\n\n{summary}", {"title": "Certutil.exe"})


def test_jinja_like_text_is_not_executed() -> None:
    rendered = render_template(
        "{{ dangerous }}\n{summary}",
        {"summary": "plain text", "dangerous": "should not appear"},
    )

    assert rendered == "{ dangerous }\nplain text"
    assert "should not appear" not in rendered


def test_extract_placeholders() -> None:
    assert extract_placeholders("{title} {metadata[module]} {source.name}") == {
        "title",
        "metadata",
        "source",
    }
