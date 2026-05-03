---
title: "ConnectWise"
mitre_id: "S0591"
type: "tool"
stix_id: "tool--842976c7-f9c8-41b2-8371-41dc64fbe261"
created: "2021-03-18T13:39:27.676Z"
modified: "2025-10-13T20:02:57.828Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0591"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0591"
    url: "https://attack.mitre.org/software/S0591"
  - source_name: "ScreenConnect"
  - source_name: "Anomali Static Kitten February 2021"
    url: "https://www.anomali.com/blog/probable-iranian-cyber-actors-static-kitten-conducting-cyberespionage-campaign-targeting-uae-and-kuwait-government-agencies"
  - source_name: "Trend Micro Muddy Water March 2021"
    url: "https://www.trendmicro.com/en_us/research/21/c/earth-vetala---muddywater-continues-to-target-organizations-in-t.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "ConnectWise"
  - "ScreenConnect"
platforms:
  - "Windows"
techniques:
  - "T1059.001"
  - "T1113"
  - "T1125"
---

[[kb/mitre/tools/connectwise_s0591|ConnectWise]] is a legitimate remote administration tool that has been used since at least 2016 by threat actors including [MuddyWater](https://attack.mitre.org/groups/G0069) and [GOLD SOUTHFIELD](https://attack.mitre.org/groups/G0115) to connect to and conduct lateral movement in target environments.([Anomali Static Kitten February 2021](https://www.anomali.com/blog/probable-iranian-cyber-actors-static-kitten-conducting-cyberespionage-campaign-targeting-uae-and-kuwait-government-agencies))([Trend Micro Muddy Water March 2021](https://www.trendmicro.com/en_us/research/21/c/earth-vetala---muddywater-continues-to-target-organizations-in-t.html))

- [[ws/mitre/tools/connectwise_s0591-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]

## References

- [Anomali Static Kitten February 2021](https://www.anomali.com/blog/probable-iranian-cyber-actors-static-kitten-conducting-cyberespionage-campaign-targeting-uae-and-kuwait-government-agencies)
- [Trend Micro Muddy Water March 2021](https://www.trendmicro.com/en_us/research/21/c/earth-vetala---muddywater-continues-to-target-organizations-in-t.html)
