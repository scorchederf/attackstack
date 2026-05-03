---
title: "Modify System Image"
mitre_id: "T1601"
type: "technique"
stix_id: "attack-pattern--ae7f3575-0a5e-427e-991b-fe03ad44c754"
created: "2020-10-19T19:42:19.740Z"
modified: "2026-04-16T20:07:53.013Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1601"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1601"
    url: "https://attack.mitre.org/techniques/T1601"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/network-devices"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "Network Devices"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0061"
  - "DC0064"
tools: []
---

Adversaries may make changes to the operating system of embedded network devices to weaken defenses and provide new capabilities for themselves.  On such devices, the operating systems are typically monolithic and most of the device functionality and capabilities are contained within a single file.

To change the operating system, the adversary typically only needs to affect this one file, replacing or modifying it.  This can either be done live in memory during system runtime for immediate effect, or in storage to implement the change on the next boot of the network device.

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1601-modify-system-image|T1601 Modify System Image]]

- [[ws/mitre/techniques/T1601-modify-system-image-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0170 Detection Strategy for Modify System Image on Network Devices](https://attack.mitre.org/detectionstrategies/DET0170)

## Data Components

- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

None.
