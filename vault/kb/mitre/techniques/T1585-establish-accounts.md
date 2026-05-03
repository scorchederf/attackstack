---
title: "Establish Accounts"
mitre_id: "T1585"
type: "technique"
stix_id: "attack-pattern--cdfc5f0a-9bb9-4352-b896-553cfa2d8fd8"
created: "2020-10-01T01:05:42.216Z"
modified: "2025-10-24T17:49:24.456Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1585"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1585"
    url: "https://attack.mitre.org/techniques/T1585"
  - source_name: "Free Trial PurpleUrchin"
    url: "https://unit42.paloaltonetworks.com/purpleurchin-steals-cloud-resources/"
  - source_name: "NEWSCASTER2014"
    url: "https://www.securityweek.com/iranian-hackers-targeted-us-officials-elaborate-social-media-attack-operation"
  - source_name: "Mandiant APT1"
    url: "https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf"
  - source_name: "BlackHatRobinSage"
    url: "http://media.blackhat.com/bh-us-10/whitepapers/Ryan/BlackHat-USA-2010-Ryan-Getting-In-Bed-With-Robin-Sage-v1.0.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/resource-development"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0042"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0052"
  - "DC0085"
tools: []
---

Adversaries may create and cultivate accounts with services that can be used during targeting. Adversaries can create accounts that can be used to build a persona to further operations. Persona development consists of the development of public information, presence, history and appropriate affiliations. This development could be applied to social media, website, or other publicly available information that could be referenced and scrutinized for legitimacy over the course of an operation using that persona or identity.([NEWSCASTER2014](https://www.securityweek.com/iranian-hackers-targeted-us-officials-elaborate-social-media-attack-operation))([BlackHatRobinSage](http://media.blackhat.com/bh-us-10/whitepapers/Ryan/BlackHat-USA-2010-Ryan-Getting-In-Bed-With-Robin-Sage-v1.0.pdf))

For operations incorporating social engineering, the utilization of an online persona may be important. These personas may be fictitious or impersonate real people. The persona may exist on a single site or across multiple sites (ex: Facebook, LinkedIn, Twitter, Google, GitHub, Docker Hub, etc.). Establishing a persona may require development of additional documentation to make them seem real. This could include filling out profile information, developing social networks, or incorporating photos.([NEWSCASTER2014](https://www.securityweek.com/iranian-hackers-targeted-us-officials-elaborate-social-media-attack-operation))([BlackHatRobinSage](http://media.blackhat.com/bh-us-10/whitepapers/Ryan/BlackHat-USA-2010-Ryan-Getting-In-Bed-With-Robin-Sage-v1.0.pdf))

Establishing accounts can also include the creation of accounts with email providers, which may be directly leveraged for [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]] or [[kb/mitre/techniques/T1566-phishing|Phishing]].([Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf)) In addition, establishing accounts may allow adversaries to abuse free services, such as registering for trial periods to [[kb/mitre/techniques/T1583-acquire-infrastructure|Acquire Infrastructure]] for malicious purposes.([Free Trial PurpleUrchin](https://unit42.paloaltonetworks.com/purpleurchin-steals-cloud-resources/))


**Tactics:** [[kb/mitre/tactics/TA0042-resource-development|TA0042 Resource Development]]  
**Technique:** [[kb/mitre/techniques/T1585-establish-accounts|T1585 Establish Accounts]]

- [[ws/mitre/techniques/T1585-establish-accounts-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0873 Detection of Establish Accounts](https://attack.mitre.org/detectionstrategies/DET0873)

## Data Components

- [[kb/mitre/data-components/DC0052-social-media|DC0052 Social Media]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Free Trial PurpleUrchin](https://unit42.paloaltonetworks.com/purpleurchin-steals-cloud-resources/)
- [NEWSCASTER2014](https://www.securityweek.com/iranian-hackers-targeted-us-officials-elaborate-social-media-attack-operation)
- [Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf)
- [BlackHatRobinSage](http://media.blackhat.com/bh-us-10/whitepapers/Ryan/BlackHat-USA-2010-Ryan-Getting-In-Bed-With-Robin-Sage-v1.0.pdf)
