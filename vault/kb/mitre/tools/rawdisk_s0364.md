---
title: "RawDisk"
mitre_id: "S0364"
type: "tool"
stix_id: "tool--3ffbdc1f-d2bf-41ab-91a2-c7b857e98079"
created: "2019-03-25T12:30:40.919Z"
modified: "2024-11-17T19:51:16.652Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0364"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0364"
    url: "https://attack.mitre.org/software/S0364"
  - source_name: "EldoS RawDisk ITpro"
    url: "https://www.itprotoday.com/windows-78/eldos-provides-raw-disk-access-vista-and-xp"
  - source_name: "Novetta Blockbuster Destructive Malware"
    url: "https://web.archive.org/web/20160303200515/https:/operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Destructive-Malware-Report.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "RawDisk"
platforms:
  - "Windows"
techniques:
  - "T1485"
  - "T1561.001"
  - "T1561.002"
---

[[kb/mitre/tools/rawdisk_s0364|RawDisk]] is a legitimate commercial driver from the EldoS Corporation that is used for interacting with files, disks, and partitions. The driver allows for direct modification of data on a local computer's hard drive. In some cases, the tool can enact these raw disk modifications from user-mode processes, circumventing Windows operating system security features.([EldoS RawDisk ITpro](https://www.itprotoday.com/windows-78/eldos-provides-raw-disk-access-vista-and-xp))([Novetta Blockbuster Destructive Malware](https://web.archive.org/web/20160303200515/https:/operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Destructive-Malware-Report.pdf))

- [[ws/mitre/tools/rawdisk_s0364-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1485-data-destruction|T1485 Data Destruction]]
- [[kb/mitre/techniques/T1561.001-disk-content-wipe|T1561.001 Disk Content Wipe]]
- [[kb/mitre/techniques/T1561.002-disk-structure-wipe|T1561.002 Disk Structure Wipe]]

## References

- [EldoS RawDisk ITpro](https://www.itprotoday.com/windows-78/eldos-provides-raw-disk-access-vista-and-xp)
- [Novetta Blockbuster Destructive Malware](https://web.archive.org/web/20160303200515/https:/operationblockbuster.com/wp-content/uploads/2016/02/Operation-Blockbuster-Destructive-Malware-Report.pdf)
