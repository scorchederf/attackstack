---
title: "Masquerading"
mitre_id: "T1036"
type: "technique"
stix_id: "attack-pattern--42e8de7b-37b2-4258-905a-6897815e58e0"
created: "2017-05-31T21:30:38.511Z"
modified: "2026-04-15T20:32:00.311Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Bartosz Jerzman"
  - "David Lu, Tripwire"
  - "Elastic"
  - "Felipe Esp\u00f3sito, @Pr0teus"
  - "Menachem Goldstein"
  - "Nick Carr, Mandiant"
  - "Oleg Kolesnikov, Securonix"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1036"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1036"
    url: "https://attack.mitre.org/techniques/T1036"
  - source_name: "LOLBAS Main Site"
    url: "https://lolbas-project.github.io/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Containers"
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0028"
  - "DC0032"
  - "DC0034"
  - "DC0041"
  - "DC0059"
  - "DC0060"
  - "DC0061"
  - "DC0064"
tools:
  - "S1063"
  - "S0527"
  - "S0581"
  - "S0500"
  - "S1050"
  - "S0445"
---

Adversaries may attempt to manipulate features of their artifacts to make them appear legitimate or benign to users and/or security tools. Masquerading occurs when the name or location of an object, legitimate or malicious, is manipulated or abused for the sake of evading defenses and observation. This may include manipulating file metadata, tricking users into misidentifying the file type, and giving legitimate task or service names.

Renaming abusable system utilities to evade security monitoring is also a form of [[kb/mitre/techniques/T1036-masquerading|Masquerading]].([LOLBAS Main Site](https://lolbas-project.github.io/))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1036-masquerading|T1036 Masquerading]]

- [[ws/mitre/techniques/T1036-masquerading-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader (S0527)]]
- [[kb/mitre/tools/ironnetinjector_s0581|IronNetInjector (S0581)]]
- [[kb/mitre/tools/mcmd_s0500|MCMD (S0500)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]

## Detection

- [DET0127 Behavioral Detection of Masquerading Across Platforms via Metadata and Execution Discrepancy](https://attack.mitre.org/detectionstrategies/DET0127)

## Data Components

- [[kb/mitre/data-components/DC0028-image-metadata|DC0028 Image Metadata]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0041-service-metadata|DC0041 Service Metadata]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0060-service-creation|DC0060 Service Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [LOLBAS Main Site](https://lolbas-project.github.io/)
