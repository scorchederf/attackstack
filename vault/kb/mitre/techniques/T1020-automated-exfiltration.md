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
data_sources: []
data_components: []
tools:
  - "S0363"
  - "S0445"
---

Adversaries may exfiltrate data, such as sensitive documents, through the use of automated processing after being gathered during Collection.(Citation: ESET Gamaredon June 2020) 

When automated exfiltration is used, other exfiltration techniques likely apply as well to transfer the information out of the network, such as [Exfiltration Over C2 Channel](https://attack.mitre.org/techniques/T1041) and [Exfiltration Over Alternative Protocol](https://attack.mitre.org/techniques/T1048).

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1020-automated-exfiltration|T1020 Automated Exfiltration]]

- [[ws/mitre/techniques/T1020-automated-exfiltration-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1020](https://attack.mitre.org/techniques/T1020)
- [ESET Gamaredon June 2020](https://www.welivesecurity.com/2020/06/11/gamaredon-group-grows-its-game/)
