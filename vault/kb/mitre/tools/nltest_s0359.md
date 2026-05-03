---
title: "Nltest"
mitre_id: "S0359"
type: "tool"
stix_id: "tool--981acc4c-2ede-4b56-be6e-fa1a75f37acf"
created: "2019-02-14T17:08:55.176Z"
modified: "2026-04-17T13:17:52.139Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0359"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0359"
    url: "https://attack.mitre.org/software/S0359"
  - source_name: "Nltest Manual"
    url: "https://ss64.com/nt/nltest.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Nltest"
platforms:
  - "Windows"
techniques:
  - "T1016"
  - "T1018"
  - "T1482"
---

[[kb/mitre/tools/nltest_s0359|Nltest]] is a Windows command-line utility used to list domain controllers and enumerate domain trusts.([Nltest Manual](https://ss64.com/nt/nltest.html))

- [[ws/mitre/tools/nltest_s0359-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1018-remote-system-discovery|T1018 Remote System Discovery]]
- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]

## References

- [Nltest Manual](https://ss64.com/nt/nltest.html)
