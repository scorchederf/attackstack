---
title: "Data from Removable Media"
mitre_id: "T1025"
type: "technique"
stix_id: "attack-pattern--1b7ba276-eedc-4951-a762-0ceea2c030ec"
created: "2017-05-31T21:30:31.584Z"
modified: "2025-10-24T17:48:28.431Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "William Cain"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1025"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
data_sources: []
data_components: []
tools: []
---

Adversaries may search connected removable media on computers they have compromised to find files of interest. Sensitive data can be collected from any removable media (optical disk drive, USB memory, etc.) connected to the compromised system prior to Exfiltration. Interactive command shells may be in use, and common functionality within [cmd](https://attack.mitre.org/software/S0106) may be used to gather information. 

Some adversaries may also use [Automated Collection](https://attack.mitre.org/techniques/T1119) on removable media.

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1025-data-from-removable-media|T1025 Data from Removable Media]]

- [[ws/mitre/techniques/T1025-data-from-removable-media-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1025](https://attack.mitre.org/techniques/T1025)
