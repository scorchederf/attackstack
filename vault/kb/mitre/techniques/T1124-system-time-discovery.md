---
title: "System Time Discovery"
mitre_id: "T1124"
type: "technique"
stix_id: "attack-pattern--f3c544dc-673c-4ef3-accb-53229f1ae077"
created: "2017-05-31T21:31:37.450Z"
modified: "2025-10-24T17:49:36.399Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "FIRST.ORG's Cyber Threat Intelligence SIG"
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1124"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1124"
    url: "https://attack.mitre.org/techniques/T1124"
  - source_name: "systemsetup mac time"
    url: "https://support.apple.com/en-gb/guide/remote-desktop/apd95406b8d/mac"
  - source_name: "linux system time"
    url: "https://wiki.archlinux.org/title/System_time"
  - source_name: "MAGNET GOBLIN"
    url: "https://research.checkpoint.com/2024/magnet-goblin-targets-publicly-facing-servers-using-1-day-vulnerabilities/"
  - source_name: "show_clock_detail_cisco_cmd"
    url: "https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/security/s1/sec-s1-cr-book/sec-cr-s2.html#wp1896741674"
  - source_name: "Mac Time Sync"
    url: "https://www.macinstruct.com/tutorials/synchronize-your-macs-clock-with-a-time-server/"
  - source_name: "ESET DazzleSpy Jan 2022"
    url: "https://www.welivesecurity.com/2022/01/25/watering-hole-deploys-new-macos-malware-dazzlespy-asia/"
  - source_name: "AnyRun TimeBomb"
    url: "https://any.run/cybersecurity-blog/time-bombs-malware-with-delayed-execution/"
  - source_name: "Technet Windows Time Service"
    url: "https://technet.microsoft.com/windows-server-docs/identity/ad-ds/get-started/windows-time-service/windows-time-service-tools-and-settings"
  - source_name: "MSDN System Time"
    url: "https://msdn.microsoft.com/ms724961.aspx"
  - source_name: "RSA EU12 They're Inside"
    url: "https://www.rsaconference.com/writable/presentations/file_upload/ht-209_rivner_schwartz.pdf"
  - source_name: "System Information Discovery Technique"
    url: "https://www.picussecurity.com/resource/the-system-information-discovery-technique-explained-mitre-attack-t1082"
  - source_name: "Virtualization/Sandbox Evasion"
    url: "https://www.picussecurity.com/resource/virtualization/sandbox-evasion-how-attackers-avoid-malware-analysis"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0001"
  - "DC0002"
  - "DC0005"
  - "DC0016"
  - "DC0021"
  - "DC0032"
  - "DC0034"
  - "DC0035"
  - "DC0039"
  - "DC0061"
  - "DC0064"
tools:
  - "S1087"
  - "S0039"
  - "S0692"
---

