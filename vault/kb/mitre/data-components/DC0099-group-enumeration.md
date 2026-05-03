---
title: "Group Enumeration"
mitre_id: "DC0099"
type: "data-component"
stix_id: "x-mitre-data-component--8e44412e-3238-4d64-8878-4f11e27784fe"
created: "2021-10-20T15:05:19.275Z"
modified: "2026-03-13T22:21:38.311Z"
version: "2.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/data-components/DC0099"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0099"
    url: "https://attack.mitre.org/data-components/DC0099"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Extracting group lists from identity systems identifies permissions, roles, or configurations. Adversaries may exploit high-privilege groups or misconfigurations. Examples:

- AWS CLI: `aws iam list-groups`
- PowerShell: `Get-ADGroup -Filter *`
- (Saas) Google Workspace: Admin SDK Directory API
- Azure: `Get-AzureADGroup`
- Microsoft 365:  Graph API `GET https://graph.microsoft.com/v1.0/groups`

*Data Collection Measures:*

- Cloud Logging: Enable AWS CloudTrail, Azure Activity Logs, and Google Workspace Admin Logs for group-related actions.
- Directory Monitoring: Track logs like AD Event ID 4662 (object operations).
- API Monitoring: Log API activity like AWS IAM queries.
- SaaS Monitoring: Use platform logs (e.g., Office 365 Unified Audit Logs).
- SIEM Integration: Centralize group query tracking.

- [[ws/mitre/data-components/DC0099-group-enumeration-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
