---
title: "Account Access Removal"
mitre_id: "T1531"
type: "technique"
stix_id: "attack-pattern--b24e2a20-3b3d-4bf0-823b-1ed765398fb0"
created: "2019-10-09T18:48:31.906Z"
modified: "2025-10-24T17:49:14.836Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Hubert Mank"
  - "Arun Seelagan, CISA"
  - "Liran Ravich, CardinalOps"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1531"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1531"
    url: "https://attack.mitre.org/techniques/T1531"
  - source_name: "CarbonBlack LockerGoga 2019"
    url: "https://www.carbonblack.com/2019/03/22/tau-threat-intelligence-notification-lockergoga-ransomware/"
  - source_name: "Unit42 LockerGoga 2019"
    url: "https://unit42.paloaltonetworks.com/born-this-way-origins-of-lockergoga/"
  - source_name: "Obsidian Security SaaS Ransomware June 2023"
    url: "https://web.archive.org/web/20230608061141/https://www.obsidiansecurity.com/blog/saas-ransomware-observed-sharepoint-microsoft-365/"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
  - "SaaS"
  - "IaaS"
  - "Office Suite"
  - "ESXi"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0002"
  - "DC0009"
  - "DC0010"
  - "DC0032"
  - "DC0064"
tools: []
---

Adversaries may interrupt availability of system and network resources by inhibiting access to accounts utilized by legitimate users. Accounts may be deleted, locked, or manipulated (ex: changed credentials, revoked permissions for SaaS platforms such as Sharepoint) to remove access to accounts.([Obsidian Security SaaS Ransomware June 2023](https://web.archive.org/web/20230608061141/https://www.obsidiansecurity.com/blog/saas-ransomware-observed-sharepoint-microsoft-365/)) Adversaries may also subsequently log off and/or perform a [[kb/mitre/techniques/T1529-system-shutdown-reboot|System Shutdown/Reboot]] to set malicious changes into place.([CarbonBlack LockerGoga 2019](https://www.carbonblack.com/2019/03/22/tau-threat-intelligence-notification-lockergoga-ransomware/))([Unit42 LockerGoga 2019](https://unit42.paloaltonetworks.com/born-this-way-origins-of-lockergoga/))

In Windows, [[kb/mitre/tools/net_s0039|Net]] utility, `Set-LocalUser` and `Set-ADAccountPassword` [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] cmdlets may be used by adversaries to modify user accounts. Accounts could also be disabled by Group Policy. In Linux, the `passwd` utility may be used to change passwords. On ESXi servers, accounts can be removed or modified via esxcli (`system account set`, `system account remove`).

Adversaries who use ransomware or similar attacks may first perform this and other Impact behaviors, such as [[kb/mitre/techniques/T1485-data-destruction|Data Destruction]] and [[kb/mitre/techniques/T1491-defacement|Defacement]], in order to impede incident response/recovery before completing the [[kb/mitre/techniques/T1486-data-encrypted-for-impact|Data Encrypted for Impact]] objective. 

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1531-account-access-removal|T1531 Account Access Removal]]

- [[ws/mitre/techniques/T1531-account-access-removal-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0120 Account Access Removal via Multi-Platform Audit Correlation](https://attack.mitre.org/detectionstrategies/DET0120)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0009-user-account-deletion|DC0009 User Account Deletion]]
- [[kb/mitre/data-components/DC0010-user-account-modification|DC0010 User Account Modification]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [CarbonBlack LockerGoga 2019](https://www.carbonblack.com/2019/03/22/tau-threat-intelligence-notification-lockergoga-ransomware/)
- [Unit42 LockerGoga 2019](https://unit42.paloaltonetworks.com/born-this-way-origins-of-lockergoga/)
- [Obsidian Security SaaS Ransomware June 2023](https://web.archive.org/web/20230608061141/https://www.obsidiansecurity.com/blog/saas-ransomware-observed-sharepoint-microsoft-365/)
