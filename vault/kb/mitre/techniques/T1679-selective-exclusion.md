---
title: "Selective Exclusion"
mitre_id: "T1679"
type: "technique"
stix_id: "attack-pattern--9b00925a-7c4b-4e53-bfc8-9a6a806fde03"
created: "2025-09-25T14:45:54.760Z"
modified: "2026-04-15T22:32:31.453Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1679"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1679"
    url: "https://attack.mitre.org/techniques/T1679"
  - source_name: "Palo Alto Unit 42 Medusa Group Medusa Ransomware January 2024"
    url: "https://unit42.paloaltonetworks.com/medusa-ransomware-escalation-new-leak-site/"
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
  - "DC0032"
  - "DC0061"
  - "DC0064"
tools: []
---

Adversaries may intentionally exclude certain files, folders, directories, file types, or system components from encryption or tampering during a ransomware or malicious payload execution. Some file extensions that adversaries may avoid encrypting include `.dll`, `.exe`, and `.lnk`.([Palo Alto Unit 42 Medusa Group Medusa Ransomware January 2024](https://unit42.paloaltonetworks.com/medusa-ransomware-escalation-new-leak-site/))  

Adversaries may perform this behavior to avoid alerting users, to evade detection by security tools and analysts, or, in the case of ransomware, to ensure that the system remains operational enough to deliver the ransom notice. 

Exclusions may target files and components whose corruption would cause instability, break core services, or immediately expose the attack. By carefully avoiding these areas, adversaries maintain system responsiveness while minimizing indicators that could trigger alarms or otherwise inhibit achieving their goals. 

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1679-selective-exclusion|T1679 Selective Exclusion]]

- [[ws/mitre/techniques/T1679-selective-exclusion-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0897 Detection of Selective Exclusion](https://attack.mitre.org/detectionstrategies/DET0897)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Palo Alto Unit 42 Medusa Group Medusa Ransomware January 2024](https://unit42.paloaltonetworks.com/medusa-ransomware-escalation-new-leak-site/)
