---
title: "dsquery"
mitre_id: "S0105"
type: "tool"
stix_id: "tool--38952eac-cb1b-4a71-bad2-ee8223a1c8fe"
created: "2017-05-31T21:33:04.937Z"
modified: "2025-04-16T20:38:51.407Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0105"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0105"
    url: "https://attack.mitre.org/software/S0105"
  - source_name: "TechNet Dsquery"
    url: "https://technet.microsoft.com/en-us/library/cc732952.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "dsquery"
  - "dsquery.exe"
platforms:
  - "Windows"
techniques:
  - "T1069.002"
  - "T1082"
  - "T1087.002"
  - "T1482"
---

[[kb/mitre/tools/dsquery_s0105|dsquery]] is a command-line utility that can be used to query Active Directory for information from a system within a domain. ([TechNet Dsquery](https://technet.microsoft.com/en-us/library/cc732952.aspx)) It is typically installed only on Windows Server versions but can be installed on non-server variants through the Microsoft-provided Remote Server Administration Tools bundle.

- [[ws/mitre/tools/dsquery_s0105-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1069.002-domain-groups|T1069.002 Domain Groups]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1087.002-domain-account|T1087.002 Domain Account]]
- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]

## References

- [TechNet Dsquery](https://technet.microsoft.com/en-us/library/cc732952.aspx)
