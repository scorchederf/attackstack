---
title: "Instance Enumeration"
mitre_id: "DC0075"
type: "data-component"
stix_id: "x-mitre-data-component--2a80d95f-08c4-48e3-833e-151ef19d90f5"
created: "2021-10-20T15:05:19.274Z"
modified: "2025-10-21T15:14:38.969Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0075"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0075"
    url: "https://attack.mitre.org/datacomponents/DC0075"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

The process of retrieving or querying a list of virtual machine instances or compute instances within a cloud infrastructure. This activity provides a view of all available or running instances, typically including their associated metadata such as instance ID, name, state, and configuration details. Examples:

- AWS: instance enumeration involves the `DescribeInstances` API call, which retrieves information about running or stopped EC2 instances.
- Azure: VM enumeration can be monitored via the `Microsoft.Compute/virtualMachines/read` operation.
- GCP: instance enumeration is logged as an `instance.list` operation within GCP Audit Logs.

*Data Collection Measures:*

- AWS CloudTrail: CloudTrail logs stored in S3 or forwarded to CloudWatch.
- Azure Activity Logs: Accessible via Azure Monitor or exported to a storage account.
- GCP Audit Logs: Logs Explorer or BigQuery.

- [[ws/mitre/data-components/DC0075-instance-enumeration-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
