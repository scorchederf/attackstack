from pathlib import Path

import pytest

from attackstack.indexes import ObjectIndex
from attackstack.links import LinkResolver, is_mitre_reference, mitre_id_from_url
from attackstack.models import KnowledgeObject
from attackstack.paths import canonical_id_to_filename


def make_object(
    canonical_id: str = "mitre:technique:T1059",
    title: str = "Command and Scripting Interpreter",
    *,
    mitre_id: str = "T1059",
    mitre_stix_id: str = "attack-pattern--11111111-1111-4111-8111-111111111111",
    source_url: str = "https://attack.mitre.org/techniques/T1059/",
) -> KnowledgeObject:
    if source_url == "https://attack.mitre.org/techniques/T1059/" and mitre_id != "T1059":
        source_url = f"https://attack.mitre.org/techniques/{mitre_id}/"
    default_stix_id = "attack-pattern--11111111-1111-4111-8111-111111111111"
    if mitre_stix_id == default_stix_id and mitre_id != "T1059":
        mitre_stix_id = ""
    return KnowledgeObject(
        title=title,
        canonical_id=canonical_id,
        object_type="technique",
        module="mitre",
        description="Command-line interfaces and scripting engines.",
        kb_path=Path("kb/mitre/techniques") / canonical_id_to_filename(canonical_id),
        ws_path=Path("ws/mitre/techniques") / canonical_id_to_filename(canonical_id),
        source_name="MITRE ATT&CK Enterprise",
        source_url=source_url,
        source_version="19.0",
        source_sha256="a" * 64,
        aliases=[mitre_id, title],
        metadata={"mitre_id": mitre_id, "mitre_stix_id": mitre_stix_id},
    )


def test_resolves_canonical_id() -> None:
    index = ObjectIndex()
    index.add(make_object())
    resolver = LinkResolver(index)

    result = resolver.resolve("mitre:technique:T1059")

    assert result is not None
    assert result.canonical_id == "mitre:technique:T1059"


def test_resolves_mitre_id() -> None:
    index = ObjectIndex()
    index.add(make_object())

    result = LinkResolver(index).resolve("T1059")

    assert result is not None
    assert result.title == "Command and Scripting Interpreter"


def test_resolves_stix_id() -> None:
    index = ObjectIndex()
    index.add(make_object())

    result = LinkResolver(index).resolve("attack-pattern--11111111-1111-4111-8111-111111111111")

    assert result is not None
    assert result.canonical_id == "mitre:technique:T1059"


def test_resolves_mitre_url() -> None:
    index = ObjectIndex()
    index.add(make_object())

    result = LinkResolver(index).resolve("https://attack.mitre.org/techniques/T1059/")

    assert result is not None
    assert result.canonical_id == "mitre:technique:T1059"


def test_resolves_source_url() -> None:
    index = ObjectIndex()
    index.add(make_object(source_url="https://example.invalid/source"))

    result = LinkResolver(index).resolve("https://example.invalid/source")

    assert result is not None
    assert result.canonical_id == "mitre:technique:T1059"


def test_resolves_deterministic_alias() -> None:
    index = ObjectIndex()
    index.add(make_object())

    result = LinkResolver(index).resolve("command and scripting interpreter")

    assert result is not None
    assert result.canonical_id == "mitre:technique:T1059"


def test_ambiguous_alias_does_not_resolve() -> None:
    index = ObjectIndex()
    index.add(make_object(canonical_id="mitre:technique:T1000", title="Shared", mitre_id="T1000"))
    index.add(make_object(canonical_id="mitre:technique:T1001", title="Shared", mitre_id="T1001"))

    resolver = LinkResolver(index)

    assert resolver.resolve("Shared") is None
    assert resolver.unresolved_links[0].is_mitre is False


def test_unresolved_mitre_link_fails_when_asserted() -> None:
    resolver = LinkResolver(ObjectIndex())

    assert resolver.resolve("T1059") is None

    with pytest.raises(ValueError, match="T1059"):
        resolver.assert_no_unresolved_mitre_links()


def test_unresolved_external_link_does_not_fail_mitre_assertion() -> None:
    resolver = LinkResolver(ObjectIndex())

    assert resolver.resolve("https://example.invalid/nope") is None

    resolver.assert_no_unresolved_mitre_links()
    assert resolver.unresolved_links[0].is_mitre is False


def test_mitre_id_from_supported_urls() -> None:
    assert mitre_id_from_url("https://attack.mitre.org/techniques/T1059/") == "T1059"
    assert mitre_id_from_url("https://attack.mitre.org/techniques/T1059/001/") == "T1059.001"
    assert mitre_id_from_url("https://attack.mitre.org/tactics/TA0002/") == "TA0002"
    assert mitre_id_from_url("https://attack.mitre.org/mitigations/M1047/") == "M1047"
    assert mitre_id_from_url("https://attack.mitre.org/software/S0002/") == "S0002"


def test_is_mitre_reference() -> None:
    assert is_mitre_reference("T1059")
    assert is_mitre_reference("attack-pattern--11111111-1111-4111-8111-111111111111")
    assert is_mitre_reference("https://attack.mitre.org/techniques/T1059/")
    assert not is_mitre_reference("https://example.invalid/T1059")
