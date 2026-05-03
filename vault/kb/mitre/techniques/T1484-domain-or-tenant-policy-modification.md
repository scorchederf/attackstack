---
title: "Domain or Tenant Policy Modification"
mitre_id: "T1484"
type: "technique"
stix_id: "attack-pattern--ebb42bbe-62d7-47d7-a55f-3b08b61d792d"
created: "2019-03-07T14:10:32.650Z"
modified: "2026-04-16T20:07:53.114Z"
version: "4.0"
domains:
  - "enterprise-attack"
contributors:
  - "Obsidian Security"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1484"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1484"
    url: "https://attack.mitre.org/techniques/T1484"
  - source_name: "ADSecurity GPO Persistence 2016"
    url: "https://adsecurity.org/?p=2716"
  - source_name: "Microsoft - Customer Guidance on Recent Nation-State Cyber Attacks"
    url: "https://msrc-blog.microsoft.com/2020/12/13/customer-guidance-on-recent-nation-state-cyber-attacks/"
  - source_name: "Okta Cross-Tenant Impersonation 2023"
    url: "https://sec.okta.com/articles/2023/08/cross-tenant-impersonation-prevention-and-detection"
  - source_name: "Wald0 Guide to GPOs"
    url: "https://wald0.com/?p=179"
  - source_name: "Harmj0y Abusing GPO Permissions"
    url: "https://blog.harmj0y.net/redteaming/abusing-gpo-permissions/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/identity-provider"
  - "os/windows"
  - "tactic/defense-impairment"
  - "tactic/privilege-escalation"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0004"
  - "TA0112"
platforms:
  - "Windows"
  - "Identity Provider"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0032"
  - "DC0038"
  - "DC0061"
  - "DC0066"
tools:
  - "S0677"
  - "S0363"
---

Adversaries may modify the configuration settings of a domain or identity tenant to evade defenses and/or escalate privileges in centrally managed environments. Such services provide a centralized means of managing identity resources such as devices and accounts, and often include configuration settings that may apply between domains or tenants such as trust relationships, identity syncing, or identity federation.

Modifications to domain or tenant settings may include altering domain Group Policy Objects (GPOs) in Microsoft Active Directory (AD) or changing trust settings for domains, including federation trusts relationships between domains or tenants.

With sufficient permissions, adversaries can modify domain or tenant policy settings. Since configuration settings for these services apply to a large number of identity resources, there are a great number of potential attacks malicious outcomes that can stem from this abuse. Examples of such abuse include:  

* modifying GPOs to push a malicious [[kb/mitre/techniques/T1053.005-scheduled-task|Scheduled Task]] to computers throughout the domain environment([ADSecurity GPO Persistence 2016](https://adsecurity.org/?p=2716))([Wald0 Guide to GPOs](https://wald0.com/?p=179))([Harmj0y Abusing GPO Permissions](https://blog.harmj0y.net/redteaming/abusing-gpo-permissions/))
* modifying domain trusts to include an adversary-controlled domain, allowing adversaries to  forge access tokens that will subsequently be accepted by victim domain resources([Microsoft - Customer Guidance on Recent Nation-State Cyber Attacks](https://msrc-blog.microsoft.com/2020/12/13/customer-guidance-on-recent-nation-state-cyber-attacks/))
* changing configuration settings within the AD environment to implement a [[kb/mitre/techniques/T1207-rogue-domain-controller|Rogue Domain Controller]].
* adding new, adversary-controlled federated identity providers to identity tenants, allowing adversaries to authenticate as any user managed by the victim tenant ([Okta Cross-Tenant Impersonation 2023](https://sec.okta.com/articles/2023/08/cross-tenant-impersonation-prevention-and-detection))

Adversaries may temporarily modify domain or tenant policy, carry out a malicious action(s), and then revert the change to remove suspicious indicators.

**Tactics:** [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]], [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1484-domain-or-tenant-policy-modification|T1484 Domain or Tenant Policy Modification]]

- [[ws/mitre/techniques/T1484-domain-or-tenant-policy-modification-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]

## Detection

- [DET0270 Detection of Domain or Tenant Policy Modifications via AD and Identity Provider](https://attack.mitre.org/detectionstrategies/DET0270)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0066-active-directory-object-modification|DC0066 Active Directory Object Modification]]

## References

- [ADSecurity GPO Persistence 2016](https://adsecurity.org/?p=2716)
- [Microsoft - Customer Guidance on Recent Nation-State Cyber Attacks](https://msrc-blog.microsoft.com/2020/12/13/customer-guidance-on-recent-nation-state-cyber-attacks/)
- [Okta Cross-Tenant Impersonation 2023](https://sec.okta.com/articles/2023/08/cross-tenant-impersonation-prevention-and-detection)
- [Wald0 Guide to GPOs](https://wald0.com/?p=179)
- [Harmj0y Abusing GPO Permissions](https://blog.harmj0y.net/redteaming/abusing-gpo-permissions/)
