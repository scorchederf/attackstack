---
title: "Instance Start"
mitre_id: "DC0080"
type: "data-component"
stix_id: "x-mitre-data-component--f8213cde-6b3a-420d-9ab7-41c9af1a919f"
created: "2021-10-20T15:05:19.274Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0080"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0080"
    url: "https://attack.mitre.org/datacomponents/DC0080"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

The initiation or activation of a virtual machine instance within a cloud infrastructure. This action typically involves starting an existing instance that had been stopped or paused, allowing it to resume operation. Examples: 

- Google Cloud Platform (GCP): Starting an instance through `instance.start` API activity.
- AWS: Logging of `StartInstances` in AWS CloudTrail for EC2 instances.
- Azure: `Microsoft.Compute/virtualMachines/start` entries indicate a VM instance being started.

- [[ws/mitre/data-components/DC0080-instance-start-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
