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
data_sources: []
data_components: []
tools: []
---

Adversaries may circumvent mechanisms designed to control privilege elevation to gain higher-level permissions. Most modern systems contain native elevation control mechanisms that are intended to limit privileges that a user can perform on a machine. Authorization has to be granted to specific users in order to perform tasks that can be considered of higher risk.(Citation: TechNet How UAC Works)(Citation: sudo man page 2018) An adversary can perform several methods to take advantage of built-in control mechanisms in order to escalate privileges on a system.(Citation: OSX Keydnap malware)(Citation: Fortinet Fareit)

**Tactics:** [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1548-abuse-elevation-control-mechanism|T1548 Abuse Elevation Control Mechanism]]

- [[ws/mitre/techniques/T1548-abuse-elevation-control-mechanism-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1548](https://attack.mitre.org/techniques/T1548)
- [TechNet How UAC Works](https://technet.microsoft.com/en-us/itpro/windows/keep-secure/how-user-account-control-works)
- [OSX Keydnap malware](https://www.welivesecurity.com/2016/07/06/new-osxkeydnap-malware-hungry-credentials/)
- [Fortinet Fareit](https://blog.fortinet.com/2016/12/16/malicious-macro-bypasses-uac-to-elevate-privilege-for-fareit-malware)
- [sudo man page 2018](https://www.sudo.ws/)
