---
title: "Direct Volume Access"
mitre_id: "T1006"
type: "technique"
stix_id: "attack-pattern--0c8ab3eb-df48-4b9c-ace7-beacaac81cc5"
created: "2017-05-31T21:30:20.934Z"
modified: "2026-04-15T19:59:05.018Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Tom Simpson, CrowdStrike Falcon OverWatch"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1006"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1006"
    url: "https://attack.mitre.org/techniques/T1006"
  - source_name: "Github PowerSploit Ninjacopy"
    url: "https://github.com/PowerShellMafia/PowerSploit/blob/master/Exfiltration/Invoke-NinjaCopy.ps1"
  - source_name: "Hakobyan 2009"
    url: "http://www.codeproject.com/Articles/32169/FDump-Dumping-File-Sectors-Directly-from-Disk-usin"
  - source_name: "LOLBAS Esentutl"
    url: "https://lolbas-project.github.io/lolbas/Binaries/Esentutl/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/network-devices"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0035"
  - "DC0064"
tools:
  - "S0404"
---

Adversaries may directly access a volume to bypass file access controls and file system monitoring. Windows allows programs to have direct access to logical volumes. Programs with direct access may read and write files directly from the drive by analyzing file system data structures. This technique may bypass Windows file access controls as well as file system monitoring tools. ([Hakobyan 2009](http://www.codeproject.com/Articles/32169/FDump-Dumping-File-Sectors-Directly-from-Disk-usin))

Utilities, such as `NinjaCopy`, exist to perform these actions in PowerShell.([Github PowerSploit Ninjacopy](https://github.com/PowerShellMafia/PowerSploit/blob/master/Exfiltration/Invoke-NinjaCopy.ps1)) Adversaries may also use built-in or third-party utilities (such as `vssadmin`, `wbadmin`, and [[kb/mitre/tools/esentutl_s0404|esentutl]]) to create shadow copies or backups of data from system volumes.([LOLBAS Esentutl](https://lolbas-project.github.io/lolbas/Binaries/Esentutl/))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1006-direct-volume-access|T1006 Direct Volume Access]]

- [[ws/mitre/techniques/T1006-direct-volume-access-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/esentutl_s0404|esentutl (S0404)]]

## Detection

- [DET0426 Detection of Direct Volume Access for File System Evasion](https://attack.mitre.org/detectionstrategies/DET0426)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Github PowerSploit Ninjacopy](https://github.com/PowerShellMafia/PowerSploit/blob/master/Exfiltration/Invoke-NinjaCopy.ps1)
- [Hakobyan 2009](http://www.codeproject.com/Articles/32169/FDump-Dumping-File-Sectors-Directly-from-Disk-usin)
- [LOLBAS Esentutl](https://lolbas-project.github.io/lolbas/Binaries/Esentutl/)
