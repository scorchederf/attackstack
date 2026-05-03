---
title: "esentutl"
mitre_id: "S0404"
type: "tool"
stix_id: "tool--c256da91-6dd5-40b2-beeb-ee3b22ab3d27"
created: "2019-09-03T18:25:36.963Z"
modified: "2023-09-28T03:45:36.045Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "Edward Millington"
  - "Matthew Demaske, Adaptforward"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0404"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0404"
    url: "https://attack.mitre.org/software/S0404"
  - source_name: "Microsoft Esentutl"
    url: "https://docs.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/hh875546(v=ws.11)"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "esentutl"
  - "esentutl.exe"
platforms:
  - "Windows"
techniques:
  - "T1003.003"
  - "T1005"
  - "T1006"
  - "T1105"
  - "T1564.004"
  - "T1570"
---

[[kb/mitre/tools/esentutl_s0404|esentutl]] is a command-line tool that provides database utilities for the Windows Extensible Storage Engine.([Microsoft Esentutl](https://docs.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/hh875546(v=ws.11)))

- [[ws/mitre/tools/esentutl_s0404-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.003-ntds|T1003.003 NTDS]]
- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1006-direct-volume-access|T1006 Direct Volume Access]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1564.004-ntfs-file-attributes|T1564.004 NTFS File Attributes]]
- [[kb/mitre/techniques/T1570-lateral-tool-transfer|T1570 Lateral Tool Transfer]]

## References

- [Microsoft Esentutl](https://docs.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-R2-and-2012/hh875546(v=ws.11))
