---
title: "System Shutdown/Reboot"
mitre_id: "T1529"
type: "technique"
stix_id: "attack-pattern--ff73aa03-0090-4464-83ac-f89e233c02bc"
created: "2019-10-04T20:42:28.541Z"
modified: "2025-10-24T17:49:40.145Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Austin Clark, @c2defense"
  - "Hubert Mank"
  - "Janantha Marasinghe"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1529"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1529"
    url: "https://attack.mitre.org/techniques/T1529"
  - source_name: "Talos Nyetya June 2017"
    url: "https://blog.talosintelligence.com/2017/06/worldwide-ransomware-variant.html"
  - source_name: "alert_TA18_106A"
    url: "https://www.cisa.gov/uscert/ncas/alerts/TA18-106A"
  - source_name: "NotMe-BSOD"
    url: "https://github.com/lzcapp/NotMe-BSOD"
  - source_name: "Talos Olympic Destroyer 2018"
    url: "https://blog.talosintelligence.com/2018/02/olympic-destroyer.html"
  - source_name: "Microsoft Shutdown Oct 2017"
    url: "https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/shutdown"
  - source_name: "NtRaiseHardError"
    url: "https://ntdoc.m417z.com/ntraiseharderror"
  - source_name: "Unit42 Agrius 2023"
    url: "https://unit42.paloaltonetworks.com/agonizing-serpens-targets-israeli-tech-higher-ed-sectors/"
  - source_name: "SonicWall"
    url: "https://www.sonicwall.com/blog/disarming-darkgate-a-deep-dive-into-thwarting-the-latest-darkgate-variant"
  - source_name: "CrowdStrike Blog"
    url: "https://www.crowdstrike.com/en-us/blog/how-crowdstrike-falcon-protects-against-wiper-malware-used-in-ukraine-attacks/"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0018"
  - "DC0032"
  - "DC0064"
tools:
  - "S0332"
---

Adversaries may shutdown/reboot systems to interrupt access to, or aid in the destruction of, those systems. Operating systems may contain commands to initiate a shutdown/reboot of a machine or network device. In some cases, these commands may also be used to initiate a shutdown/reboot of a remote computer or network device via [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] (e.g. `reload`).([Microsoft Shutdown Oct 2017](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/shutdown))([alert_TA18_106A](https://www.cisa.gov/uscert/ncas/alerts/TA18-106A)) They may also include shutdown/reboot of a virtual machine via hypervisor / cloud consoles or command line tools.

Shutting down or rebooting systems may disrupt access to computer resources for legitimate users while also impeding incident response/recovery.

Adversaries may also use Windows API functions, such as `InitializeSystemShutdownExW` or `ExitWindowsEx`, to force a system to shut down or reboot.([CrowdStrike Blog](https://www.crowdstrike.com/en-us/blog/how-crowdstrike-falcon-protects-against-wiper-malware-used-in-ukraine-attacks/))([Unit42 Agrius 2023](https://unit42.paloaltonetworks.com/agonizing-serpens-targets-israeli-tech-higher-ed-sectors/)) Alternatively, the `NtRaiseHardError`or `ZwRaiseHardError` Windows API functions with the `ResponseOption` parameter set to `OptionShutdownSystem` may deliver a “blue screen of death” (BSOD) to a system.([SonicWall](https://www.sonicwall.com/blog/disarming-darkgate-a-deep-dive-into-thwarting-the-latest-darkgate-variant))([NtRaiseHardError](https://ntdoc.m417z.com/ntraiseharderror))([NotMe-BSOD](https://github.com/lzcapp/NotMe-BSOD)) In order to leverage these API functions, an adversary may need to acquire `SeShutdownPrivilege` (e.g., via [[kb/mitre/techniques/T1134-access-token-manipulation|Access Token Manipulation]]).([Unit42 Agrius 2023](https://unit42.paloaltonetworks.com/agonizing-serpens-targets-israeli-tech-higher-ed-sectors/))
 In some cases, the system may not be able to boot again. 

Adversaries may attempt to shutdown/reboot a system after impacting it in other ways, such as [[kb/mitre/techniques/T1561.002-disk-structure-wipe|Disk Structure Wipe]] or [[kb/mitre/techniques/T1490-inhibit-system-recovery|Inhibit System Recovery]], to hasten the intended effects on system availability.([Talos Nyetya June 2017](https://blog.talosintelligence.com/2017/06/worldwide-ransomware-variant.html))([Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html))

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1529-system-shutdown-reboot|T1529 System Shutdown/Reboot]]

- [[ws/mitre/techniques/T1529-system-shutdown-reboot-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

- [DET0559 Multi-Platform Shutdown or Reboot Detection via Execution and Host Status Events](https://attack.mitre.org/detectionstrategies/DET0559)

## Data Components

- [[kb/mitre/data-components/DC0018-host-status|DC0018 Host Status]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Talos Nyetya June 2017](https://blog.talosintelligence.com/2017/06/worldwide-ransomware-variant.html)
- [alert_TA18_106A](https://www.cisa.gov/uscert/ncas/alerts/TA18-106A)
- [NotMe-BSOD](https://github.com/lzcapp/NotMe-BSOD)
- [Talos Olympic Destroyer 2018](https://blog.talosintelligence.com/2018/02/olympic-destroyer.html)
- [Microsoft Shutdown Oct 2017](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/shutdown)
- [NtRaiseHardError](https://ntdoc.m417z.com/ntraiseharderror)
- [Unit42 Agrius 2023](https://unit42.paloaltonetworks.com/agonizing-serpens-targets-israeli-tech-higher-ed-sectors/)
- [SonicWall](https://www.sonicwall.com/blog/disarming-darkgate-a-deep-dive-into-thwarting-the-latest-darkgate-variant)
- [CrowdStrike Blog](https://www.crowdstrike.com/en-us/blog/how-crowdstrike-falcon-protects-against-wiper-malware-used-in-ukraine-attacks/)
