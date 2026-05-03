---
title: "Disk Wipe"
mitre_id: "T1561"
type: "technique"
stix_id: "attack-pattern--1988cc35-ced8-4dad-b2d1-7628488fa967"
created: "2020-02-20T22:02:20.372Z"
modified: "2025-10-24T17:48:27.697Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1561"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1561"
    url: "https://attack.mitre.org/techniques/T1561"
  - source_name: "erase_cmd_cisco"
    url: "https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref/D_through_E.html#wp3557227463"
  - source_name: "Novetta Blockbuster Destructive Malware"
    url: "https://web.archive.org/web/20160303200515/https:/operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Destructive-Malware-Report.pdf"
  - source_name: "Microsoft Sysmon v6 May 2017"
    url: "https://docs.microsoft.com/sysinternals/downloads/sysmon"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
  - "Network Devices"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0002"
  - "DC0013"
  - "DC0032"
  - "DC0046"
  - "DC0054"
  - "DC0064"
  - "DC0079"
tools:
  - "S1205"
  - "S9002"
  - "S0364"
---

Adversaries may wipe or corrupt raw disk data on specific systems or in large numbers in a network to interrupt availability to system and network resources. With direct write access to a disk, adversaries may attempt to overwrite portions of disk data. Adversaries may opt to wipe arbitrary portions of disk data and/or wipe disk structures like the master boot record (MBR). A complete wipe of all disk sectors may be attempted.

To maximize impact on the target organization in operations where network-wide availability interruption is the goal, malware used for wiping disks may have worm-like features to propagate across a network by leveraging additional techniques like [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]], [[kb/mitre/techniques/T1003-os-credential-dumping|OS Credential Dumping]], and [[kb/mitre/techniques/T1021.002-smb-windows-admin-shares|SMB/Windows Admin Shares]].([Novetta Blockbuster Destructive Malware](https://web.archive.org/web/20160303200515/https:/operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Destructive-Malware-Report.pdf))

On network devices, adversaries may wipe configuration files and other data from the device using [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] commands such as `erase`.([erase_cmd_cisco](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref/D_through_E.html#wp3557227463))

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1561-disk-wipe|T1561 Disk Wipe]]

- [[ws/mitre/techniques/T1561-disk-wipe-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/cipher_exe_s1205|cipher.exe (S1205)]]
- [[kb/mitre/tools/diskpart_s9002|Diskpart (S9002)]]
- [[kb/mitre/tools/rawdisk_s0364|RawDisk (S0364)]]

## Detection

- [DET0137 Detection Strategy for Disk Wipe via Direct Disk Access and Destructive Commands](https://attack.mitre.org/detectionstrategies/DET0137)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0013-user-account-metadata|DC0013 User Account Metadata]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0046-drive-modification|DC0046 Drive Modification]]
- [[kb/mitre/data-components/DC0054-drive-access|DC0054 Drive Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0079-driver-load|DC0079 Driver Load]]

## References

- [erase_cmd_cisco](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref/D_through_E.html#wp3557227463)
- [Novetta Blockbuster Destructive Malware](https://web.archive.org/web/20160303200515/https:/operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Destructive-Malware-Report.pdf)
