---
title: "Phishing for Information"
mitre_id: "T1598"
type: "technique"
stix_id: "attack-pattern--cca0ccb6-a068-4574-a722-b1556f86833a"
created: "2020-10-02T17:07:01.502Z"
modified: "2026-04-17T16:15:21.344Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Philip Winther"
  - "Sebastian Salla, McAfee"
  - "Robert Simmons, @MalwareUtkonos"
  - "Ohad Zaidenberg, @ohad_mz"
  - "Liora Itkin"
  - "Liran Ravich, CardinalOps"
  - "Scott Cook, Capital One"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1598"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1598"
    url: "https://attack.mitre.org/techniques/T1598"
  - source_name: "Avertium callback phishing"
    url: "https://www.avertium.com/resources/threat-reports/everything-you-need-to-know-about-callback-phishing"
  - source_name: "TrendMictro Phishing"
    url: "https://www.trendmicro.com/en_us/research/20/i/tricky-forms-of-phishing.html"
  - source_name: "Sophos Attachment"
    url: "https://nakedsecurity.sophos.com/2020/10/02/serious-security-phishing-without-links-when-phishers-bring-along-their-own-web-pages/"
  - source_name: "cyberproof-double-bounce"
    url: "https://blog.cyberproof.com/blog/double-bounced-attacks-with-email-spoofing-2022-trends"
  - source_name: "PCMag FakeLogin"
    url: "https://www.pcmag.com/news/hackers-try-to-phish-united-nations-staffers-with-fake-login-pages"
  - source_name: "Microsoft OAuth Spam 2022"
    url: "https://www.microsoft.com/en-us/security/blog/2022/09/22/malicious-oauth-applications-used-to-compromise-email-servers-and-spread-spam/"
  - source_name: "ThreatPost Social Media Phishing"
    url: "https://threatpost.com/facebook-launching-pad-phishing-attacks/160351/"
  - source_name: "Proofpoint-spoof"
    url: "https://www.proofpoint.com/us/threat-reference/email-spoofing"
  - source_name: "GitHub Phishery"
    url: "https://github.com/ryhanson/phishery"
  - source_name: "Palo Alto Unit 42 VBA Infostealer 2014"
    url: "https://unit42.paloaltonetworks.com/examining-vba-initiated-infostealer-campaign/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/reconnaissance"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0043"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0038"
  - "DC0078"
  - "DC0085"
tools:
  - "S0677"
  - "S9003"
---

Adversaries may send phishing messages to elicit sensitive information that can be used during targeting. Phishing for information is an attempt to trick targets into divulging information, frequently credentials or other actionable information. Phishing for information is different from [[kb/mitre/techniques/T1566-phishing|Phishing]] in that the objective is gathering data from the victim rather than executing malicious code.

All forms of phishing are electronically delivered social engineering. Phishing can be targeted, known as spearphishing. In spearphishing, a specific individual, company, or industry will be targeted by the adversary. More generally, adversaries can conduct non-targeted phishing, such as in mass credential harvesting campaigns.

Adversaries may also try to obtain information directly through the exchange of emails, instant messages, or other electronic conversation means.([ThreatPost Social Media Phishing](https://threatpost.com/facebook-launching-pad-phishing-attacks/160351/))([TrendMictro Phishing](https://www.trendmicro.com/en_us/research/20/i/tricky-forms-of-phishing.html))([PCMag FakeLogin](https://www.pcmag.com/news/hackers-try-to-phish-united-nations-staffers-with-fake-login-pages))([Sophos Attachment](https://nakedsecurity.sophos.com/2020/10/02/serious-security-phishing-without-links-when-phishers-bring-along-their-own-web-pages/))([GitHub Phishery](https://github.com/ryhanson/phishery)) Victims may also receive phishing messages that direct them to call a phone number where the adversary attempts to collect confidential information.([Avertium callback phishing](https://www.avertium.com/resources/threat-reports/everything-you-need-to-know-about-callback-phishing))

Phishing for information frequently involves social engineering techniques, such as posing as a source with a reason to collect information (ex: [[kb/mitre/techniques/T1585-establish-accounts|Establish Accounts]] or [[kb/mitre/techniques/T1586-compromise-accounts|Compromise Accounts]]) and/or sending multiple, seemingly urgent messages. Another way to accomplish this is by [[kb/mitre/techniques/T1684.002-email-spoofing|Email Spoofing]]([Proofpoint-spoof](https://www.proofpoint.com/us/threat-reference/email-spoofing)) the identity of the sender, which can be used to fool both the human recipient as well as automated security tools.([cyberproof-double-bounce](https://blog.cyberproof.com/blog/double-bounced-attacks-with-email-spoofing-2022-trends)) 

Phishing for information may also involve evasive techniques, such as removing or manipulating emails or metadata/headers from compromised accounts being abused to send messages (e.g., [[kb/mitre/techniques/T1564.008-email-hiding-rules|Email Hiding Rules]]).([Microsoft OAuth Spam 2022](https://www.microsoft.com/en-us/security/blog/2022/09/22/malicious-oauth-applications-used-to-compromise-email-servers-and-spread-spam/))([Palo Alto Unit 42 VBA Infostealer 2014](https://unit42.paloaltonetworks.com/examining-vba-initiated-infostealer-campaign/))

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1598-phishing-for-information|T1598 Phishing for Information]]

- [[ws/mitre/techniques/T1598-phishing-for-information-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]

## Detection

- [DET0823 Detection of Phishing for Information](https://attack.mitre.org/detectionstrategies/DET0823)

## Data Components

- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Avertium callback phishing](https://www.avertium.com/resources/threat-reports/everything-you-need-to-know-about-callback-phishing)
- [TrendMictro Phishing](https://www.trendmicro.com/en_us/research/20/i/tricky-forms-of-phishing.html)
- [Sophos Attachment](https://nakedsecurity.sophos.com/2020/10/02/serious-security-phishing-without-links-when-phishers-bring-along-their-own-web-pages/)
- [cyberproof-double-bounce](https://blog.cyberproof.com/blog/double-bounced-attacks-with-email-spoofing-2022-trends)
- [PCMag FakeLogin](https://www.pcmag.com/news/hackers-try-to-phish-united-nations-staffers-with-fake-login-pages)
- [Microsoft OAuth Spam 2022](https://www.microsoft.com/en-us/security/blog/2022/09/22/malicious-oauth-applications-used-to-compromise-email-servers-and-spread-spam/)
- [ThreatPost Social Media Phishing](https://threatpost.com/facebook-launching-pad-phishing-attacks/160351/)
- [Proofpoint-spoof](https://www.proofpoint.com/us/threat-reference/email-spoofing)
- [GitHub Phishery](https://github.com/ryhanson/phishery)
- [Palo Alto Unit 42 VBA Infostealer 2014](https://unit42.paloaltonetworks.com/examining-vba-initiated-infostealer-campaign/)
