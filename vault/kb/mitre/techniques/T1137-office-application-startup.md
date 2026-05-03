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
external_references:
  - source_name: "mitre-attack"
    external_id: "T1137"
    url: "https://attack.mitre.org/techniques/T1137"
  - source_name: "Microsoft Detect Outlook Forms"
    url: "https://docs.microsoft.com/en-us/office365/securitycompliance/detect-and-remediate-outlook-rules-forms-attack"
  - source_name: "TechNet O365 Outlook Rules"
    url: "https://blogs.technet.microsoft.com/office365security/defending-against-rules-and-forms-injection/"
  - source_name: "CrowdStrike Outlook Forms"
    url: "https://malware.news/t/using-outlook-forms-for-lateral-movement-and-persistence/13746"
  - source_name: "SensePost Ruler GitHub"
    url: "https://github.com/sensepost/ruler"
  - source_name: "SensePost NotRuler"
    url: "https://github.com/sensepost/notruler"
  - source_name: "Outlook Today Home Page"
    url: "https://medium.com/@bwtech789/outlook-today-homepage-persistence-33ea9b505943"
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
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0010"
  - "DC0032"
  - "DC0038"
  - "DC0039"
  - "DC0063"
tools:
  - "S0358"
---

Adversaries may leverage Microsoft Office-based applications for persistence between startups. Microsoft Office is a fairly common application suite on Windows-based operating systems within an enterprise network. There are multiple mechanisms that can be used with Office for persistence when an Office-based application is started; this can include the use of Office Template Macros and add-ins.

A variety of features have been discovered in Outlook that can be abused to obtain persistence, such as Outlook rules, forms, and Home Page.([SensePost Ruler GitHub](https://github.com/sensepost/ruler)) These persistence mechanisms can work within Outlook or be used through Office 365.([TechNet O365 Outlook Rules](https://blogs.technet.microsoft.com/office365security/defending-against-rules-and-forms-injection/))

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1137-office-application-startup|T1137 Office Application Startup]]

- [[ws/mitre/techniques/T1137-office-application-startup-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/ruler_s0358|Ruler (S0358)]]

## Detection

- [DET0398 Detect Office Startup-Based Persistence via Macros, Forms, and Registry Hooks](https://attack.mitre.org/detectionstrategies/DET0398)

## Data Components

- [[kb/mitre/data-components/DC0010-user-account-modification|DC0010 User Account Modification]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]

## References

- [TechNet O365 Outlook Rules](https://blogs.technet.microsoft.com/office365security/defending-against-rules-and-forms-injection/)
- [SensePost Ruler GitHub](https://github.com/sensepost/ruler)
