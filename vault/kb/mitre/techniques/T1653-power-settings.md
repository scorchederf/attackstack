---
title: "Power Settings"
mitre_id: "T1653"
type: "technique"
stix_id: "attack-pattern--ea071aa0-8f17-416f-ab0d-2bab7e79003d"
created: "2023-06-05T15:52:52.467Z"
modified: "2025-10-24T17:49:33.435Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Menachem Goldstein"
  - "Juan Tapiador"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1653"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1653"
    url: "https://attack.mitre.org/techniques/T1653"
  - source_name: "Sleep, shut down, hibernate"
    url: "https://www.avg.com/en/signal/should-you-shut-down-sleep-or-hibernate-your-pc-or-mac-laptop"
  - source_name: "CoinLoader: A Sophisticated Malware Loader Campaign"
    url: "https://www.avira.com/en/blog/coinloader-a-sophisticated-malware-loader-campaign"
  - source_name: "BATLOADER: The Evasive Downloader Malware"
    url: "https://blogs.vmware.com/security/2022/11/batloader-the-evasive-downloader-malware.html"
  - source_name: "Two New Monero Malware Attacks Target Windows and Android Users"
    url: "https://securityintelligence.com/news/two-new-monero-malware-attacks-target-windows-and-android-users/"
  - source_name: "Condi-Botnet-binaries"
    url: "https://www.fortinet.com/blog/threat-research/condi-ddos-botnet-spreads-via-tp-links-cve-2023-1389"
  - source_name: "systemdsleep Linux"
    url: "https://man7.org/linux/man-pages/man5/systemd-sleep.conf.5.html"
  - source_name: "Microsoft: Powercfg command-line options"
    url: "https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options?adlt=strict"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
platforms:
  - "Windows"
  - "Linux"
  - "macOS"
  - "Network Devices"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0061"
  - "DC0064"
tools: []
---

Adversaries may impair a system's ability to hibernate, reboot, or shut down in order to extend access to infected machines. When a computer enters a dormant state, some or all software and hardware may cease to operate which can disrupt malicious activity.([Sleep, shut down, hibernate](https://www.avg.com/en/signal/should-you-shut-down-sleep-or-hibernate-your-pc-or-mac-laptop))

Adversaries may abuse system utilities and configuration settings to maintain access by preventing machines from entering a state, such as standby, that can terminate malicious activity.([Microsoft: Powercfg command-line options](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options?adlt=strict))([systemdsleep Linux](https://man7.org/linux/man-pages/man5/systemd-sleep.conf.5.html))

For example, `powercfg` controls all configurable power system settings on a Windows system and can be abused to prevent an infected host from locking or shutting down.([Two New Monero Malware Attacks Target Windows and Android Users](https://securityintelligence.com/news/two-new-monero-malware-attacks-target-windows-and-android-users/)) Adversaries may also extend system lock screen timeout settings.([BATLOADER: The Evasive Downloader Malware](https://blogs.vmware.com/security/2022/11/batloader-the-evasive-downloader-malware.html)) Other relevant settings, such as disk and hibernate timeout, can be similarly abused to keep the infected machine running even if no user is active.([CoinLoader: A Sophisticated Malware Loader Campaign](https://www.avira.com/en/blog/coinloader-a-sophisticated-malware-loader-campaign))

Aware that some malware cannot survive system reboots, adversaries may entirely delete files used to invoke system shut down or reboot.([Condi-Botnet-binaries](https://www.fortinet.com/blog/threat-research/condi-ddos-botnet-spreads-via-tp-links-cve-2023-1389))

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1653-power-settings|T1653 Power Settings]]

- [[ws/mitre/techniques/T1653-power-settings-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0417 Detection Strategy for Power Settings Abuse](https://attack.mitre.org/detectionstrategies/DET0417)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Sleep, shut down, hibernate](https://www.avg.com/en/signal/should-you-shut-down-sleep-or-hibernate-your-pc-or-mac-laptop)
- [CoinLoader: A Sophisticated Malware Loader Campaign](https://www.avira.com/en/blog/coinloader-a-sophisticated-malware-loader-campaign)
- [BATLOADER: The Evasive Downloader Malware](https://blogs.vmware.com/security/2022/11/batloader-the-evasive-downloader-malware.html)
- [Two New Monero Malware Attacks Target Windows and Android Users](https://securityintelligence.com/news/two-new-monero-malware-attacks-target-windows-and-android-users/)
- [Condi-Botnet-binaries](https://www.fortinet.com/blog/threat-research/condi-ddos-botnet-spreads-via-tp-links-cve-2023-1389)
- [systemdsleep Linux](https://man7.org/linux/man-pages/man5/systemd-sleep.conf.5.html)
- [Microsoft: Powercfg command-line options](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options?adlt=strict)
