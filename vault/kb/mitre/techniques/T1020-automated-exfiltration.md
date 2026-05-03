---
title: "Automated Exfiltration"
mitre_id: "T1020"
type: "technique"
stix_id: "attack-pattern--774a3188-6ba9-4dc4-879d-d54ee48a5ce9"
created: "2017-05-31T21:30:29.458Z"
modified: "2025-10-24T17:48:58.340Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "ExtraHop"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1020"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1020"
    url: "https://attack.mitre.org/techniques/T1020"
  - source_name: "ESET Gamaredon June 2020"
    url: "https://www.welivesecurity.com/2020/06/11/gamaredon-group-grows-its-game/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/exfiltration"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0010"
platforms:
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0001"
  - "DC0032"
  - "DC0082"
tools:
  - "S0363"
  - "S0445"
---

Adversaries may exfiltrate data, such as sensitive documents, through the use of automated processing after being gathered during Collection.([ESET Gamaredon June 2020](https://www.welivesecurity.com/2020/06/11/gamaredon-group-grows-its-game/)) 

When automated exfiltration is used, other exfiltration techniques likely apply as well to transfer the information out of the network, such as [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|Exfiltration Over C2 Channel]] and [[kb/mitre/techniques/T1048-exfiltration-over-alternative-protocol|Exfiltration Over Alternative Protocol]].

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1020-automated-exfiltration|T1020 Automated Exfiltration]]

- [[ws/mitre/techniques/T1020-automated-exfiltration-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]

## Detection

- [DET0397 Automated Exfiltration Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0397)

## Data Components

- [[kb/mitre/data-components/DC0001-scheduled-job-creation|DC0001 Scheduled Job Creation]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [ESET Gamaredon June 2020](https://www.welivesecurity.com/2020/06/11/gamaredon-group-grows-its-game/)
