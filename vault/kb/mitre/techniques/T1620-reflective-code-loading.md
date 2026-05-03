---
title: "Reflective Code Loading"
mitre_id: "T1620"
type: "technique"
stix_id: "attack-pattern--4933e63b-9b77-476e-ab29-761bc5b7d15a"
created: "2021-10-05T01:15:06.293Z"
modified: "2026-04-15T22:32:18.632Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Jo\u00e3o Paulo de A. Filho, @Hug1nN__"
  - "Shlomi Salem, SentinelOne"
  - "Lior Ribak, SentinelOne"
  - "Rex Guo, @Xiaofei_REX, Confluera"
  - "Joas Antonio dos Santos, @C0d3Cr4zy, Inmetrics"
  - "Jiraput Thamsongkrah"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1620"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1620"
    url: "https://attack.mitre.org/techniques/T1620"
  - source_name: "00sec Droppers"
    url: "https://0x00sec.org/t/super-stealthy-droppers/3715"
  - source_name: "S1 Custom Shellcode Tool"
    url: "https://www.sentinelone.com/blog/building-a-custom-tool-for-shellcode-analysis/"
  - source_name: "Mandiant BYOL"
    url: "https://www.mandiant.com/resources/bring-your-own-land-novel-red-teaming-technique"
  - source_name: "S1 Old Rat New Tricks"
    url: "https://www.sentinelone.com/blog/teaching-an-old-rat-new-tricks/"
  - source_name: "Microsoft AssemblyLoad"
    url: "https://learn.microsoft.com/dotnet/api/system.reflection.assembly.load"
  - source_name: "Intezer ACBackdoor"
    url: "https://intezer.com/acbackdoor-analysis-of-a-new-multiplatform-backdoor/"
  - source_name: "Stuart ELF Memory"
    url: "https://magisterquis.github.io/2018/03/31/in-memory-only-elf-execution.html"
  - source_name: "Introducing Donut"
    url: "https://thewover.github.io/Introducing-Donut/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0021"
  - "DC0029"
  - "DC0032"
  - "DC0035"
tools:
  - "S1063"
  - "S0695"
  - "S0194"
  - "S0692"
---

Adversaries may reflectively load code into a process in order to conceal the execution of malicious payloads. Reflective loading involves allocating then executing payloads directly within the memory of the process, vice creating a thread or process backed by a file path on disk (e.g., [[kb/mitre/techniques/T1129-shared-modules|Shared Modules]]).

Reflectively loaded payloads may be compiled binaries, anonymous files (only present in RAM), or just snubs of fileless executable code (ex: position-independent shellcode).([Introducing Donut](https://thewover.github.io/Introducing-Donut/))([S1 Custom Shellcode Tool](https://www.sentinelone.com/blog/building-a-custom-tool-for-shellcode-analysis/))([Stuart ELF Memory](https://magisterquis.github.io/2018/03/31/in-memory-only-elf-execution.html))([00sec Droppers](https://0x00sec.org/t/super-stealthy-droppers/3715))([Mandiant BYOL](https://www.mandiant.com/resources/bring-your-own-land-novel-red-teaming-technique)) For example, the `Assembly.Load()` method executed by [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] may be abused to load raw code into the running process.([Microsoft AssemblyLoad](https://learn.microsoft.com/dotnet/api/system.reflection.assembly.load))

Reflective code injection is very similar to [[kb/mitre/techniques/T1055-process-injection|Process Injection]] except that the “injection” loads code into the processes’ own memory instead of that of a separate process. Reflective loading may evade process-based detections since the execution of the arbitrary code may be masked within a legitimate or otherwise benign process. Reflectively loading payloads directly into memory may also avoid creating files or other artifacts on disk, while also enabling malware to keep these payloads encrypted (or otherwise obfuscated) until execution.([Stuart ELF Memory](https://magisterquis.github.io/2018/03/31/in-memory-only-elf-execution.html))([00sec Droppers](https://0x00sec.org/t/super-stealthy-droppers/3715))([Intezer ACBackdoor](https://intezer.com/acbackdoor-analysis-of-a-new-multiplatform-backdoor/))([S1 Old Rat New Tricks](https://www.sentinelone.com/blog/teaching-an-old-rat-new-tricks/))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1620-reflective-code-loading|T1620 Reflective Code Loading]]

- [[ws/mitre/techniques/T1620-reflective-code-loading-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0300 Detection Strategy for Reflective Code Loading](https://attack.mitre.org/detectionstrategies/DET0300)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0029-script-execution|DC0029 Script Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]

## References

- [00sec Droppers](https://0x00sec.org/t/super-stealthy-droppers/3715)
- [S1 Custom Shellcode Tool](https://www.sentinelone.com/blog/building-a-custom-tool-for-shellcode-analysis/)
- [Mandiant BYOL](https://www.mandiant.com/resources/bring-your-own-land-novel-red-teaming-technique)
- [S1 Old Rat New Tricks](https://www.sentinelone.com/blog/teaching-an-old-rat-new-tricks/)
- [Microsoft AssemblyLoad](https://learn.microsoft.com/dotnet/api/system.reflection.assembly.load)
- [Intezer ACBackdoor](https://intezer.com/acbackdoor-analysis-of-a-new-multiplatform-backdoor/)
- [Stuart ELF Memory](https://magisterquis.github.io/2018/03/31/in-memory-only-elf-execution.html)
- [Introducing Donut](https://thewover.github.io/Introducing-Donut/)
