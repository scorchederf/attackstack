---
title: "Imminent Monitor"
mitre_id: "S0434"
type: "tool"
stix_id: "tool--8f8cd191-902c-4e83-bf20-b57c8c4640e9"
created: "2020-05-05T18:45:36.358Z"
modified: "2023-10-03T19:35:03.646Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Jose Luis S\u00e1nchez Martinez"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0434"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0434"
    url: "https://attack.mitre.org/software/S0434"
  - source_name: "Imminent Unit42 Dec2019"
    url: "https://unit42.paloaltonetworks.com/imminent-monitor-a-rat-down-under/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Imminent Monitor"
platforms:
  - "Windows"
techniques:
  - "T1021.001"
  - "T1027"
  - "T1041"
  - "T1056.001"
  - "T1057"
  - "T1059"
  - "T1070.004"
  - "T1083"
  - "T1106"
  - "T1123"
  - "T1125"
  - "T1140"
  - "T1496.001"
  - "T1555.003"
  - "T1564.001"
  - "T1685"
---

[[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor]] was a commodity remote access tool (RAT) offered for sale from 2012 until 2019, when an operation was conducted to take down the Imminent Monitor infrastructure. Various cracked versions and variations of this RAT are still in circulation.([Imminent Unit42 Dec2019](https://unit42.paloaltonetworks.com/imminent-monitor-a-rat-down-under/))

- [[ws/mitre/tools/imminent_monitor_s0434-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1021.001-remote-desktop-protocol|T1021.001 Remote Desktop Protocol]]
- [[kb/mitre/techniques/T1027-obfuscated-files-or-information|T1027 Obfuscated Files or Information]]
- [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|T1041 Exfiltration Over C2 Channel]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]
- [[kb/mitre/techniques/T1070.004-file-deletion|T1070.004 File Deletion]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1123-audio-capture|T1123 Audio Capture]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]
- [[kb/mitre/techniques/T1140-deobfuscate-decode-files-or-information|T1140 Deobfuscate/Decode Files or Information]]
- [[kb/mitre/techniques/T1496.001-compute-hijacking|T1496.001 Compute Hijacking]]
- [[kb/mitre/techniques/T1555.003-credentials-from-web-browsers|T1555.003 Credentials from Web Browsers]]
- [[kb/mitre/techniques/T1564.001-hidden-files-and-directories|T1564.001 Hidden Files and Directories]]
- [[kb/mitre/techniques/T1685-disable-or-modify-tools|T1685 Disable or Modify Tools]]

## References

- [Imminent Unit42 Dec2019](https://unit42.paloaltonetworks.com/imminent-monitor-a-rat-down-under/)
