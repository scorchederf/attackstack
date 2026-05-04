from attackstack.config import load_config
from attackstack.modules import core_module_names, get_module, list_module_rows


def test_modules_are_listed_in_configured_order(tmp_path) -> None:
    config = load_config(tmp_path / "missing.yml")

    rows = list_module_rows(config)

    assert [row["name"] for row in rows] == ["mitre"]
    assert rows[0]["requires"] == []
    assert rows[0]["core"] is True
    assert core_module_names() == ["mitre"]
    assert get_module("mitre").name == "mitre"
