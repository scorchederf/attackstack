---
title: "Inhibit System Recovery"
mitre_id: "T1490"
type: "technique"
stix_id: "attack-pattern--f5d8eed6-48a9-4cdf-a3d7-d1ffa99c3d2a"
created: "2019-04-02T13:54:43.136Z"
modified: "2025-10-24T17:49:37.297Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors:
  - "Yonatan Gotlib, Deep Instinct"
  - "Austin Clark, @c2defense"
  - "Pallavi Sivakumaran, WithSecure"
  - "Joey Lei"
  - "Harjot Shah Singh"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1490"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1490"
    url: "https://attack.mitre.org/techniques/T1490"
  - source_name: "Dark Reading Code Spaces Cyber Attack"
    url: "https://www.darkreading.com/attacks-breaches/code-hosting-service-shuts-down-after-cyber-attack"
  - source_name: "FireEye WannaCry 2017"
    url: "https://www.fireeye.com/blog/threat-research/2017/05/wannacry-malware-profile.html"
  - source_name: "Cybereason"
    url: "https://www.cybereason.com/blog/cybereason-vs.-blackcat-ransomware"
  - source_name: "Talos Olympic Destroyer 2018"
    url: "https://blog.talosintelligence.com/2018/02/olympic-destroyer.html"
  - source_name: "Diskshadow"
    url: "https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskshadow"
  - source_name: "Crytox Ransomware"
    url: "https://www.zscaler.com/blogs/security-research/technical-analysis-crytox-ransomware"
  - source_name: "Rhino Security Labs AWS S3 Ransomware"
    url: "https://rhinosecuritylabs.com/aws/s3-ransomware-part-2-prevention-and-defense/"
  - source_name: "ZDNet Ransomware Backups 2020"
    url: "https://www.zdnet.com/article/ransomware-victims-thought-their-backups-were-safe-they-were-wrong/"
  - source_name: "disable_notif_synology_ransom"
    url: "https://x.com/TheDFIRReport/status/1498657590259109894"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/esxi"
  - "os/iaas"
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
  - "Containers"
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0022"
  - "DC0032"
  - "DC0040"
  - "DC0041"
  - "DC0049"
  - "DC0063"
  - "DC0064"
tools: []
---

Adversaries may delete or remove built-in data and turn off services designed to aid in the recovery of a corrupted system to prevent recovery.([Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html))([FireEye WannaCry 2017](https://www.fireeye.com/blog/threat-research/2017/05/wannacry-malware-profile.html)) This may deny access to available backups and recovery options.

Operating systems may contain features that can help fix corrupted systems, such as a backup catalog, volume shadow copies, and automatic repair features. Adversaries may disable or delete system recovery features to augment the effects of [[kb/mitre/techniques/T1485-data-destruction|Data Destruction]] and [[kb/mitre/techniques/T1486-data-encrypted-for-impact|Data Encrypted for Impact]].([Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html))([FireEye WannaCry 2017](https://www.fireeye.com/blog/threat-research/2017/05/wannacry-malware-profile.html)) Furthermore, adversaries may disable recovery notifications, then corrupt backups.([disable_notif_synology_ransom](https://x.com/TheDFIRReport/status/1498657590259109894))

A number of native Windows utilities have been used by adversaries to disable or delete system recovery features:

* `vssadmin.exe` can be used to delete all volume shadow copies on a system - `vssadmin.exe delete shadows /all /quiet`
* [[kb/mitre/techniques/T1047-windows-management-instrumentation|Windows Management Instrumentation]] can be used to delete volume shadow copies - `wmic shadowcopy delete`
* `wbadmin.exe` can be used to delete the Windows Backup Catalog - `wbadmin.exe delete catalog -quiet`
* `bcdedit.exe` can be used to disable automatic Windows recovery features by modifying boot configuration data - `bcdedit.exe /set {default} bootstatuspolicy ignoreallfailures & bcdedit /set {default} recoveryenabled no`
* `REAgentC.exe` can be used to disable Windows Recovery Environment (WinRE) repair/recovery options of an infected system
* `diskshadow.exe` can be used to delete all volume shadow copies on a system - `diskshadow delete shadows all` ([Diskshadow](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskshadow)) ([Crytox Ransomware](https://www.zscaler.com/blogs/security-research/technical-analysis-crytox-ransomware))

On network devices, adversaries may leverage [[kb/mitre/techniques/T1561-disk-wipe|Disk Wipe]] to delete backup firmware images and reformat the file system, then [[kb/mitre/techniques/T1529-system-shutdown-reboot|System Shutdown/Reboot]] to reload the device. Together this activity may leave network devices completely inoperable and inhibit recovery operations.

On ESXi servers, adversaries may delete or encrypt snapshots of virtual machines to support [[kb/mitre/techniques/T1486-data-encrypted-for-impact|Data Encrypted for Impact]], preventing them from being leveraged as backups (e.g., via ` vim-cmd vmsvc/snapshot.removeall`).([Cybereason](https://www.cybereason.com/blog/cybereason-vs.-blackcat-ransomware))

Adversaries may also delete “online” backups that are connected to their network – whether via network storage media or through folders that sync to cloud services.([ZDNet Ransomware Backups 2020](https://www.zdnet.com/article/ransomware-victims-thought-their-backups-were-safe-they-were-wrong/)) In cloud environments, adversaries may disable versioning and backup policies and delete snapshots, database backups, machine images, and prior versions of objects designed to be used in disaster recovery scenarios.([Dark Reading Code Spaces Cyber Attack](https://www.darkreading.com/attacks-breaches/code-hosting-service-shuts-down-after-cyber-attack))([Rhino Security Labs AWS S3 Ransomware](https://rhinosecuritylabs.com/aws/s3-ransomware-part-2-prevention-and-defense/))

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1490-inhibit-system-recovery|T1490 Inhibit System Recovery]]

- [[ws/mitre/techniques/T1490-inhibit-system-recovery-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0329 Behavioral Detection for T1490 - Inhibit System Recovery](https://attack.mitre.org/detectionstrategies/DET0329)

## Data Components

- [[kb/mitre/data-components/DC0022-cloud-storage-deletion|DC0022 Cloud Storage Deletion]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0040-file-deletion|DC0040 File Deletion]]
- [[kb/mitre/data-components/DC0041-service-metadata|DC0041 Service Metadata]]
- [[kb/mitre/data-components/DC0049-snapshot-deletion|DC0049 Snapshot Deletion]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Dark Reading Code Spaces Cyber Attack](https://www.darkreading.com/attacks-breaches/code-hosting-service-shuts-down-after-cyber-attack)
- [FireEye WannaCry 2017](https://www.fireeye.com/blog/threat-research/2017/05/wannacry-malware-profile.html)
- [Cybereason](https://www.cybereason.com/blog/cybereason-vs.-blackcat-ransomware)
- [Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html)
- [Diskshadow](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/diskshadow)
- [Crytox Ransomware](https://www.zscaler.com/blogs/security-research/technical-analysis-crytox-ransomware)
- [Rhino Security Labs AWS S3 Ransomware](https://rhinosecuritylabs.com/aws/s3-ransomware-part-2-prevention-and-defense/)
- [ZDNet Ransomware Backups 2020](https://www.zdnet.com/article/ransomware-victims-thought-their-backups-were-safe-they-were-wrong/)
- [disable_notif_synology_ransom](https://x.com/TheDFIRReport/status/1498657590259109894)
