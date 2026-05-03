---
title: "Diskpart"
mitre_id: "S9002"
type: "tool"
stix_id: "tool--080f872e-f1a3-4d42-bb00-9eb55949f6a9"
created: "2026-01-26T18:36:33.410Z"
modified: "2026-04-23T02:11:05.517Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Liran Ravich, CardinalOps"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S9002"
external_references:
  - source_name: "mitre-attack"
    external_id: "S9002"
    url: "https://attack.mitre.org/software/S9002"
  - source_name: "Microsoft_diskpart_Feb2023"
    url: "https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskpart"
  - source_name: "Trendmicro_RansomHub_Dec2024"
    url: "https://www.trendmicro.com/vinfo/us/security/news/ransomware-spotlight/ransomware-spotlight-ransomhub"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Diskpart"
platforms:
  - "Windows"
techniques:
  - "T1059.003"
  - "T1082"
  - "T1083"
  - "T1222.001"
  - "T1561.002"
---

[[kb/mitre/tools/diskpart_s9002|Diskpart]] is a Windows command-line utility that is used to manage the computer’s drives, which includes disks, partitions, volumes and virtual hard disks.([Microsoft_diskpart_Feb2023](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskpart))  

Adversaries may abuse [[kb/mitre/tools/diskpart_s9002|Diskpart]] to perform discovery and destructive actions on a system’s storage. For example, adversaries have been observed using [[kb/mitre/tools/diskpart_s9002|Diskpart]] to conduct [[kb/mitre/tactics/TA0007-discovery|Discovery]] techniques to enumerate disks and volumes to gather information about the host environment, and to execute commands such as `clean all` to remove partition information and overwrite data across disks, resulting in data destruction.([Trendmicro_RansomHub_Dec2024](https://www.trendmicro.com/vinfo/us/security/news/ransomware-spotlight/ransomware-spotlight-ransomhub))

- [[ws/mitre/tools/diskpart_s9002-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1222.001-windows-permissions|T1222.001 Windows Permissions]]
- [[kb/mitre/techniques/T1561.002-disk-structure-wipe|T1561.002 Disk Structure Wipe]]

## References

- [Microsoft_diskpart_Feb2023](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskpart)
- [Trendmicro_RansomHub_Dec2024](https://www.trendmicro.com/vinfo/us/security/news/ransomware-spotlight/ransomware-spotlight-ransomhub)
