---
title: "System Script Proxy Execution"
mitre_id: "T1216"
type: "technique"
stix_id: "attack-pattern--f6fe9070-7a65-49ea-ae72-76292f42cebe"
created: "2018-04-18T17:59:24.739Z"
modified: "2026-04-15T22:42:22.297Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
  - "Wes Hurd"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1216"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1216"
    url: "https://attack.mitre.org/techniques/T1216"
  - source_name: "GitHub Ultimate AppLocker Bypass List"
    url: "https://github.com/api0cradle/UltimateAppLockerByPassList"
  - source_name: "LOLBAS Project"
    url: "https://github.com/LOLBAS-Project/LOLBAS#criteria"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0035"
  - "DC0039"
  - "DC0064"
tools: []
---

Adversaries may use trusted scripts, often signed with certificates, to proxy the execution of malicious files. Several Microsoft signed scripts that have been downloaded from Microsoft or are default on Windows installations can be used to proxy execution of other files.([LOLBAS Project](https://github.com/LOLBAS-Project/LOLBAS#criteria)) This behavior may be abused by adversaries to execute malicious files that could bypass application control and signature validation on systems.([GitHub Ultimate AppLocker Bypass List](https://github.com/api0cradle/UltimateAppLockerByPassList))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1216-system-script-proxy-execution|T1216 System Script Proxy Execution]]

- [[ws/mitre/techniques/T1216-system-script-proxy-execution-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0466 Detection of Script-Based Proxy Execution via Signed Microsoft Utilities](https://attack.mitre.org/detectionstrategies/DET0466)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [GitHub Ultimate AppLocker Bypass List](https://github.com/api0cradle/UltimateAppLockerByPassList)
- [LOLBAS Project](https://github.com/LOLBAS-Project/LOLBAS#criteria)
