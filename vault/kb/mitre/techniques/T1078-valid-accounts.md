---
title: "Valid Accounts"
mitre_id: "T1078"
type: "technique"
stix_id: "attack-pattern--b17a1a56-e99c-403c-8948-561df0cffe81"
created: "2017-05-31T21:31:00.645Z"
modified: "2026-04-15T22:49:37.148Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Jon Sternstein, Stern Security"
  - "Mark Wee"
  - "Menachem Goldstein"
  - "Netskope"
  - "Praetorian"
  - "Prasad Somasamudram, McAfee"
  - "Sekhar Sarukkai, McAfee"
  - "Syed Ummar Farooqh, McAfee"
  - "Yossi Weizman, Azure Defender Research Team"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1078"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1078"
    url: "https://attack.mitre.org/techniques/T1078"
  - source_name: "volexity_0day_sophos_FW"
    url: "https://www.volexity.com/blog/2022/06/15/driftingcloud-zero-day-sophos-firewall-exploitation-and-an-insidious-breach/"
  - source_name: "CISA MFA PrintNightmare"
    url: "https://www.cisa.gov/uscert/ncas/alerts/aa22-074a"
  - source_name: "TechNet Credential Theft"
    url: "https://technet.microsoft.com/en-us/library/dn535501.aspx"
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
  - "tactic/initial-access"
  - "tactic/persistence"
  - "tactic/privilege-escalation"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0001"
  - "TA0003"
  - "TA0004"
  - "TA0005"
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
  - "DC0002"
  - "DC0032"
  - "DC0067"
  - "DC0088"
tools:
  - "S1091"
  - "S0683"
  - "S0684"
  - "S9009"
---

Adversaries may obtain and abuse credentials of existing accounts as a means of gaining Initial Access, Persistence, Privilege Escalation, or Defense Evasion. Compromised credentials may be used to bypass access controls placed on various resources on systems within the network and may even be used for persistent access to remote systems and externally available services, such as VPNs, Outlook Web Access, network devices, and remote desktop.([volexity_0day_sophos_FW](https://www.volexity.com/blog/2022/06/15/driftingcloud-zero-day-sophos-firewall-exploitation-and-an-insidious-breach/)) Compromised credentials may also grant an adversary increased privilege to specific systems or access to restricted areas of the network. Adversaries may choose not to use malware or tools in conjunction with the legitimate access those credentials provide to make it harder to detect their presence.

In some cases, adversaries may abuse inactive accounts: for example, those belonging to individuals who are no longer part of an organization. Using these accounts may allow the adversary to evade detection, as the original account user will not be present to identify any anomalous activity taking place on their account.([CISA MFA PrintNightmare](https://www.cisa.gov/uscert/ncas/alerts/aa22-074a))

The overlap of permissions for local, domain, and cloud accounts across a network of systems is of concern because the adversary may be able to pivot across accounts and systems to reach a high level of access (i.e., domain or enterprise administrator) to bypass access controls set within the enterprise.([TechNet Credential Theft](https://technet.microsoft.com/en-us/library/dn535501.aspx))

**Tactics:** [[kb/mitre/tactics/TA0001-initial-access|TA0001 Initial Access]], [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]], [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1078-valid-accounts|T1078 Valid Accounts]]

- [[ws/mitre/techniques/T1078-valid-accounts-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]
- [[kb/mitre/tools/roadtools_s0684|ROADTools (S0684)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0560 Detection of Valid Account Abuse Across Platforms](https://attack.mitre.org/detectionstrategies/DET0560)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [volexity_0day_sophos_FW](https://www.volexity.com/blog/2022/06/15/driftingcloud-zero-day-sophos-firewall-exploitation-and-an-insidious-breach/)
- [CISA MFA PrintNightmare](https://www.cisa.gov/uscert/ncas/alerts/aa22-074a)
- [TechNet Credential Theft](https://technet.microsoft.com/en-us/library/dn535501.aspx)