An adversary may gather the system time and/or time zone settings from a local or remote system. The system time is set and stored by services, such as the Windows Time Service on Windows or `systemsetup` on macOS.([MSDN System Time](https://msdn.microsoft.com/ms724961.aspx))([Technet Windows Time Service](https://technet.microsoft.com/windows-server-docs/identity/ad-ds/get-started/windows-time-service/windows-time-service-tools-and-settings))([systemsetup mac time](https://support.apple.com/en-gb/guide/remote-desktop/apd95406b8d/mac)) These time settings may also be synchronized between systems and services in an enterprise network, typically accomplished with a network time server within a domain.([Mac Time Sync](https://www.macinstruct.com/tutorials/synchronize-your-macs-clock-with-a-time-server/))([linux system time](https://wiki.archlinux.org/title/System_time))

System time information may be gathered in a number of ways, such as with [[kb/mitre/tools/net_s0039|Net]] on Windows by performing `net time \\hostname` to gather the system time on a remote system. The victim's time zone may also be inferred from the current system time or gathered by using `w32tm /tz`.([Technet Windows Time Service](https://technet.microsoft.com/windows-server-docs/identity/ad-ds/get-started/windows-time-service/windows-time-service-tools-and-settings)) In addition, adversaries can discover device uptime through functions such as `GetTickCount()` to determine how long it has been since the system booted up.([Virtualization/Sandbox Evasion](https://www.picussecurity.com/resource/virtualization/sandbox-evasion-how-attackers-avoid-malware-analysis))

On network devices, [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] commands such as `show clock detail` can be used to see the current time configuration.([show_clock_detail_cisco_cmd](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/security/s1/sec-s1-cr-book/sec-cr-s2.html#wp1896741674)) On ESXi servers, `esxcli system clock get` can be used for the same purpose.

In addition, system calls – such as `time()` – have been used to collect the current time on Linux devices.([MAGNET GOBLIN](https://research.checkpoint.com/2024/magnet-goblin-targets-publicly-facing-servers-using-1-day-vulnerabilities/)) On macOS systems, adversaries may use commands such as `systemsetup -gettimezone` or `timeIntervalSinceNow` to gather current time zone information or current date and time.([System Information Discovery Technique](https://www.picussecurity.com/resource/the-system-information-discovery-technique-explained-mitre-attack-t1082))([ESET DazzleSpy Jan 2022](https://www.welivesecurity.com/2022/01/25/watering-hole-deploys-new-macos-malware-dazzlespy-asia/))

This information could be useful for performing other techniques, such as executing a file with a [[kb/mitre/techniques/T1053-scheduled-task-job|Scheduled Task/Job]]([RSA EU12 They're Inside](https://www.rsaconference.com/writable/presentations/file_upload/ht-209_rivner_schwartz.pdf)), or to discover locality information based on time zone to assist in victim targeting (i.e. [[kb/mitre/techniques/T1614-system-location-discovery|System Location Discovery]]). Adversaries may also use knowledge of system time as part of a time bomb, or delaying execution until a specified date/time.([AnyRun TimeBomb](https://any.run/cybersecurity-blog/time-bombs-malware-with-delayed-execution/))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1124-system-time-discovery|T1124 System Time Discovery]]

- [[ws/mitre/techniques/T1124-system-time-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0151 Behavior-chain, platform-aware detection strategy for T1124 System Time Discovery](https://attack.mitre.org/detectionstrategies/DET0151)

## Data Components

- [[kb/mitre/data-components/DC0001-scheduled-job-creation|DC0001 Scheduled Job Creation]]
- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0005-scheduled-job-metadata|DC0005 Scheduled Job Metadata]]
- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [systemsetup mac time](https://support.apple.com/en-gb/guide/remote-desktop/apd95406b8d/mac)
- [linux system time](https://wiki.archlinux.org/title/System_time)
- [MAGNET GOBLIN](https://research.checkpoint.com/2024/magnet-goblin-targets-publicly-facing-servers-using-1-day-vulnerabilities/)
- [show_clock_detail_cisco_cmd](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/security/s1/sec-s1-cr-book/sec-cr-s2.html#wp1896741674)
- [Mac Time Sync](https://www.macinstruct.com/tutorials/synchronize-your-macs-clock-with-a-time-server/)
- [ESET DazzleSpy Jan 2022](https://www.welivesecurity.com/2022/01/25/watering-hole-deploys-new-macos-malware-dazzlespy-asia/)
- [AnyRun TimeBomb](https://any.run/cybersecurity-blog/time-bombs-malware-with-delayed-execution/)
- [Technet Windows Time Service](https://technet.microsoft.com/windows-server-docs/identity/ad-ds/get-started/windows-time-service/windows-time-service-tools-and-settings)
- [MSDN System Time](https://msdn.microsoft.com/ms724961.aspx)
- [RSA EU12 They're Inside](https://www.rsaconference.com/writable/presentations/file_upload/ht-209_rivner_schwartz.pdf)
- [System Information Discovery Technique](https://www.picussecurity.com/resource/the-system-information-discovery-technique-explained-mitre-attack-t1082)
- [Virtualization/Sandbox Evasion](https://www.picussecurity.com/resource/virtualization/sandbox-evasion-how-attackers-avoid-malware-analysis)
