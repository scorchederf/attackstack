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

Adversaries may attempt to exfiltrate data over a different network medium than the command and control channel. If the command and control network is a wired Internet connection, the exfiltration may occur, for example, over a WiFi connection, modem, cellular data connection, Bluetooth, or another radio frequency (RF) channel.

Adversaries may choose to do this if they have sufficient access or proximity, and the connection might not be secured or defended as well as the primary Internet-connected channel because it is not routed through the same enterprise network.

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1011-exfiltration-over-other-network-medium|T1011 Exfiltration Over Other Network Medium]]

- [[ws/mitre/techniques/T1011-exfiltration-over-other-network-medium-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1011](https://attack.mitre.org/techniques/T1011)
