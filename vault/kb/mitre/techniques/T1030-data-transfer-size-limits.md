---
title: "Data Transfer Size Limits"
mitre_id: "T1030"
type: "technique"
stix_id: "attack-pattern--c3888c54-775d-4b2f-b759-75a2ececcbfd"
created: "2017-05-31T21:30:34.523Z"
modified: "2025-10-24T17:49:20.770Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1030"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1030"
    url: "https://attack.mitre.org/techniques/T1030"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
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
  - "ESXi"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0078"
  - "DC0082"
tools:
  - "S0699"
  - "S1040"
---

An adversary may exfiltrate data in fixed size chunks instead of whole files or limit packet sizes below certain thresholds. This approach may be used to avoid triggering network data transfer threshold alerts.

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1030-data-transfer-size-limits|T1030 Data Transfer Size Limits]]

- [[ws/mitre/techniques/T1030-data-transfer-size-limits-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]
- [[kb/mitre/tools/rclone_s1040|Rclone (S1040)]]

## Detection

- [DET0213 Detection Strategy for Data Transfer Size Limits and Chunked Exfiltration](https://attack.mitre.org/detectionstrategies/DET0213)

## Data Components

- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [University of Birmingham C2](https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf)
