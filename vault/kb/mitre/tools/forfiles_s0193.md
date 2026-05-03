---
title: "Forfiles"
mitre_id: "S0193"
type: "tool"
stix_id: "tool--90ec2b22-7061-4469-b539-0989ec4f96c2"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-04-25T14:45:23.318Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0193"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0193"
    url: "https://attack.mitre.org/software/S0193"
  - source_name: "Microsoft Forfiles Aug 2016"
    url: "https://docs.microsoft.com/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/cc753551(v=ws.11)"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases: []
platforms: []
techniques:
  - "T1005"
  - "T1083"
  - "T1202"
---

[[kb/mitre/tools/forfiles_s0193|Forfiles]] is a Windows utility commonly used in batch jobs to execute commands on one or more selected files or directories (ex: list all directories in a drive, read the first line of all files created yesterday, etc.). Forfiles can be executed from either the command line, Run window, or batch files/scripts. ([Microsoft Forfiles Aug 2016](https://docs.microsoft.com/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/cc753551(v=ws.11)))

- [[ws/mitre/tools/forfiles_s0193-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1202-indirect-command-execution|T1202 Indirect Command Execution]]

## References

- [Microsoft Forfiles Aug 2016](https://docs.microsoft.com/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/cc753551(v=ws.11))
