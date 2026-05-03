---
title: "Account Manipulation"
mitre_id: "T1098"
type: "technique"
stix_id: "attack-pattern--a10641f4-87b4-45a3-a906-92a149cb2c27"
created: "2017-05-31T21:31:12.196Z"
modified: "2025-10-24T17:49:10.273Z"
version: "2.8"
domains:
  - "enterprise-attack"
contributors:
  - "Jannie Li, Microsoft Threat Intelligence\u202fCenter\u202f(MSTIC)"
  - "Praetorian"
  - "Tim MalcomVetter"
  - "Wojciech Lesicki"
  - "Arad Inbar, Fidelis Security"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1098"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1098"
    url: "https://attack.mitre.org/techniques/T1098"
  - source_name: "FireEye SMOKEDHAM June 2021"
    url: "https://www.fireeye.com/blog/threat-research/2021/06/darkside-affiliate-supply-chain-software-compromise.html"
  - source_name: "Microsoft Security Event 4670"
    url: "https://www.ultimatewindowssecurity.com/securitylog/encyclopedia/event.aspx?eventID=4670"
  - source_name: "Microsoft User Modified Event"
    url: "https://docs.microsoft.com/en-us/windows/security/threat-protection/auditing/event-4738"
  - source_name: "InsiderThreat ChangeNTLM July 2017"
    url: "https://blog.stealthbits.com/manipulating-user-passwords-with-mimikatz-SetNTLM-ChangeNTLM"
  - source_name: "GitHub Mimikatz Issue 92 June 2017"
    url: "https://github.com/gentilkiwi/mimikatz/issues/92"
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
  - "tactic/privilege-escalation"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
  - "TA0004"
platforms:
  - "Containers"
  - "ESXi"
  - "IaaS"
  - "Identity Provider"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0010"
  - "DC0032"
  - "DC0061"
  - "DC0066"
tools:
  - "S0677"
  - "S0002"
  - "S0039"
  - "S1091"
---

Adversaries may manipulate accounts to maintain and/or elevate access to victim systems. Account manipulation may consist of any action that preserves or modifies adversary access to a compromised account, such as modifying credentials or permission groups.([FireEye SMOKEDHAM June 2021](https://www.fireeye.com/blog/threat-research/2021/06/darkside-affiliate-supply-chain-software-compromise.html)) These actions could also include account activity designed to subvert security policies, such as performing iterative password updates to bypass password duration policies and preserve the life of compromised credentials. 

In order to create or manipulate accounts, the adversary must already have sufficient permissions on systems or the domain. However, account manipulation may also lead to privilege escalation where modifications grant access to additional roles, permissions, or higher-privileged [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]].

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1098-account-manipulation|T1098 Account Manipulation]]

- [[ws/mitre/techniques/T1098-account-manipulation-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/mimikatz_s0002|Mimikatz (S0002)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]

## Detection

- [DET0096 Account Manipulation Behavior Chain Detection](https://attack.mitre.org/detectionstrategies/DET0096)

## Data Components

- [[kb/mitre/data-components/DC0010-user-account-modification|DC0010 User Account Modification]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0066-active-directory-object-modification|DC0066 Active Directory Object Modification]]

## References

- [FireEye SMOKEDHAM June 2021](https://www.fireeye.com/blog/threat-research/2021/06/darkside-affiliate-supply-chain-software-compromise.html)
