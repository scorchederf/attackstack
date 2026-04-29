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
data_sources: []
data_components: []
tools: []
---

Adversaries may configure system settings to automatically execute a program during system boot or logon to maintain persistence or gain higher-level privileges on compromised systems. Operating systems may have mechanisms for automatically running a program on system boot or account logon.(Citation: Microsoft Run Key)(Citation: MSDN Authentication Packages)(Citation: Microsoft TimeProvider)(Citation: Cylance Reg Persistence Sept 2013)(Citation: Linux Kernel Programming) These mechanisms may include automatically executing programs that are placed in specially designated directories or are referenced by repositories that store configuration information, such as the Windows Registry. An adversary may achieve the same goal by modifying or extending features of the kernel.

Since some boot or logon autostart programs run with higher privileges, an adversary may leverage these to elevate privileges.

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1547-boot-or-logon-autostart-execution|T1547 Boot or Logon Autostart Execution]]

- [[ws/mitre/techniques/T1547-boot-or-logon-autostart-execution-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1547](https://attack.mitre.org/techniques/T1547)
- [Cylance Reg Persistence Sept 2013](https://web.archive.org/web/20160214140250/http://blog.cylance.com/windows-registry-persistence-part-2-the-run-keys-and-search-order)
- [MSDN Authentication Packages](https://msdn.microsoft.com/library/windows/desktop/aa374733.aspx)
- [Microsoft Run Key](https://learn.microsoft.com/en-us/windows/win32/setupapi/run-and-runonce-registry-keys)
- [Microsoft TimeProvider](https://msdn.microsoft.com/library/windows/desktop/ms725475.aspx)
- [Linux Kernel Programming](https://www.tldp.org/LDP/lkmpg/2.4/lkmpg.pdf)
- [TechNet Autoruns](https://technet.microsoft.com/en-us/sysinternals/bb963902)
