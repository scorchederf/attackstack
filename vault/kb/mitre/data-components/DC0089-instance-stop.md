---
title: "Instance Stop"
mitre_id: "DC0089"
type: "data-component"
stix_id: "x-mitre-data-component--1361e324-b594-4c0e-a517-20cee32b8d7f"
created: "2021-10-20T15:05:19.274Z"
modified: "2025-10-21T15:14:37.816Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0089"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0089"
    url: "https://attack.mitre.org/datacomponents/DC0089"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

The deactivation or shutdown of a virtual machine instance within a cloud infrastructure. This action typically involves stopping a running instance, which halts its operation and releases certain associated resources, such as CPU and memory. Examples: 

- Google Cloud Platform (GCP): `instance.stop` events recorded in GCP Audit Logs indicate the deactivation of an instance.
- Amazon Web Services (AWS): `StopInstances` actions in AWS CloudTrail indicate EC2 instances being stopped.
- Microsoft Azure: `Microsoft.Compute/virtualMachines/deallocate` or `stop` events in Azure Activity Logs represent a virtual machine being stopped or deallocated.

- [[ws/mitre/data-components/DC0089-instance-stop-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
