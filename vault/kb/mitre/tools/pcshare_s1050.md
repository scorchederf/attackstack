---
title: "PcShare"
mitre_id: "S1050"
type: "tool"
stix_id: "tool--3a53b207-aba2-4a2b-9cdb-273d633669e7"
created: "2022-10-13T14:07:52.541Z"
modified: "2024-04-11T00:28:17.175Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1050"
external_references:
  - source_name: "mitre-attack"
    external_id: "S1050"
    url: "https://attack.mitre.org/software/S1050"
  - source_name: "GitHub PcShare 2014"
    url: "https://github.com/LiveMirror/pcshare"
  - source_name: "Bitdefender FunnyDream Campaign November 2020"
    url: "https://www.bitdefender.com/files/News/CaseStudies/study/379/Bitdefender-Whitepaper-Chinese-APT.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "PcShare"
platforms:
  - "Windows"
techniques:
  - "T1005"
  - "T1012"
  - "T1016"
  - "T1027.013"
  - "T1027.015"
  - "T1036.001"
  - "T1036.005"
  - "T1041"
  - "T1055"
  - "T1056.001"
  - "T1057"
  - "T1059.003"
  - "T1070.004"
  - "T1071.001"
  - "T1106"
  - "T1112"
  - "T1113"
  - "T1125"
  - "T1140"
  - "T1218.011"
  - "T1546.015"
---

[[kb/mitre/tools/pcshare_s1050|PcShare]] is an open source remote access tool that has been modified and used by Chinese threat actors, most notably during the FunnyDream campaign since late 2018.([Bitdefender FunnyDream Campaign November 2020](https://www.bitdefender.com/files/News/CaseStudies/study/379/Bitdefender-Whitepaper-Chinese-APT.pdf))([GitHub PcShare 2014](https://github.com/LiveMirror/pcshare))

- [[ws/mitre/tools/pcshare_s1050-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1012-query-registry|T1012 Query Registry]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1027.013-encrypted-encoded-file|T1027.013 Encrypted/Encoded File]]
- [[kb/mitre/techniques/T1027.015-compression|T1027.015 Compression]]
- [[kb/mitre/techniques/T1036.001-invalid-code-signature|T1036.001 Invalid Code Signature]]
- [[kb/mitre/techniques/T1036.005-match-legitimate-resource-name-or-location|T1036.005 Match Legitimate Resource Name or Location]]
- [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|T1041 Exfiltration Over C2 Channel]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1070.004-file-deletion|T1070.004 File Deletion]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]
- [[kb/mitre/techniques/T1140-deobfuscate-decode-files-or-information|T1140 Deobfuscate/Decode Files or Information]]
- [[kb/mitre/techniques/T1218.011-rundll32|T1218.011 Rundll32]]
- [[kb/mitre/techniques/T1546.015-component-object-model-hijacking|T1546.015 Component Object Model Hijacking]]

## References

- [GitHub PcShare 2014](https://github.com/LiveMirror/pcshare)
- [Bitdefender FunnyDream Campaign November 2020](https://www.bitdefender.com/files/News/CaseStudies/study/379/Bitdefender-Whitepaper-Chinese-APT.pdf)
