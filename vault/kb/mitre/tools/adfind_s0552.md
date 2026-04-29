---
title: "AdFind"
mitre_id: "S0552"
type: "tool"
stix_id: "tool--f59508a6-3615-47c3-b493-6676e1a39a87"
created: "2020-12-28T18:35:50.244Z"
modified: "2024-09-25T15:21:53.462Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0552"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "AdFind"
platforms:
  - "Windows"
techniques:
  - "T1016"
  - "T1018"
  - "T1069.002"
  - "T1087.002"
  - "T1482"
---

[AdFind](https://attack.mitre.org/software/S0552) is a free command-line query tool that can be used for gathering information from Active Directory.(Citation: Red Canary Hospital Thwarted Ryuk October 2020)(Citation: FireEye FIN6 Apr 2019)(Citation: FireEye Ryuk and Trickbot January 2019)

- [[ws/mitre/tools/adfind_s0552-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1018-remote-system-discovery|T1018 Remote System Discovery]]
- [[kb/mitre/techniques/T1069.002-domain-groups|T1069.002 Domain Groups]]
- [[kb/mitre/techniques/T1087.002-domain-account|T1087.002 Domain Account]]
- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]

## References

- [mitre-attack S0552](https://attack.mitre.org/software/S0552)
- [Red Canary Hospital Thwarted Ryuk October 2020](https://redcanary.com/blog/how-one-hospital-thwarted-a-ryuk-ransomware-outbreak/)
- [FireEye Ryuk and Trickbot January 2019](https://www.fireeye.com/blog/threat-research/2019/01/a-nasty-trick-from-credential-theft-malware-to-business-disruption.html)
- [FireEye FIN6 Apr 2019](https://www.fireeye.com/blog/threat-research/2019/04/pick-six-intercepting-a-fin6-intrusion.html)
