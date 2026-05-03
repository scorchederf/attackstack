---
title: "Query Registry"
mitre_id: "T1012"
type: "technique"
stix_id: "attack-pattern--c32f7008-9fea-41f7-8366-5eb9b74bd896"
created: "2017-05-31T21:30:25.584Z"
modified: "2025-10-24T17:49:20.660Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1012"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1012"
    url: "https://attack.mitre.org/techniques/T1012"
  - source_name: "Wikipedia Windows Registry"
    url: "https://en.wikipedia.org/wiki/Windows_Registry"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0063"
  - "DC0064"
tools:
  - "S1050"
  - "S0194"
  - "S0075"
  - "S0332"
  - "S0692"
---

Adversaries may interact with the Windows Registry to gather information about the system, configuration, and installed software.

The Registry contains a significant amount of information about the operating system, configuration, software, and security.([Wikipedia Windows Registry](https://en.wikipedia.org/wiki/Windows_Registry)) Information can easily be queried using the [[kb/mitre/tools/reg_s0075|Reg]] utility, though other means to access the Registry exist. Some of the information may help adversaries to further their operation within a network. Adversaries may use the information from [[kb/mitre/techniques/T1012-query-registry|Query Registry]] during automated discovery to shape follow-on behaviors, including whether or not the adversary fully infects the target and/or attempts specific actions.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1012-query-registry|T1012 Query Registry]]

- [[ws/mitre/techniques/T1012-query-registry-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/reg_s0075|Reg (S0075)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0209 Detection of Registry Query for Environmental Discovery](https://attack.mitre.org/detectionstrategies/DET0209)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Wikipedia Windows Registry](https://en.wikipedia.org/wiki/Windows_Registry)
