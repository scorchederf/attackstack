---
title: "Application Window Discovery"
mitre_id: "T1010"
type: "technique"
stix_id: "attack-pattern--4ae4f953-fe58-4cc8-a327-33257e30a830"
created: "2017-05-31T21:30:24.512Z"
modified: "2025-10-24T17:48:44.488Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1010"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1010"
    url: "https://attack.mitre.org/techniques/T1010"
  - source_name: "ESET Grandoreiro April 2020"
    url: "https://www.welivesecurity.com/2020/04/28/grandoreiro-how-engorged-can-exe-get/"
  - source_name: "Prevailion DarkWatchman 2021"
    url: "https://web.archive.org/web/20220629230035/https://www.prevailion.com/darkwatchman-new-fileless-techniques/"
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
  - "DC0021"
  - "DC0032"
  - "DC0035"
  - "DC0064"
tools:
  - "S0262"
  - "S0332"
  - "S0692"
---

Adversaries may attempt to get a listing of open application windows. Window listings could convey information about how the system is used.([Prevailion DarkWatchman 2021](https://web.archive.org/web/20220629230035/https://www.prevailion.com/darkwatchman-new-fileless-techniques/)) For example, information about application windows could be used identify potential data to collect as well as identifying security tooling ([[kb/mitre/techniques/T1518.001-security-software-discovery|Security Software Discovery]]) to evade.([ESET Grandoreiro April 2020](https://www.welivesecurity.com/2020/04/28/grandoreiro-how-engorged-can-exe-get/))

Adversaries typically abuse system features for this type of enumeration. For example, they may gather information through native system features such as [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|Command and Scripting Interpreter]] commands and [[kb/mitre/techniques/T1106-native-api|Native API]] functions.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1010-application-window-discovery|T1010 Application Window Discovery]]

- [[ws/mitre/techniques/T1010-application-window-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0097 Detection of Application Window Enumeration via API or Scripting](https://attack.mitre.org/detectionstrategies/DET0097)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [ESET Grandoreiro April 2020](https://www.welivesecurity.com/2020/04/28/grandoreiro-how-engorged-can-exe-get/)
- [Prevailion DarkWatchman 2021](https://web.archive.org/web/20220629230035/https://www.prevailion.com/darkwatchman-new-fileless-techniques/)
