---
title: "Initial Access"
mitre_id: "TA0001"
type: "tactic"
stix_id: "x-mitre-tactic--ffd5bcee-6e16-4dd2-8eca-7b3beedf33ca"
created: "2018-10-17T00:14:20.652Z"
modified: "2025-04-25T14:45:36.917Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0001"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0001"
    url: "https://attack.mitre.org/tactics/TA0001"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/initial-access"
shortname: "initial-access"
technique_count: 22
techniques:
  - "T1078"
  - "T1078.001"
  - "T1078.002"
  - "T1078.003"
  - "T1078.004"
  - "T1091"
  - "T1133"
  - "T1189"
  - "T1190"
  - "T1195"
  - "T1195.001"
  - "T1195.002"
  - "T1195.003"
  - "T1199"
  - "T1200"
  - "T1566"
  - "T1566.001"
  - "T1566.002"
  - "T1566.003"
  - "T1566.004"
  - "T1659"
  - "T1669"
---

The adversary is trying to get into your network.

Initial Access consists of techniques that use various entry vectors to gain their initial foothold within a network. Techniques used to gain a foothold include targeted spearphishing and exploiting weaknesses on public-facing web servers. Footholds gained through initial access may allow for continued access, like valid accounts and use of external remote services, or may be limited-use due to changing passwords.

- [[ws/mitre/tactics/TA0001-initial-access-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1078-valid-accounts|T1078 Valid Accounts]]
  - [[kb/mitre/techniques/T1078.001-default-accounts|T1078.001 Default Accounts]]
  - [[kb/mitre/techniques/T1078.002-domain-accounts|T1078.002 Domain Accounts]]
  - [[kb/mitre/techniques/T1078.003-local-accounts|T1078.003 Local Accounts]]
  - [[kb/mitre/techniques/T1078.004-cloud-accounts|T1078.004 Cloud Accounts]]
- [[kb/mitre/techniques/T1091-replication-through-removable-media|T1091 Replication Through Removable Media]]
- [[kb/mitre/techniques/T1133-external-remote-services|T1133 External Remote Services]]
- [[kb/mitre/techniques/T1189-drive-by-compromise|T1189 Drive-by Compromise]]
- [[kb/mitre/techniques/T1190-exploit-public-facing-application|T1190 Exploit Public-Facing Application]]
- [[kb/mitre/techniques/T1195-supply-chain-compromise|T1195 Supply Chain Compromise]]
  - [[kb/mitre/techniques/T1195.001-compromise-software-dependencies-and-development-tools|T1195.001 Compromise Software Dependencies and Development Tools]]
  - [[kb/mitre/techniques/T1195.002-compromise-software-supply-chain|T1195.002 Compromise Software Supply Chain]]
  - [[kb/mitre/techniques/T1195.003-compromise-hardware-supply-chain|T1195.003 Compromise Hardware Supply Chain]]
- [[kb/mitre/techniques/T1199-trusted-relationship|T1199 Trusted Relationship]]
- [[kb/mitre/techniques/T1200-hardware-additions|T1200 Hardware Additions]]
- [[kb/mitre/techniques/T1566-phishing|T1566 Phishing]]
  - [[kb/mitre/techniques/T1566.001-spearphishing-attachment|T1566.001 Spearphishing Attachment]]
  - [[kb/mitre/techniques/T1566.002-spearphishing-link|T1566.002 Spearphishing Link]]
  - [[kb/mitre/techniques/T1566.003-spearphishing-via-service|T1566.003 Spearphishing via Service]]
  - [[kb/mitre/techniques/T1566.004-spearphishing-voice|T1566.004 Spearphishing Voice]]
- [[kb/mitre/techniques/T1659-content-injection|T1659 Content Injection]]
- [[kb/mitre/techniques/T1669-wi-fi-networks|T1669 Wi-Fi Networks]]

## References

None.
