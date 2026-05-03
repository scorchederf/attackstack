---
title: "Data Staged"
mitre_id: "T1074"
type: "technique"
stix_id: "attack-pattern--7dd95ff6-712e-4056-9626-312ea4ab4c5e"
created: "2017-05-31T21:30:58.938Z"
modified: "2025-10-24T17:49:01.010Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
  - "Shane Tully, @securitygypsy"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1074"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1074"
    url: "https://attack.mitre.org/techniques/T1074"
  - source_name: "Mandiant M-Trends 2020"
    url: "https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf"
  - source_name: "PWC Cloud Hopper April 2017"
    url: "https://web.archive.org/web/20220224041316/https:/www.pwc.co.uk/cyber-security/pdf/cloud-hopper-report-final-v4.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0025"
  - "DC0032"
  - "DC0039"
  - "DC0055"
  - "DC0064"
tools: []
---

Adversaries may stage collected data in a central location or directory prior to Exfiltration. Data may be kept in separate files or combined into one file through techniques such as [[kb/mitre/techniques/T1560-archive-collected-data|Archive Collected Data]]. Interactive command shells may be used, and common functionality within [[kb/mitre/tools/cmd_s0106|cmd]] and bash may be used to copy data into a staging location.([PWC Cloud Hopper April 2017](https://web.archive.org/web/20220224041316/https:/www.pwc.co.uk/cyber-security/pdf/cloud-hopper-report-final-v4.pdf))

In cloud environments, adversaries may stage data within a particular instance or virtual machine before exfiltration. An adversary may [[kb/mitre/techniques/T1578.002-create-cloud-instance|Create Cloud Instance]] and stage data in that instance.([Mandiant M-Trends 2020](https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf))

Adversaries may choose to stage data from a victim network in a centralized location prior to Exfiltration to minimize the number of connections made to their C2 server and better evade detection.

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1074-data-staged|T1074 Data Staged]]

- [[ws/mitre/techniques/T1074-data-staged-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0014 Detection of Data Staging Prior to Exfiltration](https://attack.mitre.org/detectionstrategies/DET0014)

## Data Components

- [[kb/mitre/data-components/DC0025-cloud-storage-access|DC0025 Cloud Storage Access]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Mandiant M-Trends 2020](https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf)
- [PWC Cloud Hopper April 2017](https://web.archive.org/web/20220224041316/https:/www.pwc.co.uk/cyber-security/pdf/cloud-hopper-report-final-v4.pdf)
