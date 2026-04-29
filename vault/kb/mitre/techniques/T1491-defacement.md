---
title: "Defacement"
mitre_id: "T1491"
type: "technique"
stix_id: "attack-pattern--5909f20f-3c39-4795-be06-ef1ea40d350b"
created: "2019-04-08T17:51:41.390Z"
modified: "2025-10-24T17:48:49.761Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1491"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "Windows"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "ESXi"
data_sources: []
data_components: []
tools: []
---

Adversaries may modify visual content available internally or externally to an enterprise network, thus affecting the integrity of the original content. Reasons for [Defacement](https://attack.mitre.org/techniques/T1491) include delivering messaging, intimidation, or claiming (possibly false) credit for an intrusion. Disturbing or offensive images may be used as a part of [Defacement](https://attack.mitre.org/techniques/T1491) in order to cause user discomfort, or to pressure compliance with accompanying messages. 


**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1491-defacement|T1491 Defacement]]

- [[ws/mitre/techniques/T1491-defacement-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1491](https://attack.mitre.org/techniques/T1491)
