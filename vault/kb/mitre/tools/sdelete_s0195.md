---
title: "SDelete"
mitre_id: "S0195"
type: "tool"
stix_id: "tool--d8d19e33-94fd-4aa3-b94a-08ee801a2153"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-04-25T14:45:30.257Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0195"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0195"
    url: "https://attack.mitre.org/software/S0195"
  - source_name: "SDelete"
  - source_name: "Microsoft SDelete July 2016"
    url: "https://docs.microsoft.com/en-us/sysinternals/downloads/sdelete"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "SDelete"
platforms:
  - "Windows"
techniques:
  - "T1070.004"
  - "T1485"
---

[[kb/mitre/tools/sdelete_s0195|SDelete]] is an application that securely deletes data in a way that makes it unrecoverable. It is part of the Microsoft Sysinternals suite of tools. ([Microsoft SDelete July 2016](https://docs.microsoft.com/en-us/sysinternals/downloads/sdelete))

- [[ws/mitre/tools/sdelete_s0195-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1070.004-file-deletion|T1070.004 File Deletion]]
- [[kb/mitre/techniques/T1485-data-destruction|T1485 Data Destruction]]

## References

- [Microsoft SDelete July 2016](https://docs.microsoft.com/en-us/sysinternals/downloads/sdelete)
