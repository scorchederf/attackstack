---
title: "Boot or Logon Initialization Scripts"
mitre_id: "T1037"
type: "technique"
stix_id: "attack-pattern--03259939-0b57-482f-8eb5-87c0e0d54334"
created: "2017-05-31T21:30:38.910Z"
modified: "2025-10-24T17:48:20.077Z"
version: "2.4"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1037"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1037"
    url: "https://attack.mitre.org/techniques/T1037"
  - source_name: "Anomali Rocke March 2019"
    url: "https://www.anomali.com/blog/rocke-evolves-its-arsenal-with-a-new-malware-family-written-in-golang"
  - source_name: "Mandiant APT29 Eye Spy Email Nov 22"
    url: "https://www.mandiant.com/resources/blog/unc3524-eye-spy-email"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/persistence"
  - "tactic/privilege-escalation"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
  - "TA0004"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0001"
  - "DC0029"
  - "DC0032"
  - "DC0041"
  - "DC0055"
  - "DC0059"
  - "DC0061"
  - "DC0063"
tools: []
---

Adversaries may use scripts automatically executed at boot or logon initialization to establish persistence.([Mandiant APT29 Eye Spy Email Nov 22](https://www.mandiant.com/resources/blog/unc3524-eye-spy-email))([Anomali Rocke March 2019](https://www.anomali.com/blog/rocke-evolves-its-arsenal-with-a-new-malware-family-written-in-golang)) Initialization scripts can be used to perform administrative functions, which may often execute other programs or send information to an internal logging server. These scripts can vary based on operating system and whether applied locally or remotely.  

Adversaries may use these scripts to maintain persistence on a single system. Depending on the access configuration of the logon scripts, either local credentials or an administrator account may be necessary. 

An adversary may also be able to escalate their privileges since some boot or logon initialization scripts run with higher privileges.

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1037-boot-or-logon-initialization-scripts|T1037 Boot or Logon Initialization Scripts]]

- [[ws/mitre/techniques/T1037-boot-or-logon-initialization-scripts-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0112 Boot or Logon Initialization Scripts Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0112)

## Data Components

- [[kb/mitre/data-components/DC0001-scheduled-job-creation|DC0001 Scheduled Job Creation]]
- [[kb/mitre/data-components/DC0029-script-execution|DC0029 Script Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0041-service-metadata|DC0041 Service Metadata]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]

## References

- [Anomali Rocke March 2019](https://www.anomali.com/blog/rocke-evolves-its-arsenal-with-a-new-malware-family-written-in-golang)
- [Mandiant APT29 Eye Spy Email Nov 22](https://www.mandiant.com/resources/blog/unc3524-eye-spy-email)
