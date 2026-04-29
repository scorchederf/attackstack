---
title: "Email Collection"
mitre_id: "T1114"
type: "technique"
stix_id: "attack-pattern--1608f3e1-598a-42f4-a01a-2e252e81728f"
created: "2017-05-31T21:31:25.454Z"
modified: "2025-10-24T17:48:26.463Z"
version: "2.6"
domains:
  - "enterprise-attack"
contributors:
  - "Swetha Prabakaran, Microsoft Threat Intelligence Center (MSTIC)"
  - "Menachem Goldstein"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1114"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "Windows"
  - "macOS"
  - "Linux"
  - "Office Suite"
data_sources: []
data_components: []
tools: []
---

Adversaries may target user email to collect sensitive information. Emails may contain sensitive data, including trade secrets or personal information, that can prove valuable to adversaries. Emails may also contain details of ongoing incident response operations, which may allow adversaries to adjust their techniques in order to maintain persistence or evade defenses.(Citation: TrustedSec OOB Communications)(Citation: CISA AA20-352A 2021) Adversaries can collect or forward email from mail servers or clients. 

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1114-email-collection|T1114 Email Collection]]

- [[ws/mitre/techniques/T1114-email-collection-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1114](https://attack.mitre.org/techniques/T1114)
- [CISA AA20-352A 2021](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)
- [Microsoft Tim McMichael Exchange Mail Forwarding 2](https://blogs.technet.microsoft.com/timmcmic/2015/06/08/exchange-and-office-365-mail-forwarding-2/)
- [TrustedSec OOB Communications](https://trustedsec.com/blog/to-oob-or-not-to-oob-why-out-of-band-communications-are-essential-for-incident-response)
