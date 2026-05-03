---
title: "Boot or Logon Autostart Execution"
mitre_id: "T1547"
type: "technique"
stix_id: "attack-pattern--1ecb2399-e8ba-4f6b-8ba7-5c27d49405cf"
created: "2020-01-23T17:46:59.535Z"
modified: "2025-10-24T17:48:29.846Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1547"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1547"
    url: "https://attack.mitre.org/techniques/T1547"
  - source_name: "Cylance Reg Persistence Sept 2013"
    url: "https://web.archive.org/web/20160214140250/http://blog.cylance.com/windows-registry-persistence-part-2-the-run-keys-and-search-order"
  - source_name: "MSDN Authentication Packages"
    url: "https://msdn.microsoft.com/library/windows/desktop/aa374733.aspx"
  - source_name: "Microsoft Run Key"
    url: "https://learn.microsoft.com/en-us/windows/win32/setupapi/run-and-runonce-registry-keys"
  - source_name: "Microsoft TimeProvider"
    url: "https://msdn.microsoft.com/library/windows/desktop/ms725475.aspx"
  - source_name: "Linux Kernel Programming"
    url: "https://www.tldp.org/LDP/lkmpg/2.4/lkmpg.pdf"
  - source_name: "TechNet Autoruns"
    url: "https://technet.microsoft.com/en-us/sysinternals/bb963902"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/persistence"
  - "tactic/privilege-escalation"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
  - "TA0004"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
  - "Network Devices"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0041"
  - "DC0061"
  - "DC0063"
tools:
  - "S0363"
  - "S0250"
  - "S0500"
  - "S0002"
  - "S0194"
  - "S0192"
  - "S0262"
  - "S0332"
  - "S0692"
---

Adversaries may configure system settings to automatically execute a program during system boot or logon to maintain persistence or gain higher-level privileges on compromised systems. Operating systems may have mechanisms for automatically running a program on system boot or account logon.([Microsoft Run Key](https://learn.microsoft.com/en-us/windows/win32/setupapi/run-and-runonce-registry-keys))([MSDN Authentication Packages](https://msdn.microsoft.com/library/windows/desktop/aa374733.aspx))([Microsoft TimeProvider](https://msdn.microsoft.com/library/windows/desktop/ms725475.aspx))([Cylance Reg Persistence Sept 2013](https://web.archive.org/web/20160214140250/http://blog.cylance.com/windows-registry-persistence-part-2-the-run-keys-and-search-order))([Linux Kernel Programming](https://www.tldp.org/LDP/lkmpg/2.4/lkmpg.pdf)) These mechanisms may include automatically executing programs that are placed in specially designated directories or are referenced by repositories that store configuration information, such as the Windows Registry. An adversary may achieve the same goal by modifying or extending features of the kernel.

Since some boot or logon autostart programs run with higher privileges, an adversary may leverage these to elevate privileges.

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1547-boot-or-logon-autostart-execution|T1547 Boot or Logon Autostart Execution]]

- [[ws/mitre/techniques/T1547-boot-or-logon-autostart-execution-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/mcmd_s0500|MCMD (S0500)]]
- [[kb/mitre/tools/mimikatz_s0002|Mimikatz (S0002)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0274 Boot or Logon Autostart Execution Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0274)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0041-service-metadata|DC0041 Service Metadata]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]

## References

- [Cylance Reg Persistence Sept 2013](https://web.archive.org/web/20160214140250/http://blog.cylance.com/windows-registry-persistence-part-2-the-run-keys-and-search-order)
- [MSDN Authentication Packages](https://msdn.microsoft.com/library/windows/desktop/aa374733.aspx)
- [Microsoft Run Key](https://learn.microsoft.com/en-us/windows/win32/setupapi/run-and-runonce-registry-keys)
- [Microsoft TimeProvider](https://msdn.microsoft.com/library/windows/desktop/ms725475.aspx)
- [Linux Kernel Programming](https://www.tldp.org/LDP/lkmpg/2.4/lkmpg.pdf)
