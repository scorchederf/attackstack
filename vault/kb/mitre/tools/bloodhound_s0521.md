---
title: "BloodHound"
mitre_id: "S0521"
type: "tool"
stix_id: "tool--066b057c-944e-4cfc-b654-e3dfba04b926"
created: "2020-10-28T12:51:29.358Z"
modified: "2025-03-12T20:27:03.654Z"
version: "1.7"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0521"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "BloodHound"
platforms:
  - "Windows"
techniques:
  - "T1018"
  - "T1033"
  - "T1059.001"
  - "T1069.001"
  - "T1069.002"
  - "T1087.001"
  - "T1087.002"
  - "T1106"
  - "T1482"
  - "T1560"
  - "T1615"
---

[BloodHound](https://attack.mitre.org/software/S0521) is an Active Directory (AD) reconnaissance tool that can reveal hidden relationships and identify attack paths within an AD environment.(Citation: GitHub Bloodhound)(Citation: CrowdStrike BloodHound April 2018)(Citation: FoxIT Wocao December 2019)

- [[ws/mitre/tools/bloodhound_s0521-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1018-remote-system-discovery|T1018 Remote System Discovery]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1069.001-local-groups|T1069.001 Local Groups]]
- [[kb/mitre/techniques/T1069.002-domain-groups|T1069.002 Domain Groups]]
- [[kb/mitre/techniques/T1087.001-local-account|T1087.001 Local Account]]
- [[kb/mitre/techniques/T1087.002-domain-account|T1087.002 Domain Account]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]
- [[kb/mitre/techniques/T1560-archive-collected-data|T1560 Archive Collected Data]]
- [[kb/mitre/techniques/T1615-group-policy-discovery|T1615 Group Policy Discovery]]

## References

- [mitre-attack S0521](https://attack.mitre.org/software/S0521)
- [FoxIT Wocao December 2019](https://www.fox-it.com/media/kadlze5c/201912_report_operation_wocao.pdf)
- [CrowdStrike BloodHound April 2018](https://www.crowdstrike.com/blog/hidden-administrative-accounts-bloodhound-to-the-rescue/)
- [GitHub Bloodhound](https://github.com/BloodHoundAD/BloodHound)
