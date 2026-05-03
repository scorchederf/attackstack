---
title: "MCMD"
mitre_id: "S0500"
type: "tool"
stix_id: "tool--975737f1-b10d-476f-8bda-3ec26ea57172"
created: "2020-08-13T17:15:25.702Z"
modified: "2026-04-17T14:07:56.328Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0500"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0500"
    url: "https://attack.mitre.org/software/S0500"
  - source_name: "Secureworks MCMD July 2019"
    url: "https://www.secureworks.com/research/mcmd-malware-analysis"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "MCMD"
platforms:
  - "Windows"
techniques:
  - "T1005"
  - "T1027"
  - "T1036.005"
  - "T1053.005"
  - "T1059.003"
  - "T1070.009"
  - "T1071.001"
  - "T1105"
  - "T1547.001"
  - "T1564.003"
---

[[kb/mitre/tools/mcmd_s0500|MCMD]] is a remote access tool that provides remote command shell capability used by [Dragonfly](https://attack.mitre.org/groups/G0035).([Secureworks MCMD July 2019](https://www.secureworks.com/research/mcmd-malware-analysis))

- [[ws/mitre/tools/mcmd_s0500-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1027-obfuscated-files-or-information|T1027 Obfuscated Files or Information]]
- [[kb/mitre/techniques/T1036.005-match-legitimate-resource-name-or-location|T1036.005 Match Legitimate Resource Name or Location]]
- [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1070.009-clear-persistence|T1070.009 Clear Persistence]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1547.001-registry-run-keys-startup-folder|T1547.001 Registry Run Keys / Startup Folder]]
- [[kb/mitre/techniques/T1564.003-hidden-window|T1564.003 Hidden Window]]

## References

- [Secureworks MCMD July 2019](https://www.secureworks.com/research/mcmd-malware-analysis)
