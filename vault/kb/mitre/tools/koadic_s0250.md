---
title: "Koadic"
mitre_id: "S0250"
type: "tool"
stix_id: "tool--c8655260-9f4b-44e3-85e1-6538a5f6e4f4"
created: "2018-10-17T00:14:20.652Z"
modified: "2024-11-17T14:12:07.296Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0250"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0250"
    url: "https://attack.mitre.org/software/S0250"
  - source_name: "Koadic"
  - source_name: "MalwareBytes LazyScripter Feb 2021"
    url: "https://web.archive.org/web/20211003035156/https://www.malwarebytes.com/resources/files/2021/02/lazyscripter.pdf"
  - source_name: "Palo Alto Sofacy 06-2018"
    url: "https://researchcenter.paloaltonetworks.com/2018/06/unit42-sofacy-groups-parallel-attacks/"
  - source_name: "Github Koadic"
    url: "https://github.com/offsecginger/koadic"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Koadic"
platforms:
  - "Windows"
techniques:
  - "T1003.002"
  - "T1003.003"
  - "T1005"
  - "T1016"
  - "T1021.001"
  - "T1033"
  - "T1046"
  - "T1047"
  - "T1053.005"
  - "T1055.001"
  - "T1059.001"
  - "T1059.003"
  - "T1059.005"
  - "T1071.001"
  - "T1082"
  - "T1083"
  - "T1105"
  - "T1115"
  - "T1135"
  - "T1218.005"
  - "T1218.010"
  - "T1218.011"
  - "T1547.001"
  - "T1548.002"
  - "T1564.003"
  - "T1569.002"
  - "T1573.002"
---

[[kb/mitre/tools/koadic_s0250|Koadic]] is a Windows post-exploitation framework and penetration testing tool that is publicly available on GitHub. [[kb/mitre/tools/koadic_s0250|Koadic]] has several options for staging payloads and creating implants, and performs most of its operations using Windows Script Host.([Github Koadic](https://github.com/offsecginger/koadic))([Palo Alto Sofacy 06-2018](https://researchcenter.paloaltonetworks.com/2018/06/unit42-sofacy-groups-parallel-attacks/))([MalwareBytes LazyScripter Feb 2021](https://web.archive.org/web/20211003035156/https://www.malwarebytes.com/resources/files/2021/02/lazyscripter.pdf))

- [[ws/mitre/tools/koadic_s0250-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.002-security-account-manager|T1003.002 Security Account Manager]]
- [[kb/mitre/techniques/T1003.003-ntds|T1003.003 NTDS]]
- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1021.001-remote-desktop-protocol|T1021.001 Remote Desktop Protocol]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]
- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
- [[kb/mitre/techniques/T1055.001-dynamic-link-library-injection|T1055.001 Dynamic-link Library Injection]]
- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1059.003-windows-command-shell|T1059.003 Windows Command Shell]]
- [[kb/mitre/techniques/T1059.005-visual-basic|T1059.005 Visual Basic]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1115-clipboard-data|T1115 Clipboard Data]]
- [[kb/mitre/techniques/T1135-network-share-discovery|T1135 Network Share Discovery]]
- [[kb/mitre/techniques/T1218.005-mshta|T1218.005 Mshta]]
- [[kb/mitre/techniques/T1218.010-regsvr32|T1218.010 Regsvr32]]
- [[kb/mitre/techniques/T1218.011-rundll32|T1218.011 Rundll32]]
- [[kb/mitre/techniques/T1547.001-registry-run-keys-startup-folder|T1547.001 Registry Run Keys / Startup Folder]]
- [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
- [[kb/mitre/techniques/T1564.003-hidden-window|T1564.003 Hidden Window]]
- [[kb/mitre/techniques/T1569.002-service-execution|T1569.002 Service Execution]]
- [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|T1573.002 Asymmetric Cryptography]]

## References

- [MalwareBytes LazyScripter Feb 2021](https://web.archive.org/web/20211003035156/https://www.malwarebytes.com/resources/files/2021/02/lazyscripter.pdf)
- [Palo Alto Sofacy 06-2018](https://researchcenter.paloaltonetworks.com/2018/06/unit42-sofacy-groups-parallel-attacks/)
- [Github Koadic](https://github.com/offsecginger/koadic)
