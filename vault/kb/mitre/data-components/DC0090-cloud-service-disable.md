---
title: "Cloud Service Disable"
mitre_id: "DC0090"
type: "data-component"
stix_id: "x-mitre-data-component--ec0612c5-2644-4c50-bcac-82586974fedd"
created: "2021-10-20T15:05:19.274Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0090"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0090"
    url: "https://attack.mitre.org/datacomponents/DC0090"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

This data component refers to monitoring actions that deactivate or stop a cloud service in a cloud control plane. Examples include disabling essential logging services like AWS CloudTrail (`StopLogging` API call), Microsoft Azure Monitor Logs, or Google Cloud's Operations Suite (formerly Stackdriver). Disabling such services can hinder visibility into adversary activities within the cloud environment. Examples: 

- AWS CloudTrail StopLogging: This action stops logging of API activity for a particular trail, effectively reducing the monitoring and visibility of AWS resources and activities.
- Microsoft Azure Monitor Logs: Disabling these logs hinders the organization’s ability to detect anomalous activities and trace malicious actions.
- Google Cloud Logging: Disabling cloud logging removes visibility into resource activity, preventing monitoring of service access or configuration changes.
- SaaS Applications: Stopping logging removes visibility into user activities, such as email access or file downloads, enabling undetected malicious behavior.

- [[ws/mitre/data-components/DC0090-cloud-service-disable-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
