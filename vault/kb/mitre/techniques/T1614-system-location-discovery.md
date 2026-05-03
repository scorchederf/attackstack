---
title: "System Location Discovery"
mitre_id: "T1614"
type: "technique"
stix_id: "attack-pattern--c877e33f-1df6-40d6-b1e7-ce70f16f4979"
created: "2021-04-01T16:42:08.735Z"
modified: "2025-10-24T17:49:22.536Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Pooja Natarajan, NEC Corporation India"
  - "Hiroki Nagahama, NEC Corporation"
  - "Manikantan Srinivasan, NEC Corporation India"
  - "Wes Hurd"
  - "Katie Nickels, Red Canary"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1614"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1614"
    url: "https://attack.mitre.org/techniques/T1614"
  - source_name: "Bleepingcomputer RAT malware 2020"
    url: "https://www.bleepingcomputer.com/news/security/new-rat-malware-gets-commands-via-discord-has-ransomware-feature/"
  - source_name: "AWS Instance Identity Documents"
    url: "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-identity-documents.html"
  - source_name: "Securelist Trasparent Tribe 2020"
    url: "https://securelist.com/transparent-tribe-part-1/98127/"
  - source_name: "FBI Ragnar Locker 2020"
    url: "https://s3.documentcloud.org/documents/20413525/fbi-flash-indicators-of-compromise-ragnar-locker-ransomware-11192020-bc.pdf"
  - source_name: "Microsoft Azure Instance Metadata 2021"
    url: "https://docs.microsoft.com/en-us/azure/virtual-machines/windows/instance-metadata-service?tabs=windows"
  - source_name: "Sophos Geolocation 2016"
    url: "https://news.sophos.com/en-us/2016/05/03/location-based-ransomware-threat-research/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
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
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0021"
  - "DC0032"
  - "DC0064"
  - "DC0085"
tools:
  - "S0262"
  - "S0332"
---


Adversaries may gather information in an attempt to calculate the geographical location of a victim host. Adversaries may use the information from [[kb/mitre/techniques/T1614-system-location-discovery|System Location Discovery]] during automated discovery to shape follow-on behaviors, including whether or not the adversary fully infects the target and/or attempts specific actions.

Adversaries may attempt to infer the location of a system using various system checks, such as time zone, keyboard layout, and/or language settings.([FBI Ragnar Locker 2020](https://s3.documentcloud.org/documents/20413525/fbi-flash-indicators-of-compromise-ragnar-locker-ransomware-11192020-bc.pdf))([Sophos Geolocation 2016](https://news.sophos.com/en-us/2016/05/03/location-based-ransomware-threat-research/))([Bleepingcomputer RAT malware 2020](https://www.bleepingcomputer.com/news/security/new-rat-malware-gets-commands-via-discord-has-ransomware-feature/)) Windows API functions such as `GetLocaleInfoW` can also be used to determine the locale of the host.([FBI Ragnar Locker 2020](https://s3.documentcloud.org/documents/20413525/fbi-flash-indicators-of-compromise-ragnar-locker-ransomware-11192020-bc.pdf)) In cloud environments, an instance's availability zone may also be discovered by accessing the instance metadata service from the instance.([AWS Instance Identity Documents](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-identity-documents.html))([Microsoft Azure Instance Metadata 2021](https://docs.microsoft.com/en-us/azure/virtual-machines/windows/instance-metadata-service?tabs=windows))

Adversaries may also attempt to infer the location of a victim host using IP addressing, such as via online geolocation IP-lookup services.([Securelist Trasparent Tribe 2020](https://securelist.com/transparent-tribe-part-1/98127/))([Sophos Geolocation 2016](https://news.sophos.com/en-us/2016/05/03/location-based-ransomware-threat-research/))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1614-system-location-discovery|T1614 System Location Discovery]]

- [[ws/mitre/techniques/T1614-system-location-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

- [DET0043 Detection Strategy for System Location Discovery](https://attack.mitre.org/detectionstrategies/DET0043)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Bleepingcomputer RAT malware 2020](https://www.bleepingcomputer.com/news/security/new-rat-malware-gets-commands-via-discord-has-ransomware-feature/)
- [AWS Instance Identity Documents](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-identity-documents.html)
- [Securelist Trasparent Tribe 2020](https://securelist.com/transparent-tribe-part-1/98127/)
- [FBI Ragnar Locker 2020](https://s3.documentcloud.org/documents/20413525/fbi-flash-indicators-of-compromise-ragnar-locker-ransomware-11192020-bc.pdf)
- [Microsoft Azure Instance Metadata 2021](https://docs.microsoft.com/en-us/azure/virtual-machines/windows/instance-metadata-service?tabs=windows)
- [Sophos Geolocation 2016](https://news.sophos.com/en-us/2016/05/03/location-based-ransomware-threat-research/)
