---
title: "Communication Through Removable Media"
mitre_id: "T1092"
type: "technique"
stix_id: "attack-pattern--64196062-5210-42c3-9a02-563a0d1797ef"
created: "2017-05-31T21:31:09.379Z"
modified: "2025-10-24T17:48:52.106Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1092"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1092"
    url: "https://attack.mitre.org/techniques/T1092"
  - source_name: "ESET Sednit USBStealer 2014"
    url: "http://www.welivesecurity.com/2014/11/11/sednit-espionage-group-attacking-air-gapped-networks/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/command-and-control"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0011"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0042"
tools: []
---

Adversaries can perform command and control between compromised hosts on potentially disconnected networks using removable media to transfer commands from system to system.([ESET Sednit USBStealer 2014](http://www.welivesecurity.com/2014/11/11/sednit-espionage-group-attacking-air-gapped-networks/)) Both systems would need to be compromised, with the likelihood that an Internet-connected system was compromised first and the second through lateral movement by [[kb/mitre/techniques/T1091-replication-through-removable-media|Replication Through Removable Media]]. Commands and files would be relayed from the disconnected system to the Internet-connected system to which the adversary has direct access.

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1092-communication-through-removable-media|T1092 Communication Through Removable Media]]

- [[ws/mitre/techniques/T1092-communication-through-removable-media-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0090 Cross-host C2 via Removable Media Relay](https://attack.mitre.org/detectionstrategies/DET0090)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0042-drive-creation|DC0042 Drive Creation]]

## References

- [ESET Sednit USBStealer 2014](http://www.welivesecurity.com/2014/11/11/sednit-espionage-group-attacking-air-gapped-networks/)
