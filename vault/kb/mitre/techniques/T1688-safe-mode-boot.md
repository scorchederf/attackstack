---
title: "Safe Mode Boot"
mitre_id: "T1688"
type: "technique"
stix_id: "attack-pattern--c7660f19-f8c5-4ae3-a5e5-24381c270376"
created: "2026-04-14T22:53:27.979Z"
modified: "2026-04-22T15:48:52.409Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Jorell Magtibay, National Australia Bank Limited"
  - "Kiyohito Yamamoto, RedLark, NTT Communications"
  - "Yusuke Kubo, RedLark, NTT Communications"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1688"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "Windows"
data_sources: []
data_components: []
tools: []
---

Adversaries may abuse Windows safe mode to disable endpoint defenses. Safe mode starts up the Windows operating system with a limited set of drivers and services. Third-party security software such as endpoint detection and response (EDR) tools may not start after booting Windows in safe mode. There are two versions of safe mode: Safe Mode and Safe Mode with Networking. It is possible to start additional services after a safe mode boot.(Citation: Microsoft Windows Startup Settings)(Citation: Sophos Safe Mode Boot)

Adversaries may abuse safe mode to disable endpoint defenses that may not start with a limited boot. Hosts can be forced into safe mode after the next reboot via modifications to Boot Configuration Data (BCD) stores, which are files that manage boot application settings.(Citation: Microsoft bcdedit)

Adversaries may also add their malicious applications to the list of minimal services that start in safe mode by modifying relevant Registry values (i.e. [Modify Registry](https://attack.mitre.org/techniques/T1112)). Malicious [Component Object Model](https://attack.mitre.org/techniques/T1559/001) (COM) objects may also be registered and loaded in safe mode.(Citation: CyberArk Labs Safe Mode 2016)(Citation: Cybereason safe mode boot)(Citation: BleepingComputer REvil 2021)

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1688-safe-mode-boot|T1688 Safe Mode Boot]]

- [[ws/mitre/techniques/T1688-safe-mode-boot-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1688](https://attack.mitre.org/techniques/T1688)
- [BleepingComputer REvil 2021](https://www.bleepingcomputer.com/news/security/revil-ransomware-has-a-new-windows-safe-mode-encryption-mode/)
- [Sophos Safe Mode Boot](https://www.sophos.com/en-us/blog/snatch-ransomware-reboots-pcs-into-safe-mode-to-bypass-protection)
- [Cybereason safe mode boot](https://www.cybereason.com/blog/research/medusalocker-ransomware)
- [Microsoft Windows Startup Settings](https://support.microsoft.com/en-us/windows/windows-startup-settings-1af6ec8c-4d4a-4b23-adb7-e76eef0b847f)
- [Microsoft bcdedit](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/bcdedit)
- [CyberArk Labs Safe Mode 2016](https://www.cyberark.com/resources/blog/cyberark-labs-from-safe-mode-to-domain-compromise)
