---
title: "netstat"
mitre_id: "S0104"
type: "tool"
stix_id: "tool--4664b683-f578-434f-919b-1c1aad2a1111"
created: "2017-05-31T21:33:04.545Z"
modified: "2024-11-27T21:54:49.561Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0104"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0104"
    url: "https://attack.mitre.org/software/S0104"
  - source_name: "TechNet Netstat"
    url: "https://technet.microsoft.com/en-us/library/bb490947.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases:
  - "netstat"
platforms: []
techniques:
  - "T1049"
---

[[kb/mitre/tools/netstat_s0104|netstat]] is an operating system utility that displays active TCP connections, listening ports, and network statistics. ([TechNet Netstat](https://technet.microsoft.com/en-us/library/bb490947.aspx))

- [[ws/mitre/tools/netstat_s0104-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]

## References

- [TechNet Netstat](https://technet.microsoft.com/en-us/library/bb490947.aspx)
