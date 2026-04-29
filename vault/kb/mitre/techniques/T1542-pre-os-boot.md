---
title: "Pre-OS Boot"
mitre_id: "T1542"
type: "technique"
stix_id: "attack-pattern--7f0ca133-88c4-40c6-a62f-b3083a7fbc2e"
created: "2019-11-13T14:44:49.439Z"
modified: "2026-04-17T18:38:50.048Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1542"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/persistence"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
  - "TA0005"
platforms:
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
data_sources: []
data_components: []
tools: []
---

Adversaries may abuse Pre-OS Boot mechanisms as a way to establish persistence on a system. During the booting process of a computer, firmware and various startup services are loaded before the operating system. These programs control flow of execution before the operating system takes control.(Citation: Wikipedia Booting)

Adversaries may overwrite data in boot drivers or firmware such as BIOS (Basic Input/Output System) and The Unified Extensible Firmware Interface (UEFI) to persist on systems at a layer below the operating system. This can be particularly difficult to detect as malware at this level will not be detected by host software-based defenses.

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1542-pre-os-boot|T1542 Pre-OS Boot]]

- [[ws/mitre/techniques/T1542-pre-os-boot-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1542](https://attack.mitre.org/techniques/T1542)
- [Wikipedia Booting](https://en.wikipedia.org/wiki/Booting)
