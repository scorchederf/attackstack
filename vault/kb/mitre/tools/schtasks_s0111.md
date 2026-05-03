---
title: "schtasks"
mitre_id: "S0111"
type: "tool"
stix_id: "tool--c9703cd3-141c-43a0-a926-380082be5d04"
created: "2017-05-31T21:33:07.218Z"
modified: "2025-04-16T20:38:56.004Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0111"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0111"
    url: "https://attack.mitre.org/software/S0111"
  - source_name: "TechNet Schtasks"
    url: "https://technet.microsoft.com/en-us/library/bb490996.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "schtasks"
  - "schtasks.exe"
platforms:
  - "Windows"
techniques:
  - "T1053.005"
---

[[kb/mitre/tools/schtasks_s0111|schtasks]] is used to schedule execution of programs or scripts on a Windows system to run at a specific date and time. ([TechNet Schtasks](https://technet.microsoft.com/en-us/library/bb490996.aspx))

- [[ws/mitre/tools/schtasks_s0111-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]

## References

- [TechNet Schtasks](https://technet.microsoft.com/en-us/library/bb490996.aspx)
