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
external_references:
  - source_name: "mitre-attack"
    external_id: "T1114"
    url: "https://attack.mitre.org/techniques/T1114"
  - source_name: "CISA AA20-352A 2021"
    url: "https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a"
  - source_name: "Microsoft Tim McMichael Exchange Mail Forwarding 2"
    url: "https://blogs.technet.microsoft.com/timmcmic/2015/06/08/exchange-and-office-365-mail-forwarding-2/"
  - source_name: "TrustedSec OOB Communications"
    url: "https://trustedsec.com/blog/to-oob-or-not-to-oob-why-out-of-band-communications-are-essential-for-incident-response"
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
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0038"
  - "DC0055"
  - "DC0064"
  - "DC0067"
  - "DC0082"
  - "DC0102"
tools:
  - "S0363"
  - "S0413"
  - "S0594"
  - "S0192"
---

Adversaries may target user email to collect sensitive information. Emails may contain sensitive data, including trade secrets or personal information, that can prove valuable to adversaries. Emails may also contain details of ongoing incident response operations, which may allow adversaries to adjust their techniques in order to maintain persistence or evade defenses.([TrustedSec OOB Communications](https://trustedsec.com/blog/to-oob-or-not-to-oob-why-out-of-band-communications-are-essential-for-incident-response))([CISA AA20-352A 2021](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)) Adversaries can collect or forward email from mail servers or clients. 

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1114-email-collection|T1114 Email Collection]]

- [[ws/mitre/techniques/T1114-email-collection-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/mailsniper_s0413|MailSniper (S0413)]]
- [[kb/mitre/tools/out1_s0594|Out1 (S0594)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]

## Detection

- [DET0476 Email Collection via Local Email Access and Auto-Forwarding Behavior](https://attack.mitre.org/detectionstrategies/DET0476)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0102-network-share-access|DC0102 Network Share Access]]

## References

- [CISA AA20-352A 2021](https://www.cisa.gov/news-events/cybersecurity-advisories/aa20-352a)
- [TrustedSec OOB Communications](https://trustedsec.com/blog/to-oob-or-not-to-oob-why-out-of-band-communications-are-essential-for-incident-response)
