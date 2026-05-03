---
title: "Delay Execution"
mitre_id: "T1678"
type: "technique"
stix_id: "attack-pattern--a1df809c-7d0e-459f-8fe5-25474bab770b"
created: "2025-09-24T18:03:15.021Z"
modified: "2026-04-15T19:57:37.301Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Deloitte Threat Library Team"
  - "Jeff Felling, Red Canary"
  - "Jorge Orchilles, SCYTHE"
  - "Ruben Dodge, @shotgunner101"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1678"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1678"
    url: "https://attack.mitre.org/techniques/T1678"
  - source_name: "Joe Sec Nymaim"
    url: "https://www.joesecurity.org/blog/3660886847485093803"
  - source_name: "Joe Sec Trickbot"
    url: "https://www.joesecurity.org/blog/498839998833561473"
  - source_name: "Revil Independence Day"
    url: "https://news.sophos.com/en-us/2021/07/04/independence-day-revil-uses-supply-chain-exploit-to-attack-hundreds-of-businesses/"
  - source_name: "Netskope Nitol"
    url: "https://www.netskope.com/blog/nitol-botnet-makes-resurgence-evasive-sandbox-analysis-technique"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0029"
  - "DC0032"
tools: []
---

Adversaries may employ various time-based methods to evade detection and analysis. These techniques often exploit system clocks, delays, or timing mechanisms to obscure malicious activity, blend in with benign activity, and avoid scrutiny. Adversaries can perform this behavior within virtualization/sandbox environments or natively on host systems. 

Adversaries may utilize programmatic `sleep` commands or native system scheduling functionality, for example [[kb/mitre/techniques/T1053-scheduled-task-job|Scheduled Task/Job]]. Benign commands or other operations may also be used to delay malware execution or ensure prior commands have had time to execute properly. Loops or otherwise needless repetitions of commands, such as `ping`, may be used to delay malware execution and potentially exceed time thresholds of automated analysis environments.([Revil Independence Day](https://news.sophos.com/en-us/2021/07/04/independence-day-revil-uses-supply-chain-exploit-to-attack-hundreds-of-businesses/))([Netskope Nitol](https://www.netskope.com/blog/nitol-botnet-makes-resurgence-evasive-sandbox-analysis-technique)) Another variation, commonly referred to as API hammering, involves making various calls to Native API functions in order to delay execution (while also potentially overloading analysis environments with junk data).([Joe Sec Nymaim](https://www.joesecurity.org/blog/3660886847485093803))([Joe Sec Trickbot](https://www.joesecurity.org/blog/498839998833561473))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1678-delay-execution|T1678 Delay Execution]]

- [[ws/mitre/techniques/T1678-delay-execution-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0372 Multi-Platform Detection Strategy for T1678 - Delay Execution](https://attack.mitre.org/detectionstrategies/DET0372)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0029-script-execution|DC0029 Script Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]

## References

- [Joe Sec Nymaim](https://www.joesecurity.org/blog/3660886847485093803)
- [Joe Sec Trickbot](https://www.joesecurity.org/blog/498839998833561473)
- [Revil Independence Day](https://news.sophos.com/en-us/2021/07/04/independence-day-revil-uses-supply-chain-exploit-to-attack-hundreds-of-businesses/)
- [Netskope Nitol](https://www.netskope.com/blog/nitol-botnet-makes-resurgence-evasive-sandbox-analysis-technique)
