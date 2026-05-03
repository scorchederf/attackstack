---
title: "Archive Collected Data"
mitre_id: "T1560"
type: "technique"
stix_id: "attack-pattern--53ac20cd-aca3-406e-9aa0-9fc7fdc60a5a"
created: "2020-02-20T20:53:45.725Z"
modified: "2025-10-24T17:48:48.023Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1560"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1560"
    url: "https://attack.mitre.org/techniques/T1560"
  - source_name: "DOJ GRU Indictment Jul 2018"
    url: "https://cdn.cnn.com/cnn/2018/images/07/13/gru.indictment.pdf"
  - source_name: "Wikipedia File Header Signatures"
    url: "https://en.wikipedia.org/wiki/List_of_file_signatures"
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
  - "DC0016"
  - "DC0032"
  - "DC0039"
  - "DC0064"
tools:
  - "S0521"
  - "S0160"
  - "S0363"
  - "S0378"
  - "S0192"
  - "S1040"
  - "S0332"
  - "S0445"
---

An adversary may compress and/or encrypt data that is collected prior to exfiltration. Compressing the data can help to obfuscate the collected data and minimize the amount of data sent over the network.([DOJ GRU Indictment Jul 2018](https://cdn.cnn.com/cnn/2018/images/07/13/gru.indictment.pdf)) Encryption can be used to hide information that is being exfiltrated from detection or make exfiltration less conspicuous upon inspection by a defender.

Both compression and encryption are done prior to exfiltration, and can be performed using a utility, 3rd party library, or custom method.

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1560-archive-collected-data|T1560 Archive Collected Data]]

- [[ws/mitre/techniques/T1560-archive-collected-data-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/bloodhound_s0521|BloodHound (S0521)]]
- [[kb/mitre/tools/certutil_s0160|certutil (S0160)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/rclone_s1040|Rclone (S1040)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]

## Detection

- [DET0526 Detect Archiving and Encryption of Collected Data (T1560)](https://attack.mitre.org/detectionstrategies/DET0526)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [DOJ GRU Indictment Jul 2018](https://cdn.cnn.com/cnn/2018/images/07/13/gru.indictment.pdf)
