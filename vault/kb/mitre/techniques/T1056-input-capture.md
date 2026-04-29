---
title: "Input Capture"
mitre_id: "T1056"
type: "technique"
stix_id: "attack-pattern--bb5a00de-e086-4859-a231-fa793f6797e2"
created: "2017-05-31T21:30:48.323Z"
modified: "2025-10-24T17:49:17.884Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "John Lambert, Microsoft Threat Intelligence Center"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1056"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/collection"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
  - "TA0009"
platforms:
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
data_sources: []
data_components: []
tools:
  - "S1131"
---

Adversaries may use methods of capturing user input to obtain credentials or collect information. During normal system usage, users often provide credentials to various different locations, such as login pages/portals or system dialog boxes. Input capture mechanisms may be transparent to the user (e.g. [Credential API Hooking](https://attack.mitre.org/techniques/T1056/004)) or rely on deceiving the user into providing input into what they believe to be a genuine service (e.g. [Web Portal Capture](https://attack.mitre.org/techniques/T1056/003)).

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]], [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1056-input-capture|T1056 Input Capture]]

- [[ws/mitre/techniques/T1056-input-capture-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/nppspy_s1131|NPPSPY (S1131)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1056](https://attack.mitre.org/techniques/T1056)
- [Adventures of a Keystroke](http://opensecuritytraining.info/Keylogging_files/The%20Adventures%20of%20a%20Keystroke.pdf)
