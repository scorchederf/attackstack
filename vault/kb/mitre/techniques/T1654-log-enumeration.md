---
title: "Log Enumeration"
mitre_id: "T1654"
type: "technique"
stix_id: "attack-pattern--866d0d6d-02c6-42bd-aa2f-02907fdc0969"
created: "2023-07-10T16:50:57.587Z"
modified: "2025-04-15T19:58:48.705Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Bilal Bahad\u0131r Yenici"
  - "Menachem Goldstein"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1654"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1654"
    url: "https://attack.mitre.org/techniques/T1654"
  - source_name: "Permiso GUI-Vil 2023"
    url: "https://permiso.io/blog/s/unmasking-guivil-new-cloud-threat-actor/"
  - source_name: "SIM Swapping and Abuse of the Microsoft Azure Serial Console"
    url: "https://www.mandiant.com/resources/blog/sim-swapping-abuse-azure-serial"
  - source_name: "Cadet Blizzard emerges as novel threat actor"
    url: "https://www.microsoft.com/en-us/security/blog/2023/06/14/cadet-blizzard-emerges-as-a-novel-and-distinct-russian-threat-actor/"
  - source_name: "WithSecure Lazarus-NoPineapple Threat Intel Report 2023"
    url: "https://labs.withsecure.com/content/dam/labs/docs/WithSecure-Lazarus-No-Pineapple-Threat-Intelligence-Report-2023.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0055"
  - "DC0064"
tools:
  - "S1091"
---

Adversaries may enumerate system and service logs to find useful data. These logs may highlight various types of valuable insights for an adversary, such as user authentication records ([[kb/mitre/techniques/T1087-account-discovery|Account Discovery]]), security or vulnerable software ([[kb/mitre/techniques/T1518-software-discovery|Software Discovery]]), or hosts within a compromised network ([[kb/mitre/techniques/T1018-remote-system-discovery|Remote System Discovery]]).

Host binaries may be leveraged to collect system logs. Examples include using `wevtutil.exe` or [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] on Windows to access and/or export security event information.([WithSecure Lazarus-NoPineapple Threat Intel Report 2023](https://labs.withsecure.com/content/dam/labs/docs/WithSecure-Lazarus-No-Pineapple-Threat-Intelligence-Report-2023.pdf))([Cadet Blizzard emerges as novel threat actor](https://www.microsoft.com/en-us/security/blog/2023/06/14/cadet-blizzard-emerges-as-a-novel-and-distinct-russian-threat-actor/)) In cloud environments, adversaries may leverage utilities such as the Azure VM Agent’s `CollectGuestLogs.exe` to collect security logs from cloud hosted infrastructure.([SIM Swapping and Abuse of the Microsoft Azure Serial Console](https://www.mandiant.com/resources/blog/sim-swapping-abuse-azure-serial))

Adversaries may also target centralized logging infrastructure such as SIEMs. Logs may also be bulk exported and sent to adversary-controlled infrastructure for offline analysis.

In addition to gaining a better understanding of the environment, adversaries may also monitor logs in real time to track incident response procedures. This may allow them to adjust their techniques in order to maintain persistence or evade defenses.([Permiso GUI-Vil 2023](https://permiso.io/blog/s/unmasking-guivil-new-cloud-threat-actor/))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1654-log-enumeration|T1654 Log Enumeration]]

- [[ws/mitre/techniques/T1654-log-enumeration-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]

## Detection

- [DET0255 Detection Strategy for Log Enumeration](https://attack.mitre.org/detectionstrategies/DET0255)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Permiso GUI-Vil 2023](https://permiso.io/blog/s/unmasking-guivil-new-cloud-threat-actor/)
- [SIM Swapping and Abuse of the Microsoft Azure Serial Console](https://www.mandiant.com/resources/blog/sim-swapping-abuse-azure-serial)
- [Cadet Blizzard emerges as novel threat actor](https://www.microsoft.com/en-us/security/blog/2023/06/14/cadet-blizzard-emerges-as-a-novel-and-distinct-russian-threat-actor/)
- [WithSecure Lazarus-NoPineapple Threat Intel Report 2023](https://labs.withsecure.com/content/dam/labs/docs/WithSecure-Lazarus-No-Pineapple-Threat-Intelligence-Report-2023.pdf)
