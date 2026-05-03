---
title: "Cloud Service Enumeration"
mitre_id: "DC0083"
type: "data-component"
stix_id: "x-mitre-data-component--8c826308-2760-492f-9e36-4f0f7e23bcac"
created: "2021-10-20T15:05:19.274Z"
modified: "2026-02-23T19:38:20.657Z"
version: "3.0"
domains:
  - "enterprise-attack"
  - "mobile-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/data-components/DC0083"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0083"
    url: "https://attack.mitre.org/data-components/DC0083"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Cloud service enumeration involves listing or querying available cloud services in a cloud control plane. This activity is often performed to identify resources such as virtual machines, storage buckets, compute clusters, or other services within a cloud environment. Examples include API calls like `AWS ECS ListServices`, `Azure ListAllResources`, or `Google Cloud ListInstances`. Examples: 

AWS Cloud Service Enumeration: The adversary gathers details about existing ECS services to identify opportunities for privilege escalation or exfiltration.
- Azure Resource Enumeration: The adversary collects information about virtual machines, resource groups, and other Azure assets for reconnaissance purposes.
- Google Cloud Resource Enumeration: The attacker seeks to map the environment and find misconfigured or underutilized resources for exploitation.
- Office 365 Service Enumeration: The attacker may look for data repositories or collaboration tools to exfiltrate sensitive information.

- [[ws/mitre/data-components/DC0083-cloud-service-enumeration-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
