---
title: "Pupy"
mitre_id: "S0192"
type: "tool"
stix_id: "tool--cb69b20d-56d0-41ab-8440-4a4b251614d4"
created: "2018-04-18T17:59:24.739Z"
modified: "2023-09-28T21:08:47.128Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0192"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0192"
    url: "https://attack.mitre.org/software/S0192"
  - source_name: "GitHub Pupy"
    url: "https://github.com/n1nj4sec/pupy"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/android"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "Pupy"
platforms:
  - "Linux"
  - "Windows"
  - "macOS"
  - "Android"
techniques:
  - "T1003.001"
  - "T1003.004"
  - "T1003.005"
  - "T1016"
  - "T1021.001"
  - "T1033"
  - "T1041"
  - "T1046"
  - "T1049"
  - "T1055.001"
  - "T1056.001"
  - "T1057"
  - "T1059.001"
  - "T1059.006"
  - "T1071.001"
  - "T1082"
  - "T1083"
  - "T1087.001"
  - "T1105"
  - "T1113"
  - "T1114.001"
  - "T1123"
  - "T1125"
  - "T1134.001"
  - "T1135"
  - "T1136.001"
  - "T1136.002"
  - "T1497.001"
  - "T1543.002"
  - "T1547.001"
  - "T1547.013"
  - "T1548.002"
  - "T1550.003"
  - "T1552.001"
  - "T1555"
  - "T1555.003"
  - "T1557.001"
  - "T1560.001"
  - "T1569.002"
  - "T1573.002"
  - "T1685.005"
---

[[kb/mitre/tools/pupy_s0192|Pupy]] is an open source, cross-platform (Windows, Linux, OSX, Android) remote administration and post-exploitation tool. ([GitHub Pupy](https://github.com/n1nj4sec/pupy)) It is written in Python and can be generated as a payload in several different ways (Windows exe, Python file, PowerShell oneliner/file, Linux elf, APK, Rubber Ducky, etc.). ([GitHub Pupy](https://github.com/n1nj4sec/pupy)) [[kb/mitre/tools/pupy_s0192|Pupy]] is publicly available on GitHub. ([GitHub Pupy](https://github.com/n1nj4sec/pupy))

- [[ws/mitre/tools/pupy_s0192-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
- [[kb/mitre/techniques/T1003.004-lsa-secrets|T1003.004 LSA Secrets]]
- [[kb/mitre/techniques/T1003.005-cached-domain-credentials|T1003.005 Cached Domain Credentials]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1021.001-remote-desktop-protocol|T1021.001 Remote Desktop Protocol]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|T1041 Exfiltration Over C2 Channel]]
- [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]
- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]
- [[kb/mitre/techniques/T1055.001-dynamic-link-library-injection|T1055.001 Dynamic-link Library Injection]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1059.006-python|T1059.006 Python]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1087.001-local-account|T1087.001 Local Account]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1114.001-local-email-collection|T1114.001 Local Email Collection]]
- [[kb/mitre/techniques/T1123-audio-capture|T1123 Audio Capture]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]
- [[kb/mitre/techniques/T1134.001-token-impersonation-theft|T1134.001 Token Impersonation/Theft]]
- [[kb/mitre/techniques/T1135-network-share-discovery|T1135 Network Share Discovery]]
- [[kb/mitre/techniques/T1136.001-local-account|T1136.001 Local Account]]
- [[kb/mitre/techniques/T1136.002-domain-account|T1136.002 Domain Account]]
- [[kb/mitre/techniques/T1497.001-system-checks|T1497.001 System Checks]]
- [[kb/mitre/techniques/T1543.002-systemd-service|T1543.002 Systemd Service]]
- [[kb/mitre/techniques/T1547.001-registry-run-keys-startup-folder|T1547.001 Registry Run Keys / Startup Folder]]
- [[kb/mitre/techniques/T1547.013-xdg-autostart-entries|T1547.013 XDG Autostart Entries]]
- [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
- [[kb/mitre/techniques/T1550.003-pass-the-ticket|T1550.003 Pass the Ticket]]
- [[kb/mitre/techniques/T1552.001-credentials-in-files|T1552.001 Credentials In Files]]
- [[kb/mitre/techniques/T1555-credentials-from-password-stores|T1555 Credentials from Password Stores]]
  - [[kb/mitre/techniques/T1555.003-credentials-from-web-browsers|T1555.003 Credentials from Web Browsers]]
- [[kb/mitre/techniques/T1557.001-name-resolution-poisoning-and-smb-relay|T1557.001 Name Resolution Poisoning and SMB Relay]]
- [[kb/mitre/techniques/T1560.001-archive-via-utility|T1560.001 Archive via Utility]]
- [[kb/mitre/techniques/T1569.002-service-execution|T1569.002 Service Execution]]
- [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|T1573.002 Asymmetric Cryptography]]
- [[kb/mitre/techniques/T1685.005-clear-windows-event-logs|T1685.005 Clear Windows Event Logs]]

## References

- [GitHub Pupy](https://github.com/n1nj4sec/pupy)
