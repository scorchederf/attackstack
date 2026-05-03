---
title: "Social Engineering"
mitre_id: "T1684"
type: "technique"
stix_id: "attack-pattern--41e4d77a-6275-4976-9e35-785985598519"
created: "2026-04-14T22:53:26.607Z"
modified: "2026-04-15T15:39:55.218Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1684"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1684"
    url: "https://attack.mitre.org/techniques/T1684"
  - source_name: "SE - Hackers Target Workday"
    url: "https://www.cybersecuritydive.com/news/hackers-target-workday-in-social-engineering-attack/758095/#:~:text=Researchers%20cite%20increasing%20evidence%20of,told%20Cybersecurity%20Dive%20via%20email."
  - source_name: "Fortinet Trends 25-26"
    url: "https://www.fortinet.com/uk/resources/cyberglossary/recent-cyber-attacks"
  - source_name: "Proofpoint TA427 April 2024"
    url: "https://www.proofpoint.com/us/blog/threat-insight/social-engineering-dmarc-abuse-ta427s-art-information-gathering"
  - source_name: "SE Proofpoint"
    url: "https://www.proofpoint.com/us/threat-reference/social-engineering"
  - source_name: "SE SentinelOne"
    url: "https://www.sentinelone.com/blog/social-engineering-attacks-how-to-recognize-and-resist-the-bait/"
  - source_name: "SE SentinelOne 2"
    url: "https://www.sentinelone.com/cybersecurity-101/threat-intelligence/types-of-social-engineering-attacks/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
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
  - "DC0039"
  - "DC0055"
  - "DC0061"
  - "DC0064"
  - "DC0067"
  - "DC0082"
tools:
  - "S1131"
---

Adversaries may use social engineering techniques to influence users to take actions that result in unauthorized access, approval of changes, disclosure of sensitive information, or execution of adversary-supplied instructions (i.e., introduction of malicious payloads or software), while minimizing technical indicators. 

Adversaries may leverage trust-building methods across multiple channels (e.g., executive, vendor, or help desk scenarios, including AI-enabled voice interactions) to prompt user-authorized actions such as password resets, MFA changes, financial approvals, or the disclosure of sensitive information. Adversaries may also leverage common business communications and workflows such as email, collaboration platforms, voice communications, recruiting processes, help desk interactions, and SaaS consent mechanisms to make malicious requests appear routine and legitimate.([Proofpoint TA427 April 2024](https://www.proofpoint.com/us/blog/threat-insight/social-engineering-dmarc-abuse-ta427s-art-information-gathering))([SE SentinelOne 2](https://www.sentinelone.com/cybersecurity-101/threat-intelligence/types-of-social-engineering-attacks/))([SE - Hackers Target Workday](https://www.cybersecuritydive.com/news/hackers-target-workday-in-social-engineering-attack/758095/#:~:text=Researchers%20cite%20increasing%20evidence%20of,told%20Cybersecurity%20Dive%20via%20email.))

Additionally, adversaries have persuaded victims to take actions through references of current events, harnessing relevant themes to the work role or the organizations mission. For example, adversaries may use scare tactics (i.e., threaten repercussions for non-compliance) or otherwise incite victims’ emotions in order to generate a sense of urgency to take action.([SE Proofpoint](https://www.proofpoint.com/us/threat-reference/social-engineering))([SE SentinelOne](https://www.sentinelone.com/blog/social-engineering-attacks-how-to-recognize-and-resist-the-bait/))

This technique may include common social engineering patterns such as [[kb/mitre/techniques/T1566-phishing|Phishing]] and [[kb/mitre/techniques/T1566.004-spearphishing-voice|Spearphishing Voice]], often supported by convincing and targeted narratives.([SE SentinelOne 2](https://www.sentinelone.com/cybersecurity-101/threat-intelligence/types-of-social-engineering-attacks/))([Fortinet Trends 25-26](https://www.fortinet.com/uk/resources/cyberglossary/recent-cyber-attacks))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1684-social-engineering|T1684 Social Engineering]]

- [[ws/mitre/techniques/T1684-social-engineering-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/nppspy_s1131|NPPSPY (S1131)]]

## Detection

- [DET0899 Detect Social Engineering](https://attack.mitre.org/detectionstrategies/DET0899)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [SE - Hackers Target Workday](https://www.cybersecuritydive.com/news/hackers-target-workday-in-social-engineering-attack/758095/#:~:text=Researchers%20cite%20increasing%20evidence%20of,told%20Cybersecurity%20Dive%20via%20email.)
- [Fortinet Trends 25-26](https://www.fortinet.com/uk/resources/cyberglossary/recent-cyber-attacks)
- [Proofpoint TA427 April 2024](https://www.proofpoint.com/us/blog/threat-insight/social-engineering-dmarc-abuse-ta427s-art-information-gathering)
- [SE Proofpoint](https://www.proofpoint.com/us/threat-reference/social-engineering)
- [SE SentinelOne](https://www.sentinelone.com/blog/social-engineering-attacks-how-to-recognize-and-resist-the-bait/)
- [SE SentinelOne 2](https://www.sentinelone.com/cybersecurity-101/threat-intelligence/types-of-social-engineering-attacks/)
