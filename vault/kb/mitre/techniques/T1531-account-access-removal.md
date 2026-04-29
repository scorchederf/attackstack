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
generated_by: "attackstack build.py"
tags:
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
data_sources: []
data_components: []
tools: []
---

Adversaries may interrupt availability of system and network resources by inhibiting access to accounts utilized by legitimate users. Accounts may be deleted, locked, or manipulated (ex: changed credentials, revoked permissions for SaaS platforms such as Sharepoint) to remove access to accounts.(Citation: Obsidian Security SaaS Ransomware June 2023) Adversaries may also subsequently log off and/or perform a [System Shutdown/Reboot](https://attack.mitre.org/techniques/T1529) to set malicious changes into place.(Citation: CarbonBlack LockerGoga 2019)(Citation: Unit42 LockerGoga 2019)

In Windows, [Net](https://attack.mitre.org/software/S0039) utility, <code>Set-LocalUser</code> and <code>Set-ADAccountPassword</code> [PowerShell](https://attack.mitre.org/techniques/T1059/001) cmdlets may be used by adversaries to modify user accounts. Accounts could also be disabled by Group Policy. In Linux, the <code>passwd</code> utility may be used to change passwords. On ESXi servers, accounts can be removed or modified via esxcli (`system account set`, `system account remove`).

Adversaries who use ransomware or similar attacks may first perform this and other Impact behaviors, such as [Data Destruction](https://attack.mitre.org/techniques/T1485) and [Defacement](https://attack.mitre.org/techniques/T1491), in order to impede incident response/recovery before completing the [Data Encrypted for Impact](https://attack.mitre.org/techniques/T1486) objective. 

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1531-account-access-removal|T1531 Account Access Removal]]

- [[ws/mitre/techniques/T1531-account-access-removal-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1531](https://attack.mitre.org/techniques/T1531)
- [CarbonBlack LockerGoga 2019](https://www.carbonblack.com/2019/03/22/tau-threat-intelligence-notification-lockergoga-ransomware/)
- [Unit42 LockerGoga 2019](https://unit42.paloaltonetworks.com/born-this-way-origins-of-lockergoga/)
- [Obsidian Security SaaS Ransomware June 2023](https://web.archive.org/web/20230608061141/https://www.obsidiansecurity.com/blog/saas-ransomware-observed-sharepoint-microsoft-365/)
