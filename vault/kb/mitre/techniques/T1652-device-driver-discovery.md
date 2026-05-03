---
title: "Device Driver Discovery"
mitre_id: "T1652"
type: "technique"
stix_id: "attack-pattern--215d9700-5881-48b8-8265-6449dbb7195d"
created: "2023-03-28T20:14:49.087Z"
modified: "2025-04-15T22:17:22.391Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "ESET"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1652"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1652"
    url: "https://attack.mitre.org/techniques/T1652"
  - source_name: "lsmod man"
    url: "https://man7.org/linux/man-pages/man8/lsmod.8.html"
  - source_name: "Microsoft Registry Drivers"
    url: "https://learn.microsoft.com/windows-hardware/drivers/install/overview-of-registry-trees-and-keys"
  - source_name: "Microsoft EnumDeviceDrivers"
    url: "https://learn.microsoft.com/windows/win32/api/psapi/nf-psapi-enumdevicedrivers"
  - source_name: "Microsoft Driverquery"
    url: "https://learn.microsoft.com/windows-server/administration/windows-commands/driverquery"
  - source_name: "Linux Kernel Programming"
    url: "https://www.tldp.org/LDP/lkmpg/2.4/lkmpg.pdf"
  - source_name: "modinfo man"
    url: "https://linux.die.net/man/8/modinfo"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0055"
  - "DC0063"
  - "DC0064"
tools: []
---

Adversaries may attempt to enumerate local device drivers on a victim host. Information about device drivers may highlight various insights that shape follow-on behaviors, such as the function/purpose of the host, present security tools (i.e. [[kb/mitre/techniques/T1518.001-security-software-discovery|Security Software Discovery]]) or other defenses (e.g., [[kb/mitre/techniques/T1497-virtualization-sandbox-evasion|Virtualization/Sandbox Evasion]]), as well as potential exploitable vulnerabilities (e.g., [[kb/mitre/techniques/T1068-exploitation-for-privilege-escalation|Exploitation for Privilege Escalation]]).

Many OS utilities may provide information about local device drivers, such as `driverquery.exe` and the `EnumDeviceDrivers()` API function on Windows.([Microsoft Driverquery](https://learn.microsoft.com/windows-server/administration/windows-commands/driverquery))([Microsoft EnumDeviceDrivers](https://learn.microsoft.com/windows/win32/api/psapi/nf-psapi-enumdevicedrivers)) Information about device drivers (as well as associated services, i.e., [[kb/mitre/techniques/T1007-system-service-discovery|System Service Discovery]]) may also be available in the Registry.([Microsoft Registry Drivers](https://learn.microsoft.com/windows-hardware/drivers/install/overview-of-registry-trees-and-keys))

On Linux/macOS, device drivers (in the form of kernel modules) may be visible within `/dev` or using utilities such as `lsmod` and `modinfo`.([Linux Kernel Programming](https://www.tldp.org/LDP/lkmpg/2.4/lkmpg.pdf))([lsmod man](https://man7.org/linux/man-pages/man8/lsmod.8.html))([modinfo man](https://linux.die.net/man/8/modinfo))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1652-device-driver-discovery|T1652 Device Driver Discovery]]

- [[ws/mitre/techniques/T1652-device-driver-discovery-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0579 Detection Strategy for Device Driver Discovery](https://attack.mitre.org/detectionstrategies/DET0579)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [lsmod man](https://man7.org/linux/man-pages/man8/lsmod.8.html)
- [Microsoft Registry Drivers](https://learn.microsoft.com/windows-hardware/drivers/install/overview-of-registry-trees-and-keys)
- [Microsoft EnumDeviceDrivers](https://learn.microsoft.com/windows/win32/api/psapi/nf-psapi-enumdevicedrivers)
- [Microsoft Driverquery](https://learn.microsoft.com/windows-server/administration/windows-commands/driverquery)
- [Linux Kernel Programming](https://www.tldp.org/LDP/lkmpg/2.4/lkmpg.pdf)
- [modinfo man](https://linux.die.net/man/8/modinfo)
