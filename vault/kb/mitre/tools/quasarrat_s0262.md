---
title: "QuasarRAT"
mitre_id: "S0262"
type: "tool"
stix_id: "tool--da04ac30-27da-4959-a67d-450ce47d9470"
created: "2018-10-17T00:14:20.652Z"
modified: "2026-04-17T19:56:22.409Z"
version: "2.2"
domains:
  - "enterprise-attack"
contributors:
  - "Kyaw Pyiyt Htet, @KyawPyiytHtet"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0262"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0262"
    url: "https://attack.mitre.org/software/S0262"
  - source_name: "QuasarRAT"
  - source_name: "xRAT"
  - source_name: "Securelist APT10 March 2021"
    url: "https://securelist.com/apt10-sophisticated-multi-layered-loader-ecipekac-discovered-in-a41apt-campaign/101519/"
  - source_name: "TrendMicro Patchwork Dec 2017"
    url: "https://documents.trendmicro.com/assets/tech-brief-untangling-the-patchwork-cyberespionage-group.pdf"
  - source_name: "GitHub QuasarRAT"
    url: "https://github.com/quasar/QuasarRAT"
  - source_name: "Volexity Patchwork June 2018"
    url: "https://www.volexity.com/blog/2018/06/07/patchwork-apt-group-targets-us-think-tanks/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "QuasarRAT"
  - "xRAT"
platforms:
  - "Windows"
techniques:
  - "T1005"
  - "T1010"
  - "T1016"
  - "T1021.001"
  - "T1033"
  - "T1053.005"
  - "T1056.001"
  - "T1059.003"
  - "T1082"
  - "T1090"
  - "T1095"
  - "T1105"
  - "T1112"
  - "T1125"
  - "T1547.001"
  - "T1548.002"
  - "T1552.001"
  - "T1553.002"
  - "T1555"
  - "T1555.003"
  - "T1564.001"
  - "T1564.003"
  - "T1571"
  - "T1573.001"
  - "T1614"
---

[[kb/mitre/tools/quasarrat_s0262|QuasarRAT]] is an open-source, remote access tool that has been publicly available on GitHub since at least 2014. [[kb/mitre/tools/quasarrat_s0262|QuasarRAT]] is developed in the C# language.([GitHub QuasarRAT](https://github.com/quasar/QuasarRAT))([Volexity Patchwork June 2018](https://www.volexity.com/blog/2018/06/07/patchwork-apt-group-targets-us-think-tanks/))

- [[ws/mitre/tools/quasarrat_s0262-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1010-application-window-discovery|T1010 Application Window Discovery]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1021.001-remote-desktop-protocol|T1021.001 Remote Desktop Protocol]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1090-proxy|T1090 Proxy]]
- [[kb/mitre/techniques/T1095-non-application-layer-protocol|T1095 Non-Application Layer Protocol]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]
- [[kb/mitre/techniques/T1547.001-registry-run-keys-startup-folder|T1547.001 Registry Run Keys / Startup Folder]]
- [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
- [[kb/mitre/techniques/T1552.001-credentials-in-files|T1552.001 Credentials In Files]]
- [[kb/mitre/techniques/T1553.002-code-signing|T1553.002 Code Signing]]
- [[kb/mitre/techniques/T1555-credentials-from-password-stores|T1555 Credentials from Password Stores]]
  - [[kb/mitre/techniques/T1555.003-credentials-from-web-browsers|T1555.003 Credentials from Web Browsers]]
- [[kb/mitre/techniques/T1564.001-hidden-files-and-directories|T1564.001 Hidden Files and Directories]]
- [[kb/mitre/techniques/T1564.003-hidden-window|T1564.003 Hidden Window]]
- [[kb/mitre/techniques/T1571-non-standard-port|T1571 Non-Standard Port]]
- [[kb/mitre/techniques/T1573.001-symmetric-cryptography|T1573.001 Symmetric Cryptography]]
- [[kb/mitre/techniques/T1614-system-location-discovery|T1614 System Location Discovery]]

## References

- [GitHub QuasarRAT](https://github.com/quasar/QuasarRAT)
- [Volexity Patchwork June 2018](https://www.volexity.com/blog/2018/06/07/patchwork-apt-group-targets-us-think-tanks/)
