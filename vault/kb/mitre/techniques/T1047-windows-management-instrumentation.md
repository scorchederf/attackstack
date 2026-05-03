---
title: "Windows Management Instrumentation"
mitre_id: "T1047"
type: "technique"
stix_id: "attack-pattern--01a5a209-b94c-450b-b7f9-946497d91055"
created: "2017-05-31T21:30:44.329Z"
modified: "2025-10-24T17:48:19.670Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors:
  - "@ionstorm"
  - "Olaf Hartong, Falcon Force"
  - "Tristan Madani"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1047"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1047"
    url: "https://attack.mitre.org/techniques/T1047"
  - source_name: "FireEye WMI 2015"
    url: "https://www.fireeye.com/content/dam/fireeye-www/global/en/current-threats/pdfs/wp-windows-management-instrumentation.pdf"
  - source_name: "Mandiant WMI"
    url: "https://www.mandiant.com/resources/reports"
  - source_name: "WMI 6"
    url: "https://www.microsoft.com/en-us/security/blog/2022/06/13/the-many-lives-of-blackcat-ransomware/"
  - source_name: "WMI 1-3"
    url: "https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-start-page?redirectedfrom=MSDN"
  - source_name: "WMI 7,8"
    url: "https://techcommunity.microsoft.com/t5/windows-it-pro-blog/wmi-command-line-wmic-utility-deprecation-next-steps/ba-p/4039242"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0008"
  - "DC0032"
  - "DC0082"
tools:
  - "S1063"
  - "S1155"
  - "S0488"
  - "S0363"
  - "S0357"
  - "S0250"
  - "S0378"
  - "S0194"
  - "S0692"
---

Adversaries may abuse Windows Management Instrumentation (WMI) to execute malicious commands and payloads. WMI is designed for programmers and is the infrastructure for management data and operations on Windows systems.([WMI 1-3](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-start-page?redirectedfrom=MSDN)) WMI is an administration feature that provides a uniform environment to access Windows system components.

The WMI service enables both local and remote access, though the latter is facilitated by [[kb/mitre/techniques/T1021-remote-services|Remote Services]] such as [[kb/mitre/techniques/T1021.003-distributed-component-object-model|Distributed Component Object Model]] and [[kb/mitre/techniques/T1021.006-windows-remote-management|Windows Remote Management]].([WMI 1-3](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-start-page?redirectedfrom=MSDN)) Remote WMI over DCOM operates using port 135, whereas WMI over WinRM operates over port 5985 when using HTTP and 5986 for HTTPS.([WMI 1-3](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-start-page?redirectedfrom=MSDN)) ([Mandiant WMI](https://www.mandiant.com/resources/reports))

An adversary can use WMI to interact with local and remote systems and use it as a means to execute various behaviors, such as gathering information for [[kb/mitre/tactics/TA0007-discovery|Discovery]] as well as [[kb/mitre/tactics/TA0002-execution|Execution]] of commands and payloads.([Mandiant WMI](https://www.mandiant.com/resources/reports)) For example, `wmic.exe` can be abused by an adversary to delete shadow copies with the command `wmic.exe Shadowcopy Delete` (i.e., [[kb/mitre/techniques/T1490-inhibit-system-recovery|Inhibit System Recovery]]).([WMI 6](https://www.microsoft.com/en-us/security/blog/2022/06/13/the-many-lives-of-blackcat-ransomware/))

**Note:** `wmic.exe` is deprecated as of January of 2024, with the WMIC feature being “disabled by default” on Windows 11+. WMIC will be removed from subsequent Windows releases and replaced by [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] as the primary WMI interface.([WMI 7,8](https://techcommunity.microsoft.com/t5/windows-it-pro-blog/wmi-command-line-wmic-utility-deprecation-next-steps/ba-p/4039242)) In addition to PowerShell and tools like `wbemtool.exe`, COM APIs can also be used to programmatically interact with WMI via C++, .NET, VBScript, etc.([WMI 7,8](https://techcommunity.microsoft.com/t5/windows-it-pro-blog/wmi-command-line-wmic-utility-deprecation-next-steps/ba-p/4039242))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]

- [[ws/mitre/techniques/T1047-windows-management-instrumentation-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/covenant_s1155|Covenant (S1155)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/impacket_s0357|Impacket (S0357)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0364 Behavioral Detection Strategy for WMI Execution Abuse on Windows](https://attack.mitre.org/detectionstrategies/DET0364)

## Data Components

- [[kb/mitre/data-components/DC0008-wmi-creation|DC0008 WMI Creation]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [Mandiant WMI](https://www.mandiant.com/resources/reports)
- [WMI 6](https://www.microsoft.com/en-us/security/blog/2022/06/13/the-many-lives-of-blackcat-ransomware/)
- [WMI 1-3](https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-start-page?redirectedfrom=MSDN)
- [WMI 7,8](https://techcommunity.microsoft.com/t5/windows-it-pro-blog/wmi-command-line-wmic-utility-deprecation-next-steps/ba-p/4039242)
