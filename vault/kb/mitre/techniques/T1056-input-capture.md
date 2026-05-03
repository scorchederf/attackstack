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
external_references:
  - source_name: "mitre-attack"
    external_id: "T1056"
    url: "https://attack.mitre.org/techniques/T1056"
  - source_name: "Adventures of a Keystroke"
    url: "http://opensecuritytraining.info/Keylogging_files/The%20Adventures%20of%20a%20Keystroke.pdf"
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
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0021"
  - "DC0032"
  - "DC0034"
  - "DC0035"
  - "DC0055"
  - "DC0061"
  - "DC0082"
  - "DC0085"
tools:
  - "S1087"
  - "S9017"
  - "S0363"
  - "S0434"
  - "S1131"
  - "S1050"
  - "S0378"
  - "S0194"
  - "S0192"
  - "S0262"
  - "S0332"
  - "S0692"
---

Adversaries may use methods of capturing user input to obtain credentials or collect information. During normal system usage, users often provide credentials to various different locations, such as login pages/portals or system dialog boxes. Input capture mechanisms may be transparent to the user (e.g. [[kb/mitre/techniques/T1056.004-credential-api-hooking|Credential API Hooking]]) or rely on deceiving the user into providing input into what they believe to be a genuine service (e.g. [[kb/mitre/techniques/T1056.003-web-portal-capture|Web Portal Capture]]).

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]], [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1056-input-capture|T1056 Input Capture]]

- [[ws/mitre/techniques/T1056-input-capture-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/dcrat_s9017|DCRAT (S9017)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/nppspy_s1131|NPPSPY (S1131)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0102 Behavioral Detection of Input Capture Across Platforms](https://attack.mitre.org/detectionstrategies/DET0102)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Adventures of a Keystroke](http://opensecuritytraining.info/Keylogging_files/The%20Adventures%20of%20a%20Keystroke.pdf)
