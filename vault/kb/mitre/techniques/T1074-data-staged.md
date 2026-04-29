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
data_sources: []
data_components: []
tools: []
---

Adversaries may stage collected data in a central location or directory prior to Exfiltration. Data may be kept in separate files or combined into one file through techniques such as [Archive Collected Data](https://attack.mitre.org/techniques/T1560). Interactive command shells may be used, and common functionality within [cmd](https://attack.mitre.org/software/S0106) and bash may be used to copy data into a staging location.(Citation: PWC Cloud Hopper April 2017)

In cloud environments, adversaries may stage data within a particular instance or virtual machine before exfiltration. An adversary may [Create Cloud Instance](https://attack.mitre.org/techniques/T1578/002) and stage data in that instance.(Citation: Mandiant M-Trends 2020)

Adversaries may choose to stage data from a victim network in a centralized location prior to Exfiltration to minimize the number of connections made to their C2 server and better evade detection.

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1074-data-staged|T1074 Data Staged]]

- [[ws/mitre/techniques/T1074-data-staged-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1074](https://attack.mitre.org/techniques/T1074)
- [Mandiant M-Trends 2020](https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf)
- [PWC Cloud Hopper April 2017](https://web.archive.org/web/20220224041316/https:/www.pwc.co.uk/cyber-security/pdf/cloud-hopper-report-final-v4.pdf)
