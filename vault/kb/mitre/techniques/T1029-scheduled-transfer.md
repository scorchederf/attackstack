---
title: "Scheduled Transfer"
mitre_id: "T1029"
type: "technique"
stix_id: "attack-pattern--4eeaf8a9-c86b-4954-a663-9555fb406466"
created: "2017-05-31T21:30:34.139Z"
modified: "2025-10-24T17:48:45.522Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1029"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1029"
    url: "https://attack.mitre.org/techniques/T1029"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/exfiltration"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0010"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0005"
  - "DC0032"
  - "DC0078"
  - "DC0082"
tools: []
---

Adversaries may schedule data exfiltration to be performed only at certain times of day or at certain intervals. This could be done to blend traffic patterns with normal activity or availability.

When scheduled exfiltration is used, other exfiltration techniques likely apply as well to transfer the information out of the network, such as [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|Exfiltration Over C2 Channel]] or [[kb/mitre/techniques/T1048-exfiltration-over-alternative-protocol|Exfiltration Over Alternative Protocol]].

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1029-scheduled-transfer|T1029 Scheduled Transfer]]

- [[ws/mitre/techniques/T1029-scheduled-transfer-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0399 Detection Strategy for Scheduled Transfer and Recurrent Exfiltration Patterns](https://attack.mitre.org/detectionstrategies/DET0399)

## Data Components

- [[kb/mitre/data-components/DC0005-scheduled-job-metadata|DC0005 Scheduled Job Metadata]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

None.
