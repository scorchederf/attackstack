---
title: "Encrypted Channel"
mitre_id: "T1573"
type: "technique"
stix_id: "attack-pattern--b8902400-e6c5-4ba2-95aa-2d35b442b118"
created: "2020-03-16T15:33:01.739Z"
modified: "2025-10-24T17:49:17.042Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1573"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1573"
    url: "https://attack.mitre.org/techniques/T1573"
  - source_name: "SANS Decrypting SSL"
    url: "http://www.sans.org/reading-room/whitepapers/analyst/finding-hidden-threats-decrypting-ssl-34840"
  - source_name: "SEI SSL Inspection Risks"
    url: "https://insights.sei.cmu.edu/cert/2015/03/the-risks-of-ssl-inspection.html"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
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
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0038"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools:
  - "S1155"
  - "S9017"
  - "S0363"
  - "S1144"
  - "S0250"
  - "S0699"
  - "S0192"
  - "S0262"
  - "S0332"
  - "S0633"
  - "S0183"
---

Adversaries may employ an encryption algorithm to conceal command and control traffic rather than relying on any inherent protections provided by a communication protocol. Despite the use of a secure algorithm, these implementations may be vulnerable to reverse engineering if secret keys are encoded and/or generated within malware samples/configuration files.

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1573-encrypted-channel|T1573 Encrypted Channel]]

- [[ws/mitre/techniques/T1573-encrypted-channel-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/covenant_s1155|Covenant (S1155)]]
- [[kb/mitre/tools/dcrat_s9017|DCRAT (S9017)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/frp_s1144|FRP (S1144)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]
- [[kb/mitre/tools/tor_s0183|Tor (S0183)]]

## Detection

- [DET0273 Detection Strategy for Encrypted Channel across OS Platforms](https://attack.mitre.org/detectionstrategies/DET0273)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [SANS Decrypting SSL](http://www.sans.org/reading-room/whitepapers/analyst/finding-hidden-threats-decrypting-ssl-34840)
- [SEI SSL Inspection Risks](https://insights.sei.cmu.edu/cert/2015/03/the-risks-of-ssl-inspection.html)
- [University of Birmingham C2](https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf)
