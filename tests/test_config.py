from pathlib import Path

from attackstack.config import load_config


def test_load_config_uses_defaults_when_file_is_missing(tmp_path: Path) -> None:
    config = load_config(tmp_path / "missing.yml")

    assert config.data["project"]["name"] == "attackstack"
    assert config.data["modules"]["mitre"]["enabled"] is True


def test_load_config_merges_simple_yaml(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yml"
    config_path.write_text(
        "project:\n"
        "  name: local\n"
        "modules:\n"
        "  mitre:\n"
        "    enabled: false\n",
        encoding="utf-8",
    )

    config = load_config(config_path)

    assert config.data["project"]["name"] == "local"
    assert config.data["modules"]["mitre"]["enabled"] is False


def test_load_config_preserves_lists(tmp_path: Path) -> None:
    config_path = tmp_path / "config.yml"
    config_path.write_text(
        "downloads:\n"
        "  allowed_domains:\n"
        "    - one.example\n"
        "    - two.example\n",
        encoding="utf-8",
    )

    config = load_config(config_path)

    assert config.data["downloads"]["allowed_domains"] == ["one.example", "two.example"]
