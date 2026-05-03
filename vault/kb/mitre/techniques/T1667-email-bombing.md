---
title: "Email Bombing"
mitre_id: "T1667"
type: "technique"
stix_id: "attack-pattern--bed81616-3dde-4685-be6e-ba9820f9a7ed"
created: "2025-01-31T14:39:58.478Z"
modified: "2025-04-15T19:59:03.350Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Ryan Perez"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1667"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1667"
    url: "https://attack.mitre.org/techniques/T1667"
  - source_name: "krebs-email-bombing"
    url: "https://krebsonsecurity.com/2016/08/massive-email-bombs-target-gov-addresses/"
  - source_name: "sophos-bombing"
    url: "https://news.sophos.com/en-us/2025/01/21/sophos-mdr-tracks-two-ransomware-campaigns-using-email-bombing-microsoft-teams-vishing/"
  - source_name: "rapid7-email-bombing"
    url: "https://www.rapid7.com/blog/post/2024/05/10/ongoing-social-engineering-campaign-linked-to-black-basta-ransomware-operators"
  - source_name: "hhs-email-bombing"
    url: "https://www.hhs.gov/sites/default/files/email-bombing-sector-alert-tlpclear.pdf"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "Linux"
  - "Office Suite"
  - "Windows"
  - "macOS"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0038"
  - "DC0039"
tools: []
---

Adversaries may flood targeted email addresses with an overwhelming volume of messages. This may bury legitimate emails in a flood of spam and disrupt business operations.([sophos-bombing](https://news.sophos.com/en-us/2025/01/21/sophos-mdr-tracks-two-ransomware-campaigns-using-email-bombing-microsoft-teams-vishing/))([krebs-email-bombing](https://krebsonsecurity.com/2016/08/massive-email-bombs-target-gov-addresses/))

An adversary may accomplish email bombing by leveraging an automated bot to register a targeted address for e-mail lists that do not validate new signups, such as online newsletters. The result can be a wave of thousands of e-mails that effectively overloads the victim’s inbox.([krebs-email-bombing](https://krebsonsecurity.com/2016/08/massive-email-bombs-target-gov-addresses/))([hhs-email-bombing](https://www.hhs.gov/sites/default/files/email-bombing-sector-alert-tlpclear.pdf))

By sending hundreds or thousands of e-mails in quick succession, adversaries may successfully divert attention away from and bury legitimate messages including security alerts, daily business processes like help desk tickets and client correspondence, or ongoing scams.([hhs-email-bombing](https://www.hhs.gov/sites/default/files/email-bombing-sector-alert-tlpclear.pdf)) This behavior can also be used as a tool of harassment.([krebs-email-bombing](https://krebsonsecurity.com/2016/08/massive-email-bombs-target-gov-addresses/))

This behavior may be a precursor for [[kb/mitre/techniques/T1566.004-spearphishing-voice|Spearphishing Voice]]. For example, an adversary may email bomb a target and then follow up with a phone call to fraudulently offer assistance. This social engineering may lead to the use of [Remote Access Software](https://attack.mitre.org/techniques/T1663) to steal credentials, deploy ransomware, conduct [[kb/mitre/techniques/T1657-financial-theft|Financial Theft]]([sophos-bombing](https://news.sophos.com/en-us/2025/01/21/sophos-mdr-tracks-two-ransomware-campaigns-using-email-bombing-microsoft-teams-vishing/)), or engage in other malicious activity.([rapid7-email-bombing](https://www.rapid7.com/blog/post/2024/05/10/ongoing-social-engineering-campaign-linked-to-black-basta-ransomware-operators))


**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1667-email-bombing|T1667 Email Bombing]]

- [[ws/mitre/techniques/T1667-email-bombing-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0355 Detection Strategy for Email Bombing](https://attack.mitre.org/detectionstrategies/DET0355)

## Data Components

- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]

## References

- [krebs-email-bombing](https://krebsonsecurity.com/2016/08/massive-email-bombs-target-gov-addresses/)
- [sophos-bombing](https://news.sophos.com/en-us/2025/01/21/sophos-mdr-tracks-two-ransomware-campaigns-using-email-bombing-microsoft-teams-vishing/)
- [rapid7-email-bombing](https://www.rapid7.com/blog/post/2024/05/10/ongoing-social-engineering-campaign-linked-to-black-basta-ransomware-operators)
- [hhs-email-bombing](https://www.hhs.gov/sites/default/files/email-bombing-sector-alert-tlpclear.pdf)
