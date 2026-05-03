---
title: "AsyncRAT"
mitre_id: "S1087"
type: "tool"
stix_id: "tool--6a5947f3-1a36-4653-8734-526df3e1d28d"
created: "2023-09-20T17:32:59.932Z"
modified: "2023-10-10T17:19:12.868Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Aaron Jornet"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1087"
external_references:
  - source_name: "mitre-attack"
    external_id: "S1087"
    url: "https://attack.mitre.org/software/S1087"
  - source_name: "Telefonica Snip3 December 2021"
    url: "https://telefonicatech.com/blog/snip3-investigacion-malware"
  - source_name: "Morphisec Snip3 May 2021"
    url: "https://blog.morphisec.com/revealing-the-snip3-crypter-a-highly-evasive-rat-loader"
  - source_name: "Cisco Operation Layover September 2021"
    url: "https://blog.talosintelligence.com/operation-layover-how-we-tracked-attack/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "AsyncRAT"
platforms:
  - "Windows"
techniques:
  - "T1016"
  - "T1033"
  - "T1053.005"
  - "T1056.001"
  - "T1057"
  - "T1059.003"
  - "T1090.003"
  - "T1105"
  - "T1106"
  - "T1113"
  - "T1124"
  - "T1125"
  - "T1204.002"
  - "T1497.001"
  - "T1564.003"
  - "T1566.001"
  - "T1568"
  - "T1568.002"
  - "T1622"
  - "T1680"
---

[[kb/mitre/tools/asyncrat_s1087|AsyncRAT]] is an open-source remote access tool originally available through the NYANxCAT Github repository that has been used in malicious campaigns.([Morphisec Snip3 May 2021](https://blog.morphisec.com/revealing-the-snip3-crypter-a-highly-evasive-rat-loader))([Cisco Operation Layover September 2021](https://blog.talosintelligence.com/operation-layover-how-we-tracked-attack/))([Telefonica Snip3 December 2021](https://telefonicatech.com/blog/snip3-investigacion-malware))

- [[ws/mitre/tools/asyncrat_s1087-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1090.003-multi-hop-proxy|T1090.003 Multi-hop Proxy]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1124-system-time-discovery|T1124 System Time Discovery]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]
- [[kb/mitre/techniques/T1204.002-malicious-file|T1204.002 Malicious File]]
- [[kb/mitre/techniques/T1497.001-system-checks|T1497.001 System Checks]]
- [[kb/mitre/techniques/T1564.003-hidden-window|T1564.003 Hidden Window]]
- [[kb/mitre/techniques/T1566.001-spearphishing-attachment|T1566.001 Spearphishing Attachment]]
- [[kb/mitre/techniques/T1568-dynamic-resolution|T1568 Dynamic Resolution]]
  - [[kb/mitre/techniques/T1568.002-domain-generation-algorithms|T1568.002 Domain Generation Algorithms]]
- [[kb/mitre/techniques/T1622-debugger-evasion|T1622 Debugger Evasion]]
- [[kb/mitre/techniques/T1680-local-storage-discovery|T1680 Local Storage Discovery]]

## References

- [Telefonica Snip3 December 2021](https://telefonicatech.com/blog/snip3-investigacion-malware)
- [Morphisec Snip3 May 2021](https://blog.morphisec.com/revealing-the-snip3-crypter-a-highly-evasive-rat-loader)
- [Cisco Operation Layover September 2021](https://blog.talosintelligence.com/operation-layover-how-we-tracked-attack/)
