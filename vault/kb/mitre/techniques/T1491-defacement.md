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
external_references:
  - source_name: "mitre-attack"
    external_id: "T1491"
    url: "https://attack.mitre.org/techniques/T1491"
generated_by: "attackstack build.py"
tags:
  - "cia/integrity"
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
x_mitre_impact_type:
  - "Integrity"
data_sources: []
data_components:
  - "DC0025"
  - "DC0032"
  - "DC0038"
  - "DC0039"
  - "DC0061"
  - "DC0085"
tools:
  - "S0332"
---

Adversaries may modify visual content available internally or externally to an enterprise network, thus affecting the integrity of the original content. Reasons for [[kb/mitre/techniques/T1491-defacement|Defacement]] include delivering messaging, intimidation, or claiming (possibly false) credit for an intrusion. Disturbing or offensive images may be used as a part of [[kb/mitre/techniques/T1491-defacement|Defacement]] in order to cause user discomfort, or to pressure compliance with accompanying messages. 


**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1491-defacement|T1491 Defacement]]

- [[ws/mitre/techniques/T1491-defacement-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

- [DET0238 Defacement via File and Web Content Modification Across Platforms](https://attack.mitre.org/detectionstrategies/DET0238)

## Data Components

- [[kb/mitre/data-components/DC0025-cloud-storage-access|DC0025 Cloud Storage Access]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

None.
