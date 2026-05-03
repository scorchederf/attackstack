---
title: "Process Injection"
mitre_id: "T1055"
type: "technique"
stix_id: "attack-pattern--43e7dc91-05b2-474c-b9ac-2ed4fe101f4d"
created: "2017-05-31T21:30:47.843Z"
modified: "2026-04-15T22:26:41.663Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Anastasios Pingios"
  - "Christiaan Beek, @ChristiaanBeek"
  - "Ryan Becwar"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1055"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1055"
    url: "https://attack.mitre.org/techniques/T1055"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/privilege-escalation"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0004"
  - "TA0005"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0020"
  - "DC0021"
  - "DC0032"
  - "DC0034"
  - "DC0035"
  - "DC0055"
tools:
  - "S1063"
  - "S0695"
  - "S0363"
  - "S0040"
  - "S0581"
  - "S0250"
  - "S1050"
  - "S0378"
  - "S0194"
  - "S0192"
  - "S0332"
  - "S0692"
  - "S0633"
---

Adversaries may inject code into processes in order to evade process-based defenses as well as possibly elevate privileges. Process injection is a method of executing arbitrary code in the address space of a separate live process. Running code in the context of another process may allow access to the process's memory, system/network resources, and possibly elevated privileges. Execution via process injection may also evade detection from security products since the execution is masked under a legitimate process. 

There are many different ways to inject code into a process, many of which abuse legitimate functionalities. These implementations exist for every major OS but are typically platform specific. 

More sophisticated samples may perform multiple process injections to segment modules and further evade detection, utilizing named pipes or other inter-process communication (IPC) mechanisms as a communication channel. 

**Tactics:** [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]], [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]

- [[ws/mitre/techniques/T1055-process-injection-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/htran_s0040|HTRAN (S0040)]]
- [[kb/mitre/tools/ironnetinjector_s0581|IronNetInjector (S0581)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

- [DET0508 Behavioral Detection of Process Injection Across Platforms](https://attack.mitre.org/detectionstrategies/DET0508)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0020-process-modification|DC0020 Process Modification]]
- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]

## References

None.
