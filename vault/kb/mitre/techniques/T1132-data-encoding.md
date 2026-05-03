---
title: "Data Encoding"
mitre_id: "T1132"
type: "technique"
stix_id: "attack-pattern--cc7b8c4e-9be0-47ca-b0bb-83915ec3ee2f"
created: "2017-05-31T21:31:43.540Z"
modified: "2025-10-24T17:49:23.915Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "Itzik Kotler, SafeBreach"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1132"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1132"
    url: "https://attack.mitre.org/techniques/T1132"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
  - source_name: "Wikipedia Binary-to-text Encoding"
    url: "https://en.wikipedia.org/wiki/Binary-to-text_encoding"
  - source_name: "Wikipedia Character Encoding"
    url: "https://en.wikipedia.org/wiki/Character_encoding"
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
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0032"
  - "DC0064"
  - "DC0082"
  - "DC0085"
tools:
  - "S9003"
  - "S0699"
  - "S0332"
  - "S0633"
---

Adversaries may encode data to make the content of command and control traffic more difficult to detect. Command and control (C2) information can be encoded using a standard data encoding system. Use of data encoding may adhere to existing protocol specifications and includes use of ASCII, Unicode, Base64, MIME, or other binary-to-text and character encoding systems.([Wikipedia Binary-to-text Encoding](https://en.wikipedia.org/wiki/Binary-to-text_encoding)) ([Wikipedia Character Encoding](https://en.wikipedia.org/wiki/Character_encoding)) Some data encoding systems may also result in data compression, such as gzip.

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1132-data-encoding|T1132 Data Encoding]]

- [[ws/mitre/techniques/T1132-data-encoding-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]
- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

- [DET0108 Detection Strategy for Data Encoding in C2 Channels](https://attack.mitre.org/detectionstrategies/DET0108)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Wikipedia Binary-to-text Encoding](https://en.wikipedia.org/wiki/Binary-to-text_encoding)
- [Wikipedia Character Encoding](https://en.wikipedia.org/wiki/Character_encoding)
