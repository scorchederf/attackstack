---
title: "Inter-Process Communication"
mitre_id: "T1559"
type: "technique"
stix_id: "attack-pattern--acd0ba37-7ba9-4cc5-ac61-796586cd856d"
created: "2020-02-12T14:08:48.689Z"
modified: "2025-10-24T17:49:13.194Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1559"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1559"
    url: "https://attack.mitre.org/techniques/T1559"
  - source_name: "Fireeye Hunting COM June 2019"
    url: "https://www.fireeye.com/blog/threat-research/2019/06/hunting-com-objects.html"
  - source_name: "Linux IPC"
    url: "https://www.geeksforgeeks.org/inter-process-communication-ipc/#:~:text=Inter%2Dprocess%20communication%20(IPC),of%20co%2Doperation%20between%20them."
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0029"
  - "DC0032"
  - "DC0035"
  - "DC0048"
  - "DC0055"
tools:
  - "S0692"
---

Adversaries may abuse inter-process communication (IPC) mechanisms for local code or command execution. IPC is typically used by processes to share data, communicate with each other, or synchronize execution. IPC is also commonly used to avoid situations such as deadlocks, which occurs when processes are stuck in a cyclic waiting pattern. 

Adversaries may abuse IPC to execute arbitrary code or commands. IPC mechanisms may differ depending on OS, but typically exists in a form accessible through programming languages/libraries or native interfaces such as Windows [[kb/mitre/techniques/T1559.002-dynamic-data-exchange|Dynamic Data Exchange]] or [[kb/mitre/techniques/T1559.001-component-object-model|Component Object Model]]. Linux environments support several different IPC mechanisms, two of which being sockets and pipes.([Linux IPC](https://www.geeksforgeeks.org/inter-process-communication-ipc/#:~:text=Inter%2Dprocess%20communication%20(IPC),of%20co%2Doperation%20between%20them.)) Higher level execution mediums, such as those of [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|Command and Scripting Interpreter]]s, may also leverage underlying IPC mechanisms. Adversaries may also use [[kb/mitre/techniques/T1021-remote-services|Remote Services]] such as [[kb/mitre/techniques/T1021.003-distributed-component-object-model|Distributed Component Object Model]] to facilitate remote IPC execution.([Fireeye Hunting COM June 2019](https://www.fireeye.com/blog/threat-research/2019/06/hunting-com-objects.html))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1559-inter-process-communication|T1559 Inter-Process Communication]]

- [[ws/mitre/techniques/T1559-inter-process-communication-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0493 Detect Abuse of Inter-Process Communication (T1559)](https://attack.mitre.org/detectionstrategies/DET0493)

## Data Components

- [[kb/mitre/data-components/DC0029-script-execution|DC0029 Script Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0048-named-pipe-metadata|DC0048 Named Pipe Metadata]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]

## References

- [Fireeye Hunting COM June 2019](https://www.fireeye.com/blog/threat-research/2019/06/hunting-com-objects.html)
- [Linux IPC](https://www.geeksforgeeks.org/inter-process-communication-ipc/#:~:text=Inter%2Dprocess%20communication%20(IPC),of%20co%2Doperation%20between%20them.)
