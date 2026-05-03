---
title: "CARROTBALL"
mitre_id: "S0465"
type: "tool"
stix_id: "tool--5fc81b43-62b5-41b1-9113-c79ae5f030c4"
created: "2020-06-02T19:10:29.513Z"
modified: "2025-04-25T14:45:20.112Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0465"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0465"
    url: "https://attack.mitre.org/software/S0465"
  - source_name: "Unit 42 CARROTBAT January 2020"
    url: "https://unit42.paloaltonetworks.com/the-fractured-statue-campaign-u-s-government-targeted-in-spear-phishing-attacks/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "CARROTBALL"
platforms:
  - "Windows"
techniques:
  - "T1027"
  - "T1071.002"
  - "T1105"
  - "T1204.002"
---

[[kb/mitre/tools/carrotball_s0465|CARROTBALL]] is an FTP downloader utility that has been in use since at least 2019. [[kb/mitre/tools/carrotball_s0465|CARROTBALL]] has been used as a downloader to install [SYSCON](https://attack.mitre.org/software/S0464).([Unit 42 CARROTBAT January 2020](https://unit42.paloaltonetworks.com/the-fractured-statue-campaign-u-s-government-targeted-in-spear-phishing-attacks/))

- [[ws/mitre/tools/carrotball_s0465-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1027-obfuscated-files-or-information|T1027 Obfuscated Files or Information]]
- [[kb/mitre/techniques/T1071.002-file-transfer-protocols|T1071.002 File Transfer Protocols]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1204.002-malicious-file|T1204.002 Malicious File]]

## References

- [Unit 42 CARROTBAT January 2020](https://unit42.paloaltonetworks.com/the-fractured-statue-campaign-u-s-government-targeted-in-spear-phishing-attacks/)
