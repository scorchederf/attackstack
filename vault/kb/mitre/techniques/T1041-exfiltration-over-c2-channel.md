---
title: "Exfiltration Over C2 Channel"
mitre_id: "T1041"
type: "technique"
stix_id: "attack-pattern--92d7da27-2d91-488e-a00c-059dc162766d"
created: "2017-05-31T21:30:41.804Z"
modified: "2025-10-24T17:49:06.675Z"
version: "2.3"
domains:
  - "enterprise-attack"
contributors:
  - "William Cain"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1041"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1041"
    url: "https://attack.mitre.org/techniques/T1041"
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
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0055"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools:
  - "S0363"
  - "S0434"
  - "S1050"
  - "S0192"
  - "S0445"
  - "S0692"
  - "S0633"
---

Adversaries may steal data by exfiltrating it over an existing command and control channel. Stolen data is encoded into the normal communications channel using the same protocol as command and control communications.

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|T1041 Exfiltration Over C2 Channel]]

- [[ws/mitre/techniques/T1041-exfiltration-over-c2-channel-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

- [DET0348 Detection Strategy for Exfiltration Over C2 Channel](https://attack.mitre.org/detectionstrategies/DET0348)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [University of Birmingham C2](https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf)
