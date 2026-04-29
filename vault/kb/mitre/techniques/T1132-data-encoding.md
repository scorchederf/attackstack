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
  - "S9003"
  - "S0699"
---

Adversaries may encode data to make the content of command and control traffic more difficult to detect. Command and control (C2) information can be encoded using a standard data encoding system. Use of data encoding may adhere to existing protocol specifications and includes use of ASCII, Unicode, Base64, MIME, or other binary-to-text and character encoding systems.(Citation: Wikipedia Binary-to-text Encoding) (Citation: Wikipedia Character Encoding) Some data encoding systems may also result in data compression, such as gzip.

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1132-data-encoding|T1132 Data Encoding]]

- [[ws/mitre/techniques/T1132-data-encoding-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]
- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1132](https://attack.mitre.org/techniques/T1132)
- [University of Birmingham C2](https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf)
- [Wikipedia Binary-to-text Encoding](https://en.wikipedia.org/wiki/Binary-to-text_encoding)
- [Wikipedia Character Encoding](https://en.wikipedia.org/wiki/Character_encoding)
