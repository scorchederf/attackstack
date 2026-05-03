---
title: "Phishing"
mitre_id: "T1566"
type: "technique"
stix_id: "attack-pattern--a62a8db3-f23a-4d8f-afd6-9dbc77e7813b"
created: "2020-03-02T18:45:07.892Z"
modified: "2026-04-17T16:14:54.713Z"
version: "2.7"
domains:
  - "enterprise-attack"
contributors:
  - "Philip Winther"
  - "Ohad Zaidenberg, @ohad_mz"
  - "Liora Itkin"
  - "Liran Ravich, CardinalOps"
  - "Scott Cook, Capital One"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1566"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1566"
    url: "https://attack.mitre.org/techniques/T1566"
  - source_name: "phishing-krebs"
    url: "https://krebsonsecurity.com/2024/03/thread-hijacking-phishes-that-prey-on-your-curiosity/"
  - source_name: "CISA Remote Monitoring and Management Software"
    url: "https://www.cisa.gov/uscert/ncas/alerts/aa23-025a"
  - source_name: "cyberproof-double-bounce"
    url: "https://blog.cyberproof.com/blog/double-bounced-attacks-with-email-spoofing-2022-trends"
  - source_name: "Unit42 Luna Moth"
    url: "https://unit42.paloaltonetworks.com/luna-moth-callback-phishing/"
  - source_name: "Microsoft OAuth Spam 2022"
    url: "https://www.microsoft.com/en-us/security/blog/2022/09/22/malicious-oauth-applications-used-to-compromise-email-servers-and-spread-spam/"
  - source_name: "sygnia Luna Month"
    url: "https://blog.sygnia.co/luna-moth-false-subscription-scams"
  - source_name: "Proofpoint-spoof"
    url: "https://www.proofpoint.com/us/threat-reference/email-spoofing"
  - source_name: "Palo Alto Unit 42 VBA Infostealer 2014"
    url: "https://unit42.paloaltonetworks.com/examining-vba-initiated-infostealer-campaign/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/initial-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0001"
platforms:
  - "Identity Provider"
  - "Linux"
  - "macOS"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0038"
  - "DC0039"
  - "DC0067"
tools:
  - "S0677"
  - "S1087"
  - "S0332"
---

Adversaries may send phishing messages to gain access to victim systems. All forms of phishing are electronically delivered social engineering. Phishing can be targeted, known as spearphishing. In spearphishing, a specific individual, company, or industry will be targeted by the adversary. More generally, adversaries can conduct non-targeted phishing, such as in mass malware spam campaigns.

Adversaries may send victims emails containing malicious attachments or links, typically to execute malicious code on victim systems. Phishing may also be conducted via third-party services, like social media platforms. Phishing may also involve social engineering techniques, such as posing as a trusted source, as well as evasive techniques such as removing or manipulating emails or metadata/headers from compromised accounts being abused to send messages (e.g., [[kb/mitre/techniques/T1564.008-email-hiding-rules|Email Hiding Rules]]).([Microsoft OAuth Spam 2022](https://www.microsoft.com/en-us/security/blog/2022/09/22/malicious-oauth-applications-used-to-compromise-email-servers-and-spread-spam/))([Palo Alto Unit 42 VBA Infostealer 2014](https://unit42.paloaltonetworks.com/examining-vba-initiated-infostealer-campaign/)) Another way to accomplish this is by [[kb/mitre/techniques/T1684.002-email-spoofing|Email Spoofing]]([Proofpoint-spoof](https://www.proofpoint.com/us/threat-reference/email-spoofing)) the identity of the sender, which can be used to fool both the human recipient as well as automated security tools,([cyberproof-double-bounce](https://blog.cyberproof.com/blog/double-bounced-attacks-with-email-spoofing-2022-trends)) or by including the intended target as a party to an existing email thread that includes malicious files or links (i.e., "thread hijacking").([phishing-krebs](https://krebsonsecurity.com/2024/03/thread-hijacking-phishes-that-prey-on-your-curiosity/))

Victims may also receive phishing messages that instruct them to call a phone number where they are directed to visit a malicious URL, download malware,([sygnia Luna Month](https://blog.sygnia.co/luna-moth-false-subscription-scams))([CISA Remote Monitoring and Management Software](https://www.cisa.gov/uscert/ncas/alerts/aa23-025a)) or install adversary-accessible remote management tools onto their computer (i.e., [[kb/mitre/techniques/T1204-user-execution|User Execution]]).([Unit42 Luna Moth](https://unit42.paloaltonetworks.com/luna-moth-callback-phishing/))

**Tactics:** [[kb/mitre/tactics/TA0001-initial-access|TA0001 Initial Access]]  
**Technique:** [[kb/mitre/techniques/T1566-phishing|T1566 Phishing]]

- [[ws/mitre/techniques/T1566-phishing-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

- [DET0070 Detection Strategy for Phishing across platforms.](https://attack.mitre.org/detectionstrategies/DET0070)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]

## References

- [phishing-krebs](https://krebsonsecurity.com/2024/03/thread-hijacking-phishes-that-prey-on-your-curiosity/)
- [CISA Remote Monitoring and Management Software](https://www.cisa.gov/uscert/ncas/alerts/aa23-025a)
- [cyberproof-double-bounce](https://blog.cyberproof.com/blog/double-bounced-attacks-with-email-spoofing-2022-trends)
- [Unit42 Luna Moth](https://unit42.paloaltonetworks.com/luna-moth-callback-phishing/)
- [Microsoft OAuth Spam 2022](https://www.microsoft.com/en-us/security/blog/2022/09/22/malicious-oauth-applications-used-to-compromise-email-servers-and-spread-spam/)
- [sygnia Luna Month](https://blog.sygnia.co/luna-moth-false-subscription-scams)
- [Proofpoint-spoof](https://www.proofpoint.com/us/threat-reference/email-spoofing)
- [Palo Alto Unit 42 VBA Infostealer 2014](https://unit42.paloaltonetworks.com/examining-vba-initiated-infostealer-campaign/)
