---
title: "Lateral Tool Transfer"
mitre_id: "T1570"
type: "technique"
stix_id: "attack-pattern--bf90d72c-c00b-45e3-b3aa-68560560d4c5"
created: "2020-03-11T21:01:00.959Z"
modified: "2025-10-24T17:49:19.137Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Shailesh Tiwary (Indian Army)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1570"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1570"
    url: "https://attack.mitre.org/techniques/T1570"
  - source_name: "Dropbox Malware Sync"
    url: "https://www.technologyreview.com/2013/08/21/83143/dropbox-and-similar-services-can-sync-malware/"
  - source_name: "Unit42 LockerGoga 2019"
    url: "https://unit42.paloaltonetworks.com/born-this-way-origins-of-lockergoga/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/lateral-movement"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0008"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0059"
  - "DC0064"
  - "DC0102"
tools:
  - "S0190"
  - "S0106"
  - "S0404"
  - "S0361"
  - "S0095"
  - "S0357"
  - "S0029"
---

Adversaries may transfer tools or other files between systems in a compromised environment. Once brought into the victim environment (i.e., [[kb/mitre/techniques/T1105-ingress-tool-transfer|Ingress Tool Transfer]]) files may then be copied from one system to another to stage adversary tools or other files over the course of an operation.

Adversaries may copy files between internal victim systems to support lateral movement using inherent file sharing protocols such as file sharing over [[kb/mitre/techniques/T1021.002-smb-windows-admin-shares|SMB/Windows Admin Shares]] to connected network shares or with authenticated connections via [[kb/mitre/techniques/T1021.001-remote-desktop-protocol|Remote Desktop Protocol]].([Unit42 LockerGoga 2019](https://unit42.paloaltonetworks.com/born-this-way-origins-of-lockergoga/))

Files can also be transferred using native or otherwise present tools on the victim system, such as scp, rsync, curl, sftp, and [[kb/mitre/tools/ftp_s0095|ftp]]. In some cases, adversaries may be able to leverage [[kb/mitre/techniques/T1102-web-service|Web Service]]s such as Dropbox or OneDrive to copy files from one machine to another via shared, automatically synced folders.([Dropbox Malware Sync](https://www.technologyreview.com/2013/08/21/83143/dropbox-and-similar-services-can-sync-malware/))

**Tactics:** [[kb/mitre/tactics/TA0008-lateral-movement|TA0008 Lateral Movement]]  
**Technique:** [[kb/mitre/techniques/T1570-lateral-tool-transfer|T1570 Lateral Tool Transfer]]

- [[ws/mitre/techniques/T1570-lateral-tool-transfer-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/bitsadmin_s0190|BITSAdmin (S0190)]]
- [[kb/mitre/tools/cmd_s0106|cmd (S0106)]]
- [[kb/mitre/tools/esentutl_s0404|esentutl (S0404)]]
- [[kb/mitre/tools/expand_s0361|Expand (S0361)]]
- [[kb/mitre/tools/ftp_s0095|ftp (S0095)]]
- [[kb/mitre/tools/impacket_s0357|Impacket (S0357)]]
- [[kb/mitre/tools/psexec_s0029|PsExec (S0029)]]

## Detection

- [DET0183 Detection Strategy for Lateral Tool Transfer across OS platforms](https://attack.mitre.org/detectionstrategies/DET0183)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0102-network-share-access|DC0102 Network Share Access]]

## References

- [Dropbox Malware Sync](https://www.technologyreview.com/2013/08/21/83143/dropbox-and-similar-services-can-sync-malware/)
- [Unit42 LockerGoga 2019](https://unit42.paloaltonetworks.com/born-this-way-origins-of-lockergoga/)
