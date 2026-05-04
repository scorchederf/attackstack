from pathlib import Path

import pytest

from attackstack.safety import (
    GENERATED_MARKER,
    ensure_generated_file_can_be_deleted,
    ensure_generated_file_can_be_overwritten,
    has_generated_marker,
    strip_unsafe_html,
)


def test_generated_marker_is_detected() -> None:
    assert has_generated_marker(f"---\ngenerated: true\n---\n\n{GENERATED_MARKER}\n")


def test_unmarked_file_cannot_be_overwritten(tmp_path: Path) -> None:
    path = tmp_path / "page.md"
    path.write_text("user notes", encoding="utf-8")

    with pytest.raises(ValueError, match="unmarked"):
        ensure_generated_file_can_be_overwritten(path)


def test_marked_file_can_be_overwritten(tmp_path: Path) -> None:
    path = tmp_path / "page.md"
    path.write_text(GENERATED_MARKER, encoding="utf-8")

    ensure_generated_file_can_be_overwritten(path)


def test_missing_file_can_be_overwritten(tmp_path: Path) -> None:
    ensure_generated_file_can_be_overwritten(tmp_path / "new.md")


def test_unmarked_file_cannot_be_deleted(tmp_path: Path) -> None:
    path = tmp_path / "page.md"
    path.write_text("user notes", encoding="utf-8")

    with pytest.raises(ValueError, match="unmarked"):
        ensure_generated_file_can_be_deleted(path)


def test_unsafe_html_is_stripped_and_reported() -> None:
    result = strip_unsafe_html(
        '<p onclick="run()">safe text</p>'
        '<script>alert("bad")</script>'
        '<a href="javascript:alert(1)">bad link</a>'
        "<iframe src='https://example.invalid'></iframe>"
    )

    assert "safe text" in result.text
    assert "<script" not in result.text.lower()
    assert "<iframe" not in result.text.lower()
    assert "onclick" not in result.text.lower()
    assert "javascript:" not in result.text.lower()
    assert result.unsafe_content_removed is True
    assert result.notes


def test_safe_markdown_is_unchanged() -> None:
    text = "## Heading\n\n```cmd\ncertutil.exe -?\n```\n"

    result = strip_unsafe_html(text)

    assert result.text == text
    assert result.unsafe_content_removed is False
    assert result.notes == []
