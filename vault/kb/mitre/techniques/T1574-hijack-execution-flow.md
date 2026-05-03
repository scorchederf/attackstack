---
title: "Hijack Execution Flow"
mitre_id: "T1574"
type: "technique"
stix_id: "attack-pattern--aedfca76-3b30-4866-b2aa-0f1d7fd1e4b6"
created: "2020-03-12T20:38:12.465Z"
modified: "2026-04-20T21:18:17.156Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1574"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1574"
    url: "https://attack.mitre.org/techniques/T1574"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/execution"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
  - "TA0005"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0039"
  - "DC0041"
  - "DC0061"
  - "DC0063"
tools:
  - "S1063"
  - "S0363"
  - "S0194"
---

Adversaries may execute their own malicious payloads by hijacking the way operating systems run programs. Hijacking execution flow can be for the purposes of persistence, since this hijacked execution may reoccur over time. Adversaries may also use these mechanisms to elevate privileges or evade defenses, such as application control or other restrictions on execution.

There are many ways an adversary may hijack the flow of execution, including by manipulating how the operating system locates programs to be executed. How the operating system locates libraries to be used by a program can also be intercepted. Locations where the operating system looks for programs/resources, such as file directories and in the case of Windows the Registry, could also be poisoned to include malicious payloads.

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]], [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1574-hijack-execution-flow|T1574 Hijack Execution Flow]]

- [[ws/mitre/techniques/T1574-hijack-execution-flow-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]

## Detection

- [DET0218 Detection Strategy for Hijack Execution Flow across OS platforms.](https://attack.mitre.org/detectionstrategies/DET0218)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0041-service-metadata|DC0041 Service Metadata]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]

## References

None.
