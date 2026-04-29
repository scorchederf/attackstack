---
title: "Office Application Startup"
mitre_id: "T1137"
type: "technique"
stix_id: "attack-pattern--2c4d4e92-0ccf-4a97-b54c-86d662988a53"
created: "2017-12-14T16:46:06.044Z"
modified: "2025-10-24T17:48:34.614Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Nick Carr, Mandiant"
  - "Microsoft Threat Intelligence Center (MSTIC)"
  - "Sahar Shukrun"
  - "Praetorian"
  - "Loic Jaquemet"
  - "Ricardo Dias"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1137"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/office-suite"
  - "os/windows"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
platforms:
  - "Windows"
  - "Office Suite"
data_sources: []
data_components: []
tools: []
---

Adversaries may leverage Microsoft Office-based applications for persistence between startups. Microsoft Office is a fairly common application suite on Windows-based operating systems within an enterprise network. There are multiple mechanisms that can be used with Office for persistence when an Office-based application is started; this can include the use of Office Template Macros and add-ins.

A variety of features have been discovered in Outlook that can be abused to obtain persistence, such as Outlook rules, forms, and Home Page.(Citation: SensePost Ruler GitHub) These persistence mechanisms can work within Outlook or be used through Office 365.(Citation: TechNet O365 Outlook Rules)

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1137-office-application-startup|T1137 Office Application Startup]]

- [[ws/mitre/techniques/T1137-office-application-startup-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1137](https://attack.mitre.org/techniques/T1137)
- [Microsoft Detect Outlook Forms](https://docs.microsoft.com/en-us/office365/securitycompliance/detect-and-remediate-outlook-rules-forms-attack)
- [TechNet O365 Outlook Rules](https://blogs.technet.microsoft.com/office365security/defending-against-rules-and-forms-injection/)
- [CrowdStrike Outlook Forms](https://malware.news/t/using-outlook-forms-for-lateral-movement-and-persistence/13746)
- [SensePost Ruler GitHub](https://github.com/sensepost/ruler)
- [SensePost NotRuler](https://github.com/sensepost/notruler)
- [Outlook Today Home Page](https://medium.com/@bwtech789/outlook-today-homepage-persistence-33ea9b505943)
