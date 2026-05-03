---
title: "Donut"
mitre_id: "S0695"
type: "tool"
stix_id: "tool--a7b5df47-73bb-4d47-b701-869f185633a6"
created: "2022-03-25T13:35:46.781Z"
modified: "2025-04-16T20:38:54.932Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "The Wover, @TheRealWover"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0695"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0695"
    url: "https://attack.mitre.org/software/S0695"
  - source_name: "NCC Group WastedLocker June 2020"
    url: "https://research.nccgroup.com/2020/06/23/wastedlocker-a-new-ransomware-variant-developed-by-the-evil-corp-group/"
  - source_name: "Introducing Donut"
    url: "https://thewover.github.io/Introducing-Donut/"
  - source_name: "Donut Github"
    url: "https://github.com/TheWover/donut"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Donut"
platforms:
  - "Windows"
techniques:
  - "T1027.002"
  - "T1027.013"
  - "T1027.015"
  - "T1055"
  - "T1057"
  - "T1059"
  - "T1059.001"
  - "T1059.005"
  - "T1059.006"
  - "T1059.007"
  - "T1070"
  - "T1071.001"
  - "T1105"
  - "T1106"
  - "T1620"
  - "T1685"
---

[[kb/mitre/tools/donut_s0695|Donut]] is an open source framework used to generate position-independent shellcode.([Donut Github](https://github.com/TheWover/donut))([Introducing Donut](https://thewover.github.io/Introducing-Donut/)) [[kb/mitre/tools/donut_s0695|Donut]] generated code has been used by multiple threat actors to inject and load malicious payloads into memory.([NCC Group WastedLocker June 2020](https://research.nccgroup.com/2020/06/23/wastedlocker-a-new-ransomware-variant-developed-by-the-evil-corp-group/))

- [[ws/mitre/tools/donut_s0695-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1027.002-software-packing|T1027.002 Software Packing]]
- [[kb/mitre/techniques/T1027.013-encrypted-encoded-file|T1027.013 Encrypted/Encoded File]]
- [[kb/mitre/techniques/T1027.015-compression|T1027.015 Compression]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|T1059 Command and Scripting Interpreter]]
  - [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
  - [[kb/mitre/techniques/T1059.005-visual-basic|T1059.005 Visual Basic]]
  - [[kb/mitre/techniques/T1059.006-python|T1059.006 Python]]
  - [[kb/mitre/techniques/T1059.007-javascript|T1059.007 JavaScript]]
- [[kb/mitre/techniques/T1070-indicator-removal|T1070 Indicator Removal]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1106-native-api|T1106 Native API]]
- [[kb/mitre/techniques/T1620-reflective-code-loading|T1620 Reflective Code Loading]]
- [[kb/mitre/techniques/T1685-disable-or-modify-tools|T1685 Disable or Modify Tools]]

## References

- [NCC Group WastedLocker June 2020](https://research.nccgroup.com/2020/06/23/wastedlocker-a-new-ransomware-variant-developed-by-the-evil-corp-group/)
- [Introducing Donut](https://thewover.github.io/Introducing-Donut/)
- [Donut Github](https://github.com/TheWover/donut)
