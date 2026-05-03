---
title: "Peripheral Device Discovery"
mitre_id: "T1120"
type: "technique"
stix_id: "attack-pattern--348f1eef-964b-4eb6-bb53-69b3dcb0c643"
created: "2017-05-31T21:31:28.471Z"
modified: "2025-10-24T17:48:37.563Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1120"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1120"
    url: "https://attack.mitre.org/techniques/T1120"
  - source_name: "Peripheral Discovery Linux"
    url: "https://linuxhint.com/list-usb-devices-linux/"
  - source_name: "Peripheral Discovery macOS"
    url: "https://ss64.com/osx/system_profiler.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0035"
  - "DC0054"
  - "DC0055"
tools: []
---

Adversaries may attempt to gather information about attached peripheral devices and components connected to a computer system.([Peripheral Discovery Linux](https://linuxhint.com/list-usb-devices-linux/))([Peripheral Discovery macOS](https://ss64.com/osx/system_profiler.html)) Peripheral devices could include auxiliary resources that support a variety of functionalities such as keyboards, printers, cameras, smart card readers, or removable storage. The information may be used to enhance their awareness of the system and network environment or may be used for further actions.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1120-peripheral-device-discovery|T1120 Peripheral Device Discovery]]

- [[ws/mitre/techniques/T1120-peripheral-device-discovery-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0491 Peripheral Device Enumeration via System Utilities and API Calls](https://attack.mitre.org/detectionstrategies/DET0491)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0054-drive-access|DC0054 Drive Access]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]

## References

- [Peripheral Discovery Linux](https://linuxhint.com/list-usb-devices-linux/)
- [Peripheral Discovery macOS](https://ss64.com/osx/system_profiler.html)
