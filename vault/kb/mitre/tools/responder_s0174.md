---
title: "Responder"
mitre_id: "S0174"
type: "tool"
stix_id: "tool--a1dd2dbd-1550-44bf-abcc-1a4c52e97719"
created: "2018-01-16T16:13:52.465Z"
modified: "2025-04-16T20:38:54.639Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0174"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases:
  - "Responder"
platforms: []
techniques:
  - "T1040"
  - "T1557.001"
---

Responder is an open source tool used for LLMNR, NBT-NS and MDNS poisoning, with built-in HTTP/SMB/MSSQL/FTP/LDAP rogue authentication server supporting NTLMv1/NTLMv2/LMv2, Extended Security NTLMSSP and Basic HTTP authentication. (Citation: GitHub Responder)

- [[ws/mitre/tools/responder_s0174-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1040-network-sniffing|T1040 Network Sniffing]]
- [[kb/mitre/techniques/T1557.001-name-resolution-poisoning-and-smb-relay|T1557.001 Name Resolution Poisoning and SMB Relay]]

## References

- [mitre-attack S0174](https://attack.mitre.org/software/S0174)
- [GitHub Responder](https://github.com/SpiderLabs/Responder)
