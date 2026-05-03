---
title: "Indirect Command Execution"
mitre_id: "T1202"
type: "technique"
stix_id: "attack-pattern--3b0e52ce-517a-4614-a523-1bd5deef6c5e"
created: "2018-04-18T17:59:24.739Z"
modified: "2026-04-15T20:31:14.152Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Liran Ravich, CardinalOps"
  - "Matthew Demaske, Adaptforward"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1202"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1202"
    url: "https://attack.mitre.org/techniques/T1202"
  - source_name: "Bleeping Computer - Scriptrunner.exe"
    url: "https://www.bleepingcomputer.com/news/security/hackers-abuse-windows-error-reporting-tool-to-deploy-malware/"
  - source_name: "Threat Actor Targets the Manufacturing industry with Lumma Stealer and Amadey Bot"
    url: "https://cyble.com/blog/threat-actor-targets-manufacturing-industry-with-malware/"
  - source_name: "Evi1cg Forfiles Nov 2017"
    url: "https://x.com/Evi1cg/status/935027922397573120"
  - source_name: "Secure Team - Scriptrunner.exe"
    url: "https://secureteam.co.uk/2023/01/08/windows-error-reporting-tool-abused-to-load-malware/"
  - source_name: "SS64"
    url: "https://ss64.com/nt/scriptrunner.html"
  - source_name: "VectorSec ForFiles Aug 2017"
    url: "https://x.com/vector_sec/status/896049052642533376"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0082"
tools:
  - "S0193"
---

Adversaries may abuse utilities that allow for command execution to bypass security restrictions that limit the use of command-line interpreters. Various Windows utilities may be used to execute commands, possibly without invoking [[kb/mitre/tools/cmd_s0106|cmd]]. For example, [[kb/mitre/tools/forfiles_s0193|Forfiles]], the Program Compatibility Assistant (`pcalua.exe`), components of the Windows Subsystem for Linux (WSL), `Scriptrunner.exe`, as well as other utilities may invoke the execution of programs and commands from a [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|Command and Scripting Interpreter]], Run window, or via scripts.([VectorSec ForFiles Aug 2017](https://x.com/vector_sec/status/896049052642533376))([Evi1cg Forfiles Nov 2017](https://x.com/Evi1cg/status/935027922397573120))([Secure Team - Scriptrunner.exe](https://secureteam.co.uk/2023/01/08/windows-error-reporting-tool-abused-to-load-malware/))([SS64](https://ss64.com/nt/scriptrunner.html))([Bleeping Computer - Scriptrunner.exe](https://www.bleepingcomputer.com/news/security/hackers-abuse-windows-error-reporting-tool-to-deploy-malware/)) Adversaries may also abuse the `ssh.exe` binary to execute malicious commands via the `ProxyCommand` and `LocalCommand` options, which can be invoked via the `-o` flag or by modifying the SSH config file.([Threat Actor Targets the Manufacturing industry with Lumma Stealer and Amadey Bot](https://cyble.com/blog/threat-actor-targets-manufacturing-industry-with-malware/))

Adversaries may abuse these features for [[kb/mitre/tactics/TA0005-stealth|Stealth]], specifically to perform arbitrary execution while subverting detections and/or mitigation controls (such as Group Policy) that limit/prevent the usage of [[kb/mitre/tools/cmd_s0106|cmd]] or file extensions more commonly associated with malicious payloads.

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1202-indirect-command-execution|T1202 Indirect Command Execution]]

- [[ws/mitre/techniques/T1202-indirect-command-execution-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/forfiles_s0193|Forfiles (S0193)]]

## Detection

- [DET0200 Indirect Command Execution – Windows utility abuse behavior chain](https://attack.mitre.org/detectionstrategies/DET0200)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [Bleeping Computer - Scriptrunner.exe](https://www.bleepingcomputer.com/news/security/hackers-abuse-windows-error-reporting-tool-to-deploy-malware/)
- [Threat Actor Targets the Manufacturing industry with Lumma Stealer and Amadey Bot](https://cyble.com/blog/threat-actor-targets-manufacturing-industry-with-malware/)
- [Evi1cg Forfiles Nov 2017](https://x.com/Evi1cg/status/935027922397573120)
- [Secure Team - Scriptrunner.exe](https://secureteam.co.uk/2023/01/08/windows-error-reporting-tool-abused-to-load-malware/)
- [SS64](https://ss64.com/nt/scriptrunner.html)
- [VectorSec ForFiles Aug 2017](https://x.com/vector_sec/status/896049052642533376)
