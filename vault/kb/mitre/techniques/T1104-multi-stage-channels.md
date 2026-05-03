---
title: "Multi-Stage Channels"
mitre_id: "T1104"
type: "technique"
stix_id: "attack-pattern--84e02621-8fdf-470f-bd58-993bb6a89d91"
created: "2017-05-31T21:31:15.935Z"
modified: "2025-10-24T17:49:03.646Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1104"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1104"
    url: "https://attack.mitre.org/techniques/T1104"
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
  - "Linux"
  - "macOS"
  - "Windows"
  - "ESXi"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0078"
  - "DC0082"
tools: []
---

Adversaries may create multiple stages for command and control that are employed under different conditions or for certain functions. Use of multiple stages may obfuscate the command and control channel to make detection more difficult.

Remote access tools will call back to the first-stage command and control server for instructions. The first stage may have automated capabilities to collect basic host information, update tools, and upload additional files. A second remote access tool (RAT) could be uploaded at that point to redirect the host to the second-stage command and control server. The second stage will likely be more fully featured and allow the adversary to interact with the system through a reverse shell and additional RAT features.

The different stages will likely be hosted separately with no overlapping infrastructure. The loader may also have backup first-stage callbacks or [[kb/mitre/techniques/T1008-fallback-channels|Fallback Channels]] in case the original first-stage communication path is discovered and blocked.

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1104-multi-stage-channels|T1104 Multi-Stage Channels]]

- [[ws/mitre/techniques/T1104-multi-stage-channels-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0228 Detect Multi-Stage Command and Control Channels](https://attack.mitre.org/detectionstrategies/DET0228)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

None.
