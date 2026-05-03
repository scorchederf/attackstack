---
title: "Cloud Service Modification"
mitre_id: "DC0069"
type: "data-component"
stix_id: "x-mitre-data-component--e52d89f9-1710-4708-88a5-cbef77c4cd5e"
created: "2021-10-20T15:05:19.274Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0069"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0069"
    url: "https://attack.mitre.org/datacomponents/DC0069"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Cloud service modification refers to changes made to the configuration, settings, or data of a cloud service. These modifications can include administrative changes such as enabling or disabling features, altering permissions, or deleting critical components. Monitoring these changes is critical to detect potential misconfigurations or malicious activity. Examples: 

- AWS Cloud Service Modifications: A user disables AWS CloudTrail logging (StopLogging) or deletes a CloudWatch configuration rule (DeleteConfigRule).
- Azure Cloud Service Modifications: Changes to Azure Role-Based Access Control (RBAC) roles, such as adding a new Contributor role to a sensitive resource.
- Google Cloud Service Modifications: Deletion of a Google Cloud Storage bucket or disabling a Google Cloud Function.
- Office 365 Cloud Service Modifications: Altering mailbox permissions or disabling auditing in Microsoft 365.

- [[ws/mitre/data-components/DC0069-cloud-service-modification-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
