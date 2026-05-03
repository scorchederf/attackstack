---
title: "Windows Registry Key Deletion"
mitre_id: "DC0045"
type: "data-component"
stix_id: "x-mitre-data-component--1177a4c5-31c8-400c-8544-9071166afa0e"
created: "2021-10-20T15:05:19.273Z"
modified: "2025-10-21T15:10:28.402Z"
version: "2.0"
domains:
  - "ics-attack"
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0045"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0045"
    url: "https://attack.mitre.org/datacomponents/DC0045"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

The removal of a registry key within the Windows operating system.

*Data Collection Measures:*

- Windows Event Logs
    - Event ID 4658 - Registry Key Handle Closed: Captures when a handle to a registry key is closed, which may indicate deletion.
    - Event ID 4660 - Object Deleted: Logs when a registry key is deleted.
- Sysmon (System Monitor) for Windows
    - Sysmon Event ID 12 - Registry Key Deleted: Logs when a registry key is removed.
    - Sysmon Event ID 13 - Registry Value Deleted: Captures removal of specific registry values.
- Endpoint Detection and Response (EDR) Solutions
    - Monitor registry deletions for suspicious behavior.

- [[ws/mitre/data-components/DC0045-windows-registry-key-deletion-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
