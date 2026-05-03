---
title: "Covenant"
mitre_id: "S1155"
type: "tool"
stix_id: "tool--05fb53c8-e2ac-4e17-a0c9-a0825e1198bf"
created: "2024-09-04T17:08:08.985Z"
modified: "2024-09-06T18:11:55.619Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Subhash Thapa"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1155"
external_references:
  - source_name: "mitre-attack"
    external_id: "S1155"
    url: "https://attack.mitre.org/software/S1155"
  - source_name: "Github Covenant"
    url: "https://github.com/cobbr/Covenant"
  - source_name: "Microsoft HAFNIUM March 2020"
    url: "https://www.microsoft.com/security/blog/2021/03/02/hafnium-targeting-exchange-servers/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "Covenant"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
techniques:
  - "T1047"
  - "T1059.001"
  - "T1059.003"
  - "T1071.001"
  - "T1082"
  - "T1218.004"
  - "T1218.005"
  - "T1218.010"
  - "T1571"
  - "T1573.002"
---

[[kb/mitre/tools/covenant_s1155|Covenant]] is a multi-platform command and control framework written in .NET. While designed for penetration testing and security research, the tool has also been used by threat actors such as [HAFNIUM](https://attack.mitre.org/groups/G0125) during operations. [[kb/mitre/tools/covenant_s1155|Covenant]] functions through a central listener managing multiple deployed "Grunts" that communicate back to the controller.([Github Covenant](https://github.com/cobbr/Covenant))([Microsoft HAFNIUM March 2020](https://www.microsoft.com/security/blog/2021/03/02/hafnium-targeting-exchange-servers/))

- [[ws/mitre/tools/covenant_s1155-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1218.004-installutil|T1218.004 InstallUtil]]
- [[kb/mitre/techniques/T1218.005-mshta|T1218.005 Mshta]]
- [[kb/mitre/techniques/T1218.010-regsvr32|T1218.010 Regsvr32]]
- [[kb/mitre/techniques/T1571-non-standard-port|T1571 Non-Standard Port]]
- [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|T1573.002 Asymmetric Cryptography]]

## References

- [Github Covenant](https://github.com/cobbr/Covenant)
- [Microsoft HAFNIUM March 2020](https://www.microsoft.com/security/blog/2021/03/02/hafnium-targeting-exchange-servers/)
