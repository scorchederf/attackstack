---
title: "Exfiltration Over Other Network Medium"
mitre_id: "T1011"
type: "technique"
stix_id: "attack-pattern--51ea26b1-ff1e-4faa-b1a0-1114cd298c87"
created: "2017-05-31T21:30:25.159Z"
modified: "2025-10-24T17:48:47.042Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Itzik Kotler, SafeBreach"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1011"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1011"
    url: "https://attack.mitre.org/techniques/T1011"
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
  - "DC0018"
  - "DC0032"
  - "DC0039"
  - "DC0064"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools: []
---

Adversaries may attempt to exfiltrate data over a different network medium than the command and control channel. If the command and control network is a wired Internet connection, the exfiltration may occur, for example, over a WiFi connection, modem, cellular data connection, Bluetooth, or another radio frequency (RF) channel.

Adversaries may choose to do this if they have sufficient access or proximity, and the connection might not be secured or defended as well as the primary Internet-connected channel because it is not routed through the same enterprise network.

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1011-exfiltration-over-other-network-medium|T1011 Exfiltration Over Other Network Medium]]

- [[ws/mitre/techniques/T1011-exfiltration-over-other-network-medium-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0077 Detection of Exfiltration Over Alternate Network Interfaces](https://attack.mitre.org/detectionstrategies/DET0077)

## Data Components

- [[kb/mitre/data-components/DC0018-host-status|DC0018 Host Status]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

None.
