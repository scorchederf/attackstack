---
title: "Automated Collection"
mitre_id: "T1119"
type: "technique"
stix_id: "attack-pattern--30208d3e-0d6b-43c8-883e-44462a514619"
created: "2017-05-31T21:31:27.985Z"
modified: "2025-10-24T17:48:35.995Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
  - "Arun Seelagan, CISA"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1119"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1119"
    url: "https://attack.mitre.org/techniques/T1119"
  - source_name: "Mandiant UNC3944 SMS Phishing 2023"
    url: "https://www.mandiant.com/resources/blog/unc3944-sms-phishing-sim-swapping-ransomware"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0029"
  - "DC0032"
  - "DC0039"
  - "DC0055"
tools:
  - "S0363"
  - "S0699"
  - "S1131"
  - "S1091"
  - "S0378"
  - "S0684"
  - "S0445"
---

Once established within a system or network, an adversary may use automated techniques for collecting internal data. Methods for performing this technique could include use of a [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|Command and Scripting Interpreter]] to search for and copy information fitting set criteria such as file type, location, or name at specific time intervals. 

In cloud-based environments, adversaries may also use cloud APIs, data pipelines, command line interfaces, or extract, transform, and load (ETL) services to automatically collect data.([Mandiant UNC3944 SMS Phishing 2023](https://www.mandiant.com/resources/blog/unc3944-sms-phishing-sim-swapping-ransomware)) 

This functionality could also be built into remote access tools. 

This technique may incorporate use of other techniques such as [[kb/mitre/techniques/T1083-file-and-directory-discovery|File and Directory Discovery]] and [[kb/mitre/techniques/T1570-lateral-tool-transfer|Lateral Tool Transfer]] to identify and move files, as well as [[kb/mitre/techniques/T1538-cloud-service-dashboard|Cloud Service Dashboard]] and [[kb/mitre/techniques/T1619-cloud-storage-object-discovery|Cloud Storage Object Discovery]] to identify resources in cloud environments.

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1119-automated-collection|T1119 Automated Collection]]

- [[ws/mitre/techniques/T1119-automated-collection-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]
- [[kb/mitre/tools/nppspy_s1131|NPPSPY (S1131)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/roadtools_s0684|ROADTools (S0684)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]

## Detection

- [DET0186 Automated File and API Collection Detection Across Platforms](https://attack.mitre.org/detectionstrategies/DET0186)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0029-script-execution|DC0029 Script Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]

## References

- [Mandiant UNC3944 SMS Phishing 2023](https://www.mandiant.com/resources/blog/unc3944-sms-phishing-sim-swapping-ransomware)
