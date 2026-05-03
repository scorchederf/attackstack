---
title: "Instance Modification"
mitre_id: "DC0073"
type: "data-component"
stix_id: "x-mitre-data-component--45d0ff14-b9c4-41f5-8603-156657c20b75"
created: "2021-10-20T15:05:19.274Z"
modified: "2026-04-16T17:07:21.897Z"
version: "2.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0073"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0073"
    url: "https://attack.mitre.org/datacomponents/DC0073"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Changes made to a virtual machine (VM) or compute instance, including alterations to its configuration, metadata, attached policies, or operational state. Such modifications can include updating metadata, attaching or detaching resource policies, resizing instances, or modifying network configurations. Examples:

- AWS: instance modifications include API actions like `ModifyInstanceAttribute`, `ModifyInstanceMetadataOptions`, or `RebootInstances`.
- Azure: modifications can be tracked through operations like `Microsoft.Compute/virtualMachines/write`.
- GCP: instance modification events include operations like `instances.setMetadata`, `instances.addResourcePolicies`, or `instances.resize`.

*Data Collection Measures:*

- AWS CloudTrail: Log Location: Stored in S3 or forwarded to CloudWatch.
- Azure Activity Logs: Log Location: Accessible via Azure Monitor or exported to a storage account.
- GCP Audit Logs: Log Location: Logs Explorer or BigQuery.

- [[ws/mitre/data-components/DC0073-instance-modification-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
