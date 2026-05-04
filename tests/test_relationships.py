import json

import pytest

from attackstack.models import Relationship
from attackstack.relationships import CONTROLLED_RELATIONSHIP_TYPES, RelationshipIndex


def make_relationship() -> Relationship:
    return Relationship(
        source_id="mitre:technique:T1059.001",
        source_label="PowerShell",
        relationship_type="implements",
        target_id="mitre:technique:T1059",
        target_label="Command and Scripting Interpreter",
        description="PowerShell is a subtechnique of command and scripting behavior.",
    )


def test_controlled_relationship_types_include_required_values() -> None:
    assert "implements" in CONTROLLED_RELATIONSHIP_TYPES
    assert "subtechnique_of" in CONTROLLED_RELATIONSHIP_TYPES
    assert "observed_in" in CONTROLLED_RELATIONSHIP_TYPES


def test_relationship_index_adds_and_filters_relationships() -> None:
    index = RelationshipIndex()
    relationship = make_relationship()

    index.add(relationship)

    assert index.for_source("mitre:technique:T1059.001") == [relationship]
    assert index.for_target("mitre:technique:T1059") == [relationship]
    assert index.for_source("missing") == []


def test_relationship_index_rejects_unknown_type() -> None:
    relationship = make_relationship()
    bad = Relationship(
        source_id=relationship.source_id,
        source_label=relationship.source_label,
        relationship_type="hand_waves_at",
        target_id=relationship.target_id,
        target_label=relationship.target_label,
    )

    with pytest.raises(ValueError, match="Unknown relationship type"):
        RelationshipIndex().add(bad)


def test_relationship_index_writes_and_reads_json(tmp_path) -> None:
    index = RelationshipIndex()
    index.add(make_relationship())

    index.write(tmp_path)
    loaded = RelationshipIndex.read(tmp_path)

    assert loaded.to_json() == index.to_json()
    payload = json.loads((tmp_path / "relationships.json").read_text(encoding="utf-8"))
    assert payload[0]["relationship_type"] == "implements"
