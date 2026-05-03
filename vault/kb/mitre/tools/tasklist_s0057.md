---
title: "Tasklist"
mitre_id: "S0057"
type: "tool"
stix_id: "tool--2e45723a-31da-4a7e-aaa6-e01998a6788f"
created: "2017-05-31T21:32:39.233Z"
modified: "2026-04-17T14:20:48.948Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0057"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0057"
    url: "https://attack.mitre.org/software/S0057"
  - source_name: "Microsoft Tasklist"
    url: "https://technet.microsoft.com/en-us/library/bb491010.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases:
  - "Tasklist"
platforms: []
techniques:
  - "T1007"
  - "T1057"
  - "T1518.001"
---

The [[kb/mitre/tools/tasklist_s0057|Tasklist]] utility displays a list of applications and services with their Process IDs (PID) for all tasks running on either a local or a remote computer. It is packaged with Windows operating systems and can be executed from the command-line interface. ([Microsoft Tasklist](https://technet.microsoft.com/en-us/library/bb491010.aspx))

- [[ws/mitre/tools/tasklist_s0057-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1007-system-service-discovery|T1007 System Service Discovery]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1518.001-security-software-discovery|T1518.001 Security Software Discovery]]

## References

- [Microsoft Tasklist](https://technet.microsoft.com/en-us/library/bb491010.aspx)
