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
data_sources: []
data_components: []
tools:
  - "S0190"
  - "S0106"
  - "S0404"
  - "S0361"
  - "S0095"
  - "S0357"
  - "S0029"
---

Adversaries may transfer tools or other files between systems in a compromised environment. Once brought into the victim environment (i.e., [Ingress Tool Transfer](https://attack.mitre.org/techniques/T1105)) files may then be copied from one system to another to stage adversary tools or other files over the course of an operation.

Adversaries may copy files between internal victim systems to support lateral movement using inherent file sharing protocols such as file sharing over [SMB/Windows Admin Shares](https://attack.mitre.org/techniques/T1021/002) to connected network shares or with authenticated connections via [Remote Desktop Protocol](https://attack.mitre.org/techniques/T1021/001).(Citation: Unit42 LockerGoga 2019)

Files can also be transferred using native or otherwise present tools on the victim system, such as scp, rsync, curl, sftp, and [ftp](https://attack.mitre.org/software/S0095). In some cases, adversaries may be able to leverage [Web Service](https://attack.mitre.org/techniques/T1102)s such as Dropbox or OneDrive to copy files from one machine to another via shared, automatically synced folders.(Citation: Dropbox Malware Sync)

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

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1570](https://attack.mitre.org/techniques/T1570)
- [Dropbox Malware Sync](https://www.technologyreview.com/2013/08/21/83143/dropbox-and-similar-services-can-sync-malware/)
- [Unit42 LockerGoga 2019](https://unit42.paloaltonetworks.com/born-this-way-origins-of-lockergoga/)
