---
title: "Fallback Channels"
mitre_id: "T1008"
type: "technique"
stix_id: "attack-pattern--f24faf46-3b26-4dbb-98f2-63460498e433"
created: "2017-05-31T21:30:21.689Z"
modified: "2025-10-24T17:49:35.854Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1008"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/command-and-control"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0011"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
data_sources: []
data_components: []
tools:
  - "S0699"
---

Adversaries may use fallback or alternate communication channels if the primary channel is compromised or inaccessible in order to maintain reliable command and control and to avoid data transfer thresholds.

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1008-fallback-channels|T1008 Fallback Channels]]

- [[ws/mitre/techniques/T1008-fallback-channels-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1008](https://attack.mitre.org/techniques/T1008)
- [University of Birmingham C2](https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf)
