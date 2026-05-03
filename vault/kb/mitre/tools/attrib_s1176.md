---
title: "attrib"
mitre_id: "S1176"
type: "tool"
stix_id: "tool--8c6e9947-f7b1-4bd3-9d5d-cc7d39934989"
created: "2024-12-04T15:47:07.382Z"
modified: "2025-01-02T21:29:42.017Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Liran Ravich, CardinalOps"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1176"
external_references:
  - source_name: "mitre-attack"
    external_id: "S1176"
    url: "https://attack.mitre.org/software/S1176"
  - source_name: "Microsoft attrib 2023"
    url: "https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/attrib"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "attrib"
  - "attrib.exe"
platforms:
  - "Windows"
techniques:
  - "T1564.001"
---

[[kb/mitre/tools/attrib_s1176|attrib]] is a Windows utility used to display, set or remove attributes assigned to files or directories.([Microsoft attrib 2023](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/attrib)) 

- [[ws/mitre/tools/attrib_s1176-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1564.001-hidden-files-and-directories|T1564.001 Hidden Files and Directories]]

## References

- [Microsoft attrib 2023](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/attrib)
