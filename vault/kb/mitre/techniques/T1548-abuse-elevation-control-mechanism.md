---
title: "Abuse Elevation Control Mechanism"
mitre_id: "T1548"
type: "technique"
stix_id: "attack-pattern--67720091-eee3-4d2d-ae16-8264567f6f5b"
created: "2020-01-30T13:58:14.373Z"
modified: "2026-04-21T18:05:00.504Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1548"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1548"
    url: "https://attack.mitre.org/techniques/T1548"
  - source_name: "TechNet How UAC Works"
    url: "https://technet.microsoft.com/en-us/itpro/windows/keep-secure/how-user-account-control-works"
  - source_name: "OSX Keydnap malware"
    url: "https://www.welivesecurity.com/2016/07/06/new-osxkeydnap-malware-hungry-credentials/"
  - source_name: "Fortinet Fareit"
    url: "https://blog.fortinet.com/2016/12/16/malicious-macro-bypasses-uac-to-elevate-privilege-for-fareit-malware"
  - source_name: "sudo man page 2018"
    url: "https://www.sudo.ws/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/windows"
  - "tactic/privilege-escalation"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0004"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
  - "IaaS"
  - "Office Suite"
  - "Identity Provider"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0010"
  - "DC0021"
  - "DC0032"
  - "DC0034"
  - "DC0059"
  - "DC0063"
  - "DC0088"
tools:
  - "S0527"
  - "S0363"
  - "S0250"
  - "S0378"
  - "S0192"
  - "S0262"
  - "S0332"
  - "S0692"
  - "S0633"
  - "S0116"
---

Adversaries may circumvent mechanisms designed to control privilege elevation to gain higher-level permissions. Most modern systems contain native elevation control mechanisms that are intended to limit privileges that a user can perform on a machine. Authorization has to be granted to specific users in order to perform tasks that can be considered of higher risk.([TechNet How UAC Works](https://technet.microsoft.com/en-us/itpro/windows/keep-secure/how-user-account-control-works))([sudo man page 2018](https://www.sudo.ws/)) An adversary can perform several methods to take advantage of built-in control mechanisms in order to escalate privileges on a system.([OSX Keydnap malware](https://www.welivesecurity.com/2016/07/06/new-osxkeydnap-malware-hungry-credentials/))([Fortinet Fareit](https://blog.fortinet.com/2016/12/16/malicious-macro-bypasses-uac-to-elevate-privilege-for-fareit-malware))

**Tactics:** [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1548-abuse-elevation-control-mechanism|T1548 Abuse Elevation Control Mechanism]]

- [[ws/mitre/techniques/T1548-abuse-elevation-control-mechanism-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader (S0527)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]
- [[kb/mitre/tools/uacme_s0116|UACMe (S0116)]]

## Detection

- [DET0345 Detection Strategy for Abuse Elevation Control Mechanism (T1548)](https://attack.mitre.org/detectionstrategies/DET0345)

## Data Components

- [[kb/mitre/data-components/DC0010-user-account-modification|DC0010 User Account Modification]]
- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [TechNet How UAC Works](https://technet.microsoft.com/en-us/itpro/windows/keep-secure/how-user-account-control-works)
- [OSX Keydnap malware](https://www.welivesecurity.com/2016/07/06/new-osxkeydnap-malware-hungry-credentials/)
- [Fortinet Fareit](https://blog.fortinet.com/2016/12/16/malicious-macro-bypasses-uac-to-elevate-privilege-for-fareit-malware)
- [sudo man page 2018](https://www.sudo.ws/)
