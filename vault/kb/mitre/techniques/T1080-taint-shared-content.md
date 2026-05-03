---
title: "Taint Shared Content"
mitre_id: "T1080"
type: "technique"
stix_id: "attack-pattern--246fd3c7-f5e3-466d-8787-4c13d9e3b61c"
created: "2017-05-31T21:31:01.759Z"
modified: "2025-10-24T17:48:32.156Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors:
  - "Michal Dida, ESET"
  - "David Routin"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1080"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1080"
    url: "https://attack.mitre.org/techniques/T1080"
  - source_name: "Retwin Directory Share Pivot"
    url: "https://rewtin.blogspot.ch/2017/11/abusing-user-shares-for-efficient.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/lateral-movement"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0008"
platforms:
  - "Windows"
  - "SaaS"
  - "Linux"
  - "macOS"
  - "Office Suite"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0039"
  - "DC0061"
  - "DC0102"
tools: []
---


Adversaries may deliver payloads to remote systems by adding content to shared storage locations, such as network drives or internal code repositories. Content stored on network drives or in other shared locations may be tainted by adding malicious programs, scripts, or exploit code to otherwise valid files. Once a user opens the shared tainted content, the malicious portion can be executed to run the adversary's code on a remote system. Adversaries may use tainted shared content to move laterally.

A directory share pivot is a variation on this technique that uses several other techniques to propagate malware when users access a shared network directory. It uses [[kb/mitre/techniques/T1547.009-shortcut-modification|Shortcut Modification]] of directory .LNK files that use [[kb/mitre/techniques/T1036-masquerading|Masquerading]] to look like the real directories, which are hidden through [[kb/mitre/techniques/T1564.001-hidden-files-and-directories|Hidden Files and Directories]]. The malicious .LNK-based directories have an embedded command that executes the hidden malware file in the directory and then opens the real intended directory so that the user's expected action still occurs. When used with frequently used network directories, the technique may result in frequent reinfections and broad access to systems and potentially to new and higher privileged accounts. ([Retwin Directory Share Pivot](https://rewtin.blogspot.ch/2017/11/abusing-user-shares-for-efficient.html))

Adversaries may also compromise shared network directories through binary infections by appending or prepending its code to the healthy binary on the shared network directory. The malware may modify the original entry point (OEP) of the healthy binary to ensure that it is executed before the legitimate code. The infection could continue to spread via the newly infected file when it is executed by a remote system. These infections may target both binary and non-binary formats that end with extensions including, but not limited to, .EXE, .DLL, .SCR, .BAT, and/or .VBS.

**Tactics:** [[kb/mitre/tactics/TA0008-lateral-movement|TA0008 Lateral Movement]]  
**Technique:** [[kb/mitre/techniques/T1080-taint-shared-content|T1080 Taint Shared Content]]

- [[ws/mitre/techniques/T1080-taint-shared-content-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0471 Detection of Tainted Content Written to Shared Storage](https://attack.mitre.org/detectionstrategies/DET0471)

## Data Components

- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0102-network-share-access|DC0102 Network Share Access]]

## References

- [Retwin Directory Share Pivot](https://rewtin.blogspot.ch/2017/11/abusing-user-shares-for-efficient.html)
