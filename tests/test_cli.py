import json
from pathlib import Path

from attackstack.cli import main
from tests.test_build import create_required_project_files


def test_show_config_outputs_effective_config(capsys) -> None:
    exit_code = main(["--config", "missing.yml", "show-config"])

    assert exit_code == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["config"]["project"]["name"] == "attackstack"
    assert payload["config"]["modules"]["mitre"]["enabled"] is True


def test_list_modules_outputs_mitre_only(capsys) -> None:
    exit_code = main(["--config", "missing.yml", "list-modules"])

    assert exit_code == 0
    output = capsys.readouterr().out
    assert "mitre" in output
    assert "core" in output
    assert "yes" in output
    assert "lolbas" not in output


def test_validate_command_passes_for_project_skeleton(tmp_path: Path, monkeypatch, capsys) -> None:
    create_required_project_files(tmp_path)
    create_default_templates(tmp_path)
    monkeypatch.chdir(tmp_path)

    exit_code = main(["--config", "missing.yml", "validate"])

    assert exit_code == 0
    assert "Validation passed." in capsys.readouterr().out


def test_build_dry_run_command_validates_without_writing_pages(
    tmp_path: Path,
    monkeypatch,
    capsys,
) -> None:
    create_required_project_files(tmp_path)
    create_default_templates(tmp_path)
    monkeypatch.chdir(tmp_path)

    exit_code = main(["--config", "missing.yml", "build", "--dry-run", "--no-download"])

    assert exit_code == 0
    assert "Build complete." in capsys.readouterr().out
    assert not (tmp_path / "vault" / "kb" / "mitre").exists()


def test_clean_command_reports_deleted_count(tmp_path: Path, monkeypatch, capsys) -> None:
    create_required_project_files(tmp_path)
    monkeypatch.chdir(tmp_path)

    exit_code = main(["--config", "missing.yml", "clean"])

    assert exit_code == 0
    assert "Deleted 0 generated file(s)." in capsys.readouterr().out


def create_default_templates(root: Path) -> None:
    for module, related_placeholder in [("mitre", "{related_wikilinks}")]:
        path = root / "templates" / "default" / module / "page.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            "> [!info] Summary\n"
            "> {summary}\n\n"
            "## Workspace Notes\n\n"
            "{workspace_embed}\n\n"
            "## Related\n\n"
            f"{related_placeholder}\n\n"
            "## References\n\n"
            "{references}\n",
            encoding="utf-8",
        )
