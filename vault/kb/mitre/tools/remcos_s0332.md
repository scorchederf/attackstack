---
title: "Remcos"
mitre_id: "S0332"
type: "tool"
stix_id: "tool--7cd0bc75-055b-4098-a00e-83dc8beaff14"
created: "2019-01-29T18:55:20.245Z"
modified: "2026-04-23T03:33:15.712Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0332"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0332"
    url: "https://attack.mitre.org/software/S0332"
  - source_name: "Remcos"
  - source_name: "Fortinet Remcos Feb 2017"
    url: "https://www.fortinet.com/blog/threat-research/remcos-a-new-rat-in-the-wild-2.html"
  - source_name: "Talos Remcos Aug 2018"
    url: "https://blog.talosintelligence.com/2018/08/picking-apart-remcos.html"
  - source_name: "Riskiq Remcos Jan 2018"
    url: "https://web.archive.org/web/20180124082756/https://www.riskiq.com/blog/labs/spear-phishing-turkish-defense-contractors/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Remcos"
platforms:
  - "Windows"
techniques:
  - "T1010"
  - "T1012"
  - "T1027"
  - "T1027.013"
  - "T1033"
  - "T1055"
  - "T1056.001"
  - "T1057"
  - "T1059.003"
  - "T1059.005"
  - "T1059.006"
  - "T1059.007"
  - "T1070"
  - "T1070.004"
  - "T1082"
  - "T1083"
  - "T1090"
  - "T1105"
  - "T1112"
  - "T1113"
  - "T1115"
  - "T1123"
  - "T1125"
  - "T1132.001"
  - "T1204.002"
  - "T1491.001"
  - "T1497.001"
  - "T1529"
  - "T1543.003"
  - "T1547.001"
  - "T1548.002"
  - "T1560.001"
  - "T1564"
  - "T1564.003"
  - "T1566.001"
  - "T1568"
  - "T1573.002"
  - "T1614"
---

[[kb/mitre/tools/remcos_s0332|Remcos]] is a closed-source tool that is marketed as a remote control and surveillance software by a company called Breaking Security. [[kb/mitre/tools/remcos_s0332|Remcos]] has been observed being used in malware campaigns.([Riskiq Remcos Jan 2018](https://web.archive.org/web/20180124082756/https://www.riskiq.com/blog/labs/spear-phishing-turkish-defense-contractors/))([Talos Remcos Aug 2018](https://blog.talosintelligence.com/2018/08/picking-apart-remcos.html))

- [[ws/mitre/tools/remcos_s0332-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1010-application-window-discovery|T1010 Application Window Discovery]]
- [[kb/mitre/techniques/T1012-query-registry|T1012 Query Registry]]
- [[kb/mitre/techniques/T1027-obfuscated-files-or-information|T1027 Obfuscated Files or Information]]
  - [[kb/mitre/techniques/T1027.013-encrypted-encoded-file|T1027.013 Encrypted/Encoded File]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1059.005-visual-basic|T1059.005 Visual Basic]]
- [[kb/mitre/techniques/T1059.006-python|T1059.006 Python]]
- [[kb/mitre/techniques/T1059.007-javascript|T1059.007 JavaScript]]
- [[kb/mitre/techniques/T1070-indicator-removal|T1070 Indicator Removal]]
  - [[kb/mitre/techniques/T1070.004-file-deletion|T1070.004 File Deletion]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1090-proxy|T1090 Proxy]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1115-clipboard-data|T1115 Clipboard Data]]
- [[kb/mitre/techniques/T1123-audio-capture|T1123 Audio Capture]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]
- [[kb/mitre/techniques/T1132.001-standard-encoding|T1132.001 Standard Encoding]]
- [[kb/mitre/techniques/T1204.002-malicious-file|T1204.002 Malicious File]]
- [[kb/mitre/techniques/T1491.001-internal-defacement|T1491.001 Internal Defacement]]
- [[kb/mitre/techniques/T1497.001-system-checks|T1497.001 System Checks]]
- [[kb/mitre/techniques/T1529-system-shutdown-reboot|T1529 System Shutdown/Reboot]]
- [[kb/mitre/techniques/T1543.003-windows-service|T1543.003 Windows Service]]
- [[kb/mitre/techniques/T1547.001-registry-run-keys-startup-folder|T1547.001 Registry Run Keys / Startup Folder]]
- [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
- [[kb/mitre/techniques/T1560.001-archive-via-utility|T1560.001 Archive via Utility]]
- [[kb/mitre/techniques/T1564-hide-artifacts|T1564 Hide Artifacts]]
  - [[kb/mitre/techniques/T1564.003-hidden-window|T1564.003 Hidden Window]]
- [[kb/mitre/techniques/T1566.001-spearphishing-attachment|T1566.001 Spearphishing Attachment]]
- [[kb/mitre/techniques/T1568-dynamic-resolution|T1568 Dynamic Resolution]]
- [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|T1573.002 Asymmetric Cryptography]]
- [[kb/mitre/techniques/T1614-system-location-discovery|T1614 System Location Discovery]]

## References

- [Talos Remcos Aug 2018](https://blog.talosintelligence.com/2018/08/picking-apart-remcos.html)
- [Riskiq Remcos Jan 2018](https://web.archive.org/web/20180124082756/https://www.riskiq.com/blog/labs/spear-phishing-turkish-defense-contractors/)
