---
title: "nbtstat"
mitre_id: "S0102"
type: "tool"
stix_id: "tool--b35068ec-107a-4266-bda8-eb7036267aea"
created: "2017-05-31T21:33:03.773Z"
modified: "2025-04-25T14:45:26.343Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0102"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0102"
    url: "https://attack.mitre.org/software/S0102"
  - source_name: "TechNet Nbtstat"
    url: "https://technet.microsoft.com/en-us/library/cc940106.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases:
  - "nbtstat"
platforms: []
techniques:
  - "T1016"
  - "T1049"
---

[[kb/mitre/tools/nbtstat_s0102|nbtstat]] is a utility used to troubleshoot NetBIOS name resolution. ([TechNet Nbtstat](https://technet.microsoft.com/en-us/library/cc940106.aspx))

- [[ws/mitre/tools/nbtstat_s0102-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]

## References

- [TechNet Nbtstat](https://technet.microsoft.com/en-us/library/cc940106.aspx)
