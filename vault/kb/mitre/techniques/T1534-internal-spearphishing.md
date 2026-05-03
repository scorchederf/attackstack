---
title: "Internal Spearphishing"
mitre_id: "T1534"
type: "technique"
stix_id: "attack-pattern--9e7452df-5144-4b6e-b04a-b66dd4016747"
created: "2019-09-04T19:26:12.441Z"
modified: "2026-04-17T14:23:56.376Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Tim MalcomVetter"
  - "Swetha Prabakaran, Microsoft Threat Intelligence Center (MSTIC)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1534"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1534"
    url: "https://attack.mitre.org/techniques/T1534"
  - source_name: "Int SP - chat apps"
    url: "https://www.microsoft.com/en-us/security/blog/2023/08/02/midnight-blizzard-conducts-targeted-social-engineering-over-microsoft-teams/"
  - source_name: "Trend Micro - Int SP"
    url: "https://www.trendmicro.com/en_us/research.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/lateral-movement"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0008"
platforms:
  - "Linux"
  - "macOS"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0032"
  - "DC0038"
  - "DC0064"
  - "DC0067"
  - "DC0085"
  - "DC0088"
tools: []
---

After they already have access to accounts or systems within the environment, adversaries may use internal spearphishing to gain access to additional information or compromise other users within the same organization. Internal spearphishing is multi-staged campaign where a legitimate account is initially compromised either by controlling the user's device or by compromising the account credentials of the user. Adversaries may then attempt to take advantage of the trusted internal account to increase the likelihood of tricking more victims into falling for phish attempts, often incorporating [[kb/mitre/techniques/T1684.001-impersonation|Impersonation]].([Trend Micro - Int SP](https://www.trendmicro.com/en_us/research.html))

For example, adversaries may leverage [[kb/mitre/techniques/T1566.001-spearphishing-attachment|Spearphishing Attachment]] or [[kb/mitre/techniques/T1566.002-spearphishing-link|Spearphishing Link]] as part of internal spearphishing to deliver a payload or redirect to an external site to capture credentials through [[kb/mitre/techniques/T1056-input-capture|Input Capture]] on sites that mimic login interfaces.

Adversaries may also leverage internal chat apps, such as Microsoft Teams, to spread malicious content or engage users in attempts to capture sensitive information and/or credentials.([Int SP - chat apps](https://www.microsoft.com/en-us/security/blog/2023/08/02/midnight-blizzard-conducts-targeted-social-engineering-over-microsoft-teams/))

**Tactics:** [[kb/mitre/tactics/TA0008-lateral-movement|TA0008 Lateral Movement]]  
**Technique:** [[kb/mitre/techniques/T1534-internal-spearphishing|T1534 Internal Spearphishing]]

- [[ws/mitre/techniques/T1534-internal-spearphishing-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0054 Internal Spearphishing via Trusted Accounts](https://attack.mitre.org/detectionstrategies/DET0054)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [Int SP - chat apps](https://www.microsoft.com/en-us/security/blog/2023/08/02/midnight-blizzard-conducts-targeted-social-engineering-over-microsoft-teams/)
- [Trend Micro - Int SP](https://www.trendmicro.com/en_us/research.html)
