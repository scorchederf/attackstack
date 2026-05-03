---
title: "ShimRatReporter"
mitre_id: "S0445"
type: "tool"
stix_id: "tool--115f88dd-0618-4389-83cb-98d33ae81848"
created: "2020-05-12T21:29:48.294Z"
modified: "2025-04-25T14:45:13.595Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0445"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0445"
    url: "https://attack.mitre.org/software/S0445"
  - source_name: "FOX-IT May 2016 Mofang"
    url: "https://foxitsecurity.files.wordpress.com/2016/06/fox-it_mofang_threatreport_tlp-white.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "ShimRatReporter"
platforms:
  - "Windows"
techniques:
  - "T1016"
  - "T1020"
  - "T1027"
  - "T1036.005"
  - "T1041"
  - "T1049"
  - "T1057"
  - "T1069"
  - "T1071.001"
  - "T1082"
  - "T1087"
  - "T1105"
  - "T1106"
  - "T1119"
  - "T1518"
  - "T1560"
---

[[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter]] is a tool used by suspected Chinese adversary [Mofang](https://attack.mitre.org/groups/G0103) to automatically conduct initial discovery. The details from this discovery are used to customize follow-on payloads (such as [ShimRat](https://attack.mitre.org/software/S0444)) as well as set up faux infrastructure which mimics the adversary's targets. [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter]] has been used in campaigns targeting multiple countries and sectors including government, military, critical infrastructure, automobile, and weapons development.([FOX-IT May 2016 Mofang](https://foxitsecurity.files.wordpress.com/2016/06/fox-it_mofang_threatreport_tlp-white.pdf))

- [[ws/mitre/tools/shimratreporter_s0445-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1020-automated-exfiltration|T1020 Automated Exfiltration]]
- [[kb/mitre/techniques/T1027-obfuscated-files-or-information|T1027 Obfuscated Files or Information]]
- [[kb/mitre/techniques/T1036.005-match-legitimate-resource-name-or-location|T1036.005 Match Legitimate Resource Name or Location]]
- [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|T1041 Exfiltration Over C2 Channel]]
- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1069-permission-groups-discovery|T1069 Permission Groups Discovery]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1087-account-discovery|T1087 Account Discovery]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1119-automated-collection|T1119 Automated Collection]]
- [[kb/mitre/techniques/T1518-software-discovery|T1518 Software Discovery]]
- [[kb/mitre/techniques/T1560-archive-collected-data|T1560 Archive Collected Data]]

## References

- [FOX-IT May 2016 Mofang](https://foxitsecurity.files.wordpress.com/2016/06/fox-it_mofang_threatreport_tlp-white.pdf)
