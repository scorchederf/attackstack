---
title: "Active Directory Object Creation"
mitre_id: "DC0087"
type: "data-component"
stix_id: "x-mitre-data-component--18b236d8-7224-488f-9d2f-50076a0f653a"
created: "2021-10-20T15:05:19.274Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0087"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0087"
    url: "https://attack.mitre.org/datacomponents/DC0087"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Creating new objects in AD, such as user accounts, groups, organizational units (OUs), or trust relationships. Logged as Event ID 5137. Examples:

- User Account Creation: New user account.
- Group Creation: New security/distribution group.
- OU Creation: New organizational unit.
- Service Account Creation: New service account for automation or malicious tasks.
- Trust Object Creation: Trust relationship with another domain.

- [[ws/mitre/data-components/DC0087-active-directory-object-creation-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
