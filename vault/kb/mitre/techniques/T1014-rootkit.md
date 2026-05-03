---
title: "Rootkit"
mitre_id: "T1014"
type: "technique"
stix_id: "attack-pattern--0f20e3cb-245b-4a61-8a91-2d93f7cb0e9b"
created: "2017-05-31T21:30:26.496Z"
modified: "2026-04-15T22:32:28.874Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Menachem Goldstein"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1014"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1014"
    url: "https://attack.mitre.org/techniques/T1014"
  - source_name: "CrowdStrike Linux Rootkit"
    url: "https://www.crowdstrike.com/blog/http-iframe-injecting-linux-rootkit/"
  - source_name: "BlackHat Mac OSX Rootkit"
    url: "http://www.blackhat.com/docs/asia-14/materials/Tsai/WP-Asia-14-Tsai-You-Cant-See-Me-A-Mac-OS-X-Rootkit-Uses-The-Tricks-You-Havent-Known-Yet.pdf"
  - source_name: "Symantec Windows Rootkits"
    url: "https://www.symantec.com/avcenter/reference/windows.rootkit.overview.pdf"
  - source_name: "Wikipedia Rootkit"
    url: "https://en.wikipedia.org/wiki/Rootkit"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0039"
  - "DC0060"
  - "DC0061"
  - "DC0079"
tools:
  - "S0040"
---

Adversaries may use rootkits to hide the presence of programs, files, network connections, services, drivers, and other system components. Rootkits are programs that hide the existence of malware by intercepting/hooking and modifying operating system API calls that supply system information. ([Symantec Windows Rootkits](https://www.symantec.com/avcenter/reference/windows.rootkit.overview.pdf)) 

Rootkits or rootkit enabling functionality may reside at the user or kernel level in the operating system or lower, to include a hypervisor or [[kb/mitre/techniques/T1542.001-system-firmware|System Firmware]]. ([Wikipedia Rootkit](https://en.wikipedia.org/wiki/Rootkit)) Rootkits have been seen for Windows, Linux, and Mac OS X systems. ([CrowdStrike Linux Rootkit](https://www.crowdstrike.com/blog/http-iframe-injecting-linux-rootkit/)) ([BlackHat Mac OSX Rootkit](http://www.blackhat.com/docs/asia-14/materials/Tsai/WP-Asia-14-Tsai-You-Cant-See-Me-A-Mac-OS-X-Rootkit-Uses-The-Tricks-You-Havent-Known-Yet.pdf))

Rootkits that reside or modify boot sectors are known as [[kb/mitre/techniques/T1542.003-bootkit|Bootkit]]s and specifically target the boot process of the operating system.

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1014-rootkit|T1014 Rootkit]]

- [[ws/mitre/techniques/T1014-rootkit-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/htran_s0040|HTRAN (S0040)]]

## Detection

- [DET0377 Detection of Kernel/User-Level Rootkit Behavior Across Platforms](https://attack.mitre.org/detectionstrategies/DET0377)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0060-service-creation|DC0060 Service Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0079-driver-load|DC0079 Driver Load]]

## References

- [CrowdStrike Linux Rootkit](https://www.crowdstrike.com/blog/http-iframe-injecting-linux-rootkit/)
- [BlackHat Mac OSX Rootkit](http://www.blackhat.com/docs/asia-14/materials/Tsai/WP-Asia-14-Tsai-You-Cant-See-Me-A-Mac-OS-X-Rootkit-Uses-The-Tricks-You-Havent-Known-Yet.pdf)
- [Symantec Windows Rootkits](https://www.symantec.com/avcenter/reference/windows.rootkit.overview.pdf)
- [Wikipedia Rootkit](https://en.wikipedia.org/wiki/Rootkit)
