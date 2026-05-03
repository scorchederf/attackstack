---
title: "CSPY Downloader"
mitre_id: "S0527"
type: "tool"
stix_id: "tool--5256c0f8-9108-4c92-8b09-482dfacdcd94"
created: "2020-11-09T14:30:35.202Z"
modified: "2025-04-16T20:38:52.033Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0527"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0527"
    url: "https://attack.mitre.org/software/S0527"
  - source_name: "Cybereason Kimsuky November 2020"
    url: "https://www.cybereason.com/blog/back-to-the-future-inside-the-kimsuky-kgh-spyware-suite"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "CSPY Downloader"
platforms:
  - "Windows"
techniques:
  - "T1027.002"
  - "T1036.004"
  - "T1053.005"
  - "T1070"
  - "T1070.004"
  - "T1071.001"
  - "T1105"
  - "T1112"
  - "T1204.002"
  - "T1497.001"
  - "T1548.002"
  - "T1553.002"
---

[[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader]] is a tool designed to evade analysis and download additional payloads used by [Kimsuky](https://attack.mitre.org/groups/G0094).([Cybereason Kimsuky November 2020](https://www.cybereason.com/blog/back-to-the-future-inside-the-kimsuky-kgh-spyware-suite))

- [[ws/mitre/tools/cspy_downloader_s0527-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1027.002-software-packing|T1027.002 Software Packing]]
- [[kb/mitre/techniques/T1036.004-masquerade-task-or-service|T1036.004 Masquerade Task or Service]]
- [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
- [[kb/mitre/techniques/T1070-indicator-removal|T1070 Indicator Removal]]
  - [[kb/mitre/techniques/T1070.004-file-deletion|T1070.004 File Deletion]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1204.002-malicious-file|T1204.002 Malicious File]]
- [[kb/mitre/techniques/T1497.001-system-checks|T1497.001 System Checks]]
- [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
- [[kb/mitre/techniques/T1553.002-code-signing|T1553.002 Code Signing]]

## References

- [Cybereason Kimsuky November 2020](https://www.cybereason.com/blog/back-to-the-future-inside-the-kimsuky-kgh-spyware-suite)
