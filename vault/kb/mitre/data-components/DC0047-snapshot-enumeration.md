---
title: "Snapshot Enumeration"
mitre_id: "DC0047"
type: "data-component"
stix_id: "x-mitre-data-component--ffd73905-2e51-4f2d-8549-e72fb0eb6c38"
created: "2021-10-20T15:05:19.273Z"
modified: "2025-10-21T15:10:28.402Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0047"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0047"
    url: "https://attack.mitre.org/datacomponents/DC0047"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

The process of listing or retrieving metadata about existing snapshots in a cloud environment.

*Data Collection Measures:*

- AWS CloudTrail
    - Logs API calls such as `DescribeSnapshots`, `ListSnapshots`, and `GetSnapshotAttributes`.
- Azure Monitor Logs
    - Tracks snapshot enumeration via `Microsoft.Compute/snapshots/read`.
- Google Cloud Logging
    - Detects snapshot listing through `compute.disks.listSnapshots`.


- [[ws/mitre/data-components/DC0047-snapshot-enumeration-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
