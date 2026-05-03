---
title: "Create Account"
mitre_id: "T1136"
type: "technique"
stix_id: "attack-pattern--e01be9c5-e763-4caf-aeb7-000b416aef67"
created: "2017-12-14T16:46:06.044Z"
modified: "2025-10-24T17:49:30.136Z"
version: "2.6"
domains:
  - "enterprise-attack"
contributors:
  - "Microsoft Threat Intelligence Center (MSTIC)"
  - "Praetorian"
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1136"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1136"
    url: "https://attack.mitre.org/techniques/T1136"
  - source_name: "Microsoft User Creation Event"
    url: "https://docs.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4720"
  - source_name: "Symantec WastedLocker June 2020"
    url: "https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/wastedlocker-ransomware-us"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/esxi"
  - "os/iaas"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
platforms:
  - "Windows"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Containers"
  - "SaaS"
  - "Office Suite"
  - "Identity Provider"
  - "ESXi"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0010"
  - "DC0014"
  - "DC0032"
  - "DC0061"
  - "DC0064"
tools:
  - "S0677"
  - "S0363"
  - "S0039"
  - "S0029"
  - "S0192"
---

Adversaries may create an account to maintain access to victim systems.([Symantec WastedLocker June 2020](https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/wastedlocker-ransomware-us)) With a sufficient level of access, creating such accounts may be used to establish secondary credentialed access that do not require persistent remote access tools to be deployed on the system.

Accounts may be created on the local system or within a domain or cloud tenant. In cloud environments, adversaries may create accounts that only have access to specific services, which can reduce the chance of detection.

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1136-create-account|T1136 Create Account]]

- [[ws/mitre/techniques/T1136-create-account-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/psexec_s0029|PsExec (S0029)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]

## Detection

- [DET0583 Detection Strategy for T1136 - Create Account across platforms](https://attack.mitre.org/detectionstrategies/DET0583)

## Data Components

- [[kb/mitre/data-components/DC0010-user-account-modification|DC0010 User Account Modification]]
- [[kb/mitre/data-components/DC0014-user-account-creation|DC0014 User Account Creation]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Symantec WastedLocker June 2020](https://symantec-enterprise-blogs.security.com/blogs/threat-intelligence/wastedlocker-ransomware-us)
