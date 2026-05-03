---
title: "Active Directory Credential Request"
mitre_id: "DC0084"
type: "data-component"
stix_id: "x-mitre-data-component--02d090b6-8157-48da-98a2-517f7edd49fc"
created: "2021-10-20T15:05:19.274Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0084"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0084"
    url: "https://attack.mitre.org/datacomponents/DC0084"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Requests for authentication credentials via Kerberos or other methods like NTLM and LDAP queries. Examples:

- Kerberos TGT and Service Tickets (Event IDs 4768, 4769)
- NTLM Authentication Events
- LDAP Bind Requests.

- [[ws/mitre/data-components/DC0084-active-directory-credential-request-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
