from pathlib import Path

import pytest

from attackstack.indexes import ObjectIndex
from attackstack.models import KnowledgeObject


def make_object(
    canonical_id: str = "mitre:technique:T1059",
    mitre_id: str = "T1059",
    title: str = "Command and Scripting Interpreter",
    object_type: str = "technique",
    source_url: str | None = None,
    stix_id: str = "attack-pattern--11111111-1111-4111-8111-111111111111",
) -> KnowledgeObject:
    return KnowledgeObject(
        title=title,
        canonical_id=canonical_id,
        object_type=object_type,
        module="mitre",
        description="Command execution.",
        kb_path=Path(f"kb/mitre/techniques/{canonical_id.replace(':', '-')}.md"),
        ws_path=Path(f"ws/mitre/techniques/{canonical_id.replace(':', '-')}.md"),
        source_name="MITRE ATT&CK Enterprise",
        source_url=source_url or f"https://attack.mitre.org/techniques/{mitre_id}/",
        source_version="19.0",
        source_sha256="a" * 64,
        aliases=[mitre_id, title],
        metadata={
            "mitre_id": mitre_id,
            "mitre_stix_id": stix_id,
        },
    )


def test_object_index_adds_lookup_keys() -> None:
    index = ObjectIndex()
    index.add(make_object())

    assert index.get("mitre:technique:T1059") is not None
    assert index.resolve_mitre_id("T1059") is not None
    assert index.resolve_stix_id("attack-pattern--11111111-1111-4111-8111-111111111111")
    assert index.resolve_source_url("https://attack.mitre.org/techniques/T1059/")
    assert index.resolve_alias("command and scripting interpreter")


def test_object_index_rejects_duplicate_canonical_id() -> None:
    index = ObjectIndex()
    obj = make_object()
    index.add(obj)

    with pytest.raises(ValueError, match="Duplicate canonical ID"):
        index.add(obj)


def test_object_index_marks_duplicate_mitre_id_ambiguous() -> None:
    index = ObjectIndex()
    index.add(make_object(canonical_id="mitre:technique:T1059"))

    index.add(
        make_object(
            canonical_id="mitre:subtechnique:T1059-copy",
            source_url="https://attack.mitre.org/techniques/T1059/copy/",
            stix_id="attack-pattern--22222222-2222-4222-8222-222222222222",
        )
    )

    assert index.resolve_mitre_id("T1059") is None
    assert "T1059" in index.ambiguous_mitre_ids


def test_object_index_prefers_technique_for_t_prefix_over_legacy_mitigation() -> None:
    index = ObjectIndex()
    mitigation = make_object(
        canonical_id="mitre:mitigation:T1105",
        mitre_id="T1105",
        title="Legacy mitigation",
        object_type="mitigation",
        source_url="https://attack.mitre.org/mitigations/T1105/",
    )
    technique = make_object(
        canonical_id="mitre:technique:T1105",
        mitre_id="T1105",
        title="Ingress Tool Transfer",
        source_url="https://attack.mitre.org/techniques/T1105/",
        stix_id="attack-pattern--22222222-2222-4222-8222-222222222222",
    )
    index.add(mitigation)
    index.add(technique)

    resolved = index.resolve_mitre_id("T1105")

    assert resolved is not None
    assert resolved.canonical_id == "mitre:technique:T1105"
    assert "T1105" not in index.ambiguous_mitre_ids


def test_object_index_writes_and_reads_indexes(tmp_path: Path) -> None:
    index = ObjectIndex()
    index.add(make_object())

    index.write(tmp_path)
    loaded = ObjectIndex.read(tmp_path)

    assert loaded.get("mitre:technique:T1059") == index.get("mitre:technique:T1059")
    assert loaded.resolve_mitre_id("T1059") is not None
    assert (tmp_path / "object_index.json").exists()
    assert (tmp_path / "link_index.json").exists()
