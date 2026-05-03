---
title: "ipconfig"
mitre_id: "S0100"
type: "tool"
stix_id: "tool--294e2560-bd48-44b2-9da2-833b5588ad11"
created: "2017-05-31T21:33:02.863Z"
modified: "2026-04-17T14:12:13.437Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0100"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0100"
    url: "https://attack.mitre.org/software/S0100"
  - source_name: "TechNet Ipconfig"
    url: "https://technet.microsoft.com/en-us/library/bb490921.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases:
  - "ipconfig"
platforms: []
techniques:
  - "T1016"
---

[[kb/mitre/tools/ipconfig_s0100|ipconfig]] is a Windows utility that can be used to find information about a system's TCP/IP, DNS, DHCP, and adapter configuration. ([TechNet Ipconfig](https://technet.microsoft.com/en-us/library/bb490921.aspx))

- [[ws/mitre/tools/ipconfig_s0100-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]

## References

- [TechNet Ipconfig](https://technet.microsoft.com/en-us/library/bb490921.aspx)
