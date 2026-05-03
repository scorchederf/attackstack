---
title: "Audio Capture"
mitre_id: "T1123"
type: "technique"
stix_id: "attack-pattern--1035cdf2-3e5f-446f-a7a7-e8f6d7925967"
created: "2017-05-31T21:31:34.528Z"
modified: "2025-10-24T17:48:24.702Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1123"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1123"
    url: "https://attack.mitre.org/techniques/T1123"
  - source_name: "ESET Attor Oct 2019"
    url: "https://www.welivesecurity.com/wp-content/uploads/2019/10/ESET_Attor.pdf"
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
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0021"
  - "DC0032"
  - "DC0035"
  - "DC0039"
  - "DC0055"
tools:
  - "S0434"
  - "S0194"
  - "S0192"
  - "S0332"
---

An adversary can leverage a computer's peripheral devices (e.g., microphones and webcams) or applications (e.g., voice and video call services) to capture audio recordings for the purpose of listening into sensitive conversations to gather information.([ESET Attor Oct 2019](https://www.welivesecurity.com/wp-content/uploads/2019/10/ESET_Attor.pdf))

Malware or scripts may be used to interact with the devices through an available API provided by the operating system or an application to capture audio. Audio files may be written to disk and exfiltrated later.

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1123-audio-capture|T1123 Audio Capture]]

- [[ws/mitre/techniques/T1123-audio-capture-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

- [DET0221 Behavioral Detection Strategy for T1123 Audio Capture Across Windows, Linux, macOS](https://attack.mitre.org/detectionstrategies/DET0221)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]

## References

- [ESET Attor Oct 2019](https://www.welivesecurity.com/wp-content/uploads/2019/10/ESET_Attor.pdf)
