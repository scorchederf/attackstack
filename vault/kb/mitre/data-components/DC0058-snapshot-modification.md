---
title: "Snapshot Modification"
mitre_id: "DC0058"
type: "data-component"
stix_id: "x-mitre-data-component--f1eb6ea9-f3ab-414f-af35-2d5427199984"
created: "2021-10-20T15:05:19.273Z"
modified: "2025-10-21T15:14:39.957Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0058"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0058"
    url: "https://attack.mitre.org/datacomponents/DC0058"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Changes made to a cloud snapshot's metadata, attributes, or control settings. These modifications may involve adjusting access permissions, changing retention policies, or altering encryption settings. 

*Data Collection Measures:*

- AWS CloudTrail
    - Tracks API calls such as `ModifySnapshotAttribute`, `ResetSnapshotAttribute`, and `ModifySnapshotTier`.
- Azure Monitor Logs
    - Logs changes via `Microsoft.Compute/snapshots/write`.
- Google Cloud Logging
    - Captures modifications through `compute.snapshots.setIamPolicy` and `compute.snapshots.patch`.

- [[ws/mitre/data-components/DC0058-snapshot-modification-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
