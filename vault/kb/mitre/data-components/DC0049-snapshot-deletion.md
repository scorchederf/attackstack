---
title: "Snapshot Deletion"
mitre_id: "DC0049"
type: "data-component"
stix_id: "x-mitre-data-component--16e07530-764b-4d83-bae0-cdbfc31bf21d"
created: "2021-10-20T15:05:19.273Z"
modified: "2025-10-21T15:14:39.893Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0049"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0049"
    url: "https://attack.mitre.org/datacomponents/DC0049"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

The removal of a point-in-time backup of a cloud storage volume, virtual machine (VM), or database.

*Data Collection Measures:*

- AWS CloudTrail
    - Logs `DeleteSnapshot` API calls in EC2, RDS, and EBS services.
- Azure Monitor Logs
    - Tracks snapshot deletions via `Microsoft.Compute/snapshots/delete` API calls.
- Google Cloud Logging
    - Detects snapshot removal through `compute.disks.deleteSnapshot` events.

- [[ws/mitre/data-components/DC0049-snapshot-deletion-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
