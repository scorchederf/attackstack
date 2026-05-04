from attackstack.modules.mitre.parser import parse_mitre_stix


def sample_stix() -> dict:
    return {
        "objects": [
            {
                "type": "x-mitre-tactic",
                "id": "x-mitre-tactic--execution",
                "name": "Execution",
                "description": "Adversaries may execute malicious code.",
                "x_mitre_shortname": "execution",
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "TA0002",
                        "url": "https://attack.mitre.org/tactics/TA0002/",
                    }
                ],
            },
            {
                "type": "attack-pattern",
                "id": "attack-pattern--11111111-1111-4111-8111-111111111111",
                "name": "Command and Scripting Interpreter",
                "description": "Abuse command interpreters.",
                "created": "2020-01-01T00:00:00.000Z",
                "modified": "2025-01-01T00:00:00.000Z",
                "x_mitre_platforms": ["Windows", "Linux"],
                "x_mitre_data_sources": ["Process"],
                "x_mitre_data_components": ["Process Creation"],
                "kill_chain_phases": [
                    {"kill_chain_name": "mitre-attack", "phase_name": "execution"}
                ],
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "T1059",
                        "url": "https://attack.mitre.org/techniques/T1059/",
                    }
                ],
            },
            {
                "type": "attack-pattern",
                "id": "attack-pattern--22222222-2222-4222-8222-222222222222",
                "name": "PowerShell",
                "description": "PowerShell subtechnique.",
                "x_mitre_is_subtechnique": True,
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "T1059.001",
                        "url": "https://attack.mitre.org/techniques/T1059/001/",
                    }
                ],
            },
            {
                "type": "course-of-action",
                "id": "course-of-action--33333333-3333-4333-8333-333333333333",
                "name": "User Account Management",
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "M1018",
                        "url": "https://attack.mitre.org/mitigations/M1018/",
                    }
                ],
            },
            {
                "type": "tool",
                "id": "tool--44444444-4444-4444-8444-444444444444",
                "name": "Tool Example",
                "x_mitre_aliases": ["ExampleTool"],
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "S0002",
                        "url": "https://attack.mitre.org/software/S0002/",
                    }
                ],
            },
            {
                "type": "x-mitre-data-source",
                "id": "x-mitre-data-source--55555555-5555-4555-8555-555555555555",
                "name": "Process",
                "external_references": [
                    {"source_name": "mitre-attack", "external_id": "DS0009"}
                ],
            },
            {
                "type": "x-mitre-data-component",
                "id": "x-mitre-data-component--66666666-6666-4666-8666-666666666666",
                "name": "Process Creation",
                "x_mitre_log_sources": [
                    {"name": "WinEventLog:Security", "channel": "EventCode=4688"}
                ],
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "DC0001",
                        "url": "https://attack.mitre.org/datacomponents/DC0001",
                    }
                ],
            },
            {
                "type": "x-mitre-detection-strategy",
                "id": "x-mitre-detection-strategy--88888888-8888-4888-8888-888888888888",
                "name": "Detect PowerShell Abuse",
                "x_mitre_analytic_refs": [
                    "x-mitre-analytic--99999999-9999-4999-8999-999999999999"
                ],
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "DET0001",
                        "url": "https://attack.mitre.org/detectionstrategies/DET0001",
                    }
                ],
            },
            {
                "type": "x-mitre-analytic",
                "id": "x-mitre-analytic--99999999-9999-4999-8999-999999999999",
                "name": "Analytic 0001",
                "description": "Monitor process creation for suspicious PowerShell.",
                "x_mitre_platforms": ["Windows"],
                "x_mitre_log_source_references": [
                    {
                        "x_mitre_data_component_ref": (
                            "x-mitre-data-component--66666666-6666-4666-8666-666666666666"
                        ),
                        "name": "WinEventLog:Security",
                        "channel": "EventCode=4688",
                    }
                ],
                "x_mitre_mutable_elements": [
                    {"field": "ProcessAllowlist", "description": "Expected admin scripts."}
                ],
                "external_references": [
                    {
                        "source_name": "mitre-attack",
                        "external_id": "AN0001",
                        "url": "https://attack.mitre.org/detectionstrategies/DET0001#AN0001",
                    }
                ],
            },
            {
                "type": "relationship",
                "id": "relationship--aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa",
                "relationship_type": "detects",
                "source_ref": "x-mitre-detection-strategy--88888888-8888-4888-8888-888888888888",
                "target_ref": "attack-pattern--11111111-1111-4111-8111-111111111111",
            },
            {
                "type": "relationship",
                "id": "relationship--dddddddd-dddd-4ddd-8ddd-dddddddddddd",
                "relationship_type": "detects",
                "source_ref": "x-mitre-detection-strategy--88888888-8888-4888-8888-888888888888",
                "target_ref": "attack-pattern--22222222-2222-4222-8222-222222222222",
            },
            {
                "type": "relationship",
                "id": "relationship--bbbbbbbb-bbbb-4bbb-8bbb-bbbbbbbbbbbb",
                "relationship_type": "mitigates",
                "source_ref": "course-of-action--33333333-3333-4333-8333-333333333333",
                "target_ref": "attack-pattern--11111111-1111-4111-8111-111111111111",
            },
            {
                "type": "relationship",
                "id": "relationship--eeeeeeee-eeee-4eee-8eee-eeeeeeeeeeee",
                "relationship_type": "uses",
                "source_ref": "tool--44444444-4444-4444-8444-444444444444",
                "target_ref": "attack-pattern--11111111-1111-4111-8111-111111111111",
            },
            {
                "type": "malware",
                "id": "malware--77777777-7777-4777-8777-777777777777",
                "name": "Skipped Malware",
                "external_references": [
                    {"source_name": "mitre-attack", "external_id": "S9999"}
                ],
            },
        ]
    }


def test_parse_mitre_stix_supported_objects() -> None:
    parsed = parse_mitre_stix(sample_stix())

    assert [item.object_type for item in parsed] == [
        "tactic",
        "technique",
        "subtechnique",
        "mitigation",
        "tool",
        "data_component",
        "detection_strategy",
        "analytic",
    ]
    technique = next(item for item in parsed if item.mitre_id == "T1059")
    assert technique.canonical_id == "mitre:technique:T1059"
    assert technique.tactics == ["execution"]
    assert technique.tactic_ids == ["TA0002"]
    assert technique.platforms == ["Windows", "Linux"]
    assert "mitre:detection_strategy:DET0001" in technique.related_object_ids
    assert "mitre:tool:S0002" in technique.related_object_ids
    strategy = next(item for item in parsed if item.mitre_id == "DET0001")
    assert strategy.analytic_refs == [
        "x-mitre-analytic--99999999-9999-4999-8999-999999999999"
    ]
    assert "mitre:analytic:AN0001" in strategy.related_object_ids
    analytic = next(item for item in parsed if item.mitre_id == "AN0001")
    assert "mitre:data_component:DC0001" in analytic.related_object_ids
    assert analytic.log_source_references[0]["channel"] == "EventCode=4688"


def test_parse_mitre_stix_skips_revoked_and_flags_deprecated() -> None:
    parsed = parse_mitre_stix(sample_stix())

    assert not any(item.mitre_id == "DS0009" for item in parsed)
    assert all(not item.deprecated for item in parsed)
    assert not any(item.mitre_id == "M1047" for item in parsed)
