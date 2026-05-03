---
title: "File and Directory Discovery"
mitre_id: "T1083"
type: "technique"
stix_id: "attack-pattern--7bc57495-ea59-4380-be31-a64af124ef18"
created: "2017-05-31T21:31:04.710Z"
modified: "2025-10-24T17:49:00.036Z"
version: "1.7"
domains:
  - "enterprise-attack"
contributors:
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1083"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1083"
    url: "https://attack.mitre.org/techniques/T1083"
  - source_name: "Windows Commands JPCERT"
    url: "https://blogs.jpcert.or.jp/en/2016/01/windows-commands-abused-by-attackers.html"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0055"
  - "DC0064"
tools:
  - "S0106"
  - "S0488"
  - "S9002"
  - "S0363"
  - "S0193"
  - "S0434"
  - "S0250"
  - "S0378"
  - "S0192"
  - "S1040"
  - "S0332"
  - "S0592"
  - "S0692"
  - "S0633"
  - "S9009"
---

Adversaries may enumerate files and directories or may search in specific locations of a host or network share for certain information within a file system. Adversaries may use the information from [[kb/mitre/techniques/T1083-file-and-directory-discovery|File and Directory Discovery]] during automated discovery to shape follow-on behaviors, including whether or not the adversary fully infects the target and/or attempts specific actions.

Many command shell utilities can be used to obtain this information. Examples include `dir`, `tree`, `ls`, `find`, and `locate`.([Windows Commands JPCERT](https://blogs.jpcert.or.jp/en/2016/01/windows-commands-abused-by-attackers.html)) Custom tools may also be used to gather file and directory information and interact with the [[kb/mitre/techniques/T1106-native-api|Native API]]. Adversaries may also leverage a [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] on network devices to gather file and directory information (e.g. `dir`, `show flash`, and/or `nvram`).([US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A))

Some files and directories may require elevated or specific user permissions to access.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]

- [[ws/mitre/techniques/T1083-file-and-directory-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/cmd_s0106|cmd (S0106)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/diskpart_s9002|Diskpart (S9002)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/forfiles_s0193|Forfiles (S0193)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/rclone_s1040|Rclone (S1040)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/remoteutilities_s0592|RemoteUtilities (S0592)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0370 Recursive Enumeration of Files and Directories Across Privilege Contexts](https://attack.mitre.org/detectionstrategies/DET0370)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Windows Commands JPCERT](https://blogs.jpcert.or.jp/en/2016/01/windows-commands-abused-by-attackers.html)
- [US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)
