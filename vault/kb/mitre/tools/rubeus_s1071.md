---
title: "Rubeus"
mitre_id: "S1071"
type: "tool"
stix_id: "tool--e33267fe-099f-4af2-8730-63d49f8813b2"
created: "2023-03-29T20:19:26.940Z"
modified: "2026-04-19T16:35:49.683Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Mayuresh Dani, Qualys"
  - "Akshat Pradhan, Qualys"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1071"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Rubeus"
platforms:
  - "Windows"
techniques:
  - "T1482"
  - "T1558.001"
  - "T1558.002"
  - "T1558.003"
  - "T1558.004"
---

[Rubeus](https://attack.mitre.org/software/S1071) is a C# toolset designed for raw Kerberos interaction that has been used since at least 2020, including in ransomware operations.(Citation: GitHub Rubeus March 2023)(Citation: FireEye KEGTAP SINGLEMALT October 2020)(Citation: DFIR Ryuk's Return October 2020)(Citation: DFIR Ryuk 2 Hour Speed Run November 2020)

- [[ws/mitre/tools/rubeus_s1071-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]
- [[kb/mitre/techniques/T1558.001-golden-ticket|T1558.001 Golden Ticket]]
- [[kb/mitre/techniques/T1558.002-silver-ticket|T1558.002 Silver Ticket]]
- [[kb/mitre/techniques/T1558.003-kerberoasting|T1558.003 Kerberoasting]]
- [[kb/mitre/techniques/T1558.004-as-rep-roasting|T1558.004 AS-REP Roasting]]

## References

- [mitre-attack S1071](https://attack.mitre.org/software/S1071)
- [GitHub Rubeus March 2023](https://github.com/GhostPack/Rubeus)
- [FireEye KEGTAP SINGLEMALT October 2020](https://www.fireeye.com/blog/threat-research/2020/10/kegtap-and-singlemalt-with-a-ransomware-chaser.html)
- [DFIR Ryuk 2 Hour Speed Run November 2020](https://thedfirreport.com/2020/11/05/ryuk-speed-run-2-hours-to-ransom/)
- [DFIR Ryuk's Return October 2020](https://thedfirreport.com/2020/10/08/ryuks-return/)
