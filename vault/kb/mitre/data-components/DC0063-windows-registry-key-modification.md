---
title: "Windows Registry Key Modification"
mitre_id: "DC0063"
type: "data-component"
stix_id: "x-mitre-data-component--da85d358-741a-410d-9433-20d6269a6170"
created: "2021-10-20T15:05:19.273Z"
modified: "2026-03-13T23:12:09.029Z"
version: "2.0"
domains:
  - "ics-attack"
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/data-components/DC0063"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0063"
    url: "https://attack.mitre.org/data-components/DC0063"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Changes made to an existing registry key or its values. These modifications can include altering permissions, modifying stored data, or updating configuration settings.

*Data Collection Measures:*

- Windows Event Logs
    - Event ID 4657 - Registry Value Modified: Logs changes to registry values, including modifications to startup entries, security settings, or system configurations.
- Sysmon (System Monitor) for Windows
    - Sysmon Event ID 13 - Registry Value Set: Captures changes to specific registry values.
    - Sysmon Event ID 14 - Registry Key & Value Renamed: Logs renaming of registry keys, which may indicate evasion attempts.
- Endpoint Detection and Response (EDR) Solutions
    - Monitor registry modifications for suspicious behavior.

- [[ws/mitre/data-components/DC0063-windows-registry-key-modification-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
