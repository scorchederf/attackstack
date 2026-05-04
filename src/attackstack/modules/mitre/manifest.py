"""MITRE module manifest."""

MODULE_MANIFEST = {
    "name": "mitre",
    "display_name": "MITRE ATT&CK Enterprise",
    "description": (
        "Base ontology for ATT&CK tactics, techniques, mitigations, tools, "
        "and detection knowledge."
    ),
    "enabled_by_default": True,
    "requires": [],
    "object_types": [
        "tactic",
        "technique",
        "subtechnique",
        "mitigation",
        "tool",
        "data_component",
        "detection_strategy",
        "analytic",
    ],
    "creates_workspace_dirs": True,
    "creates_backlinks": False,
    "contains_offensive_content": False,
    "default_templates": ["page.md", "index.md"],
}
