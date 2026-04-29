---
title: "Exfiltration Over Physical Medium"
mitre_id: "T1052"
type: "technique"
stix_id: "attack-pattern--e6415f09-df0e-48de-9aba-928c902b7549"
created: "2017-05-31T21:30:46.461Z"
modified: "2025-10-24T17:49:32.547Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "William Cain"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1052"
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
data_sources: []
data_components: []
tools: []
---

Adversaries may attempt to exfiltrate data via a physical medium, such as a removable drive. In certain circumstances, such as an air-gapped network compromise, exfiltration could occur via a physical medium or device introduced by a user. Such media could be an external hard drive, USB drive, cellular phone, MP3 player, or other removable storage and processing device. The physical medium or device could be used as the final exfiltration point or to hop between otherwise disconnected systems.

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1052-exfiltration-over-physical-medium|T1052 Exfiltration Over Physical Medium]]

- [[ws/mitre/techniques/T1052-exfiltration-over-physical-medium-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1052](https://attack.mitre.org/techniques/T1052)
