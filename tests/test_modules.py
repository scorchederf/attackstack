from attackstack.config import load_config
from attackstack.modules import list_module_rows


def test_modules_are_listed_in_configured_order(tmp_path) -> None:
    config = load_config(tmp_path / "missing.yml")

    rows = list_module_rows(config)

    assert [row["name"] for row in rows] == ["mitre"]
    assert rows[0]["requires"] == []
