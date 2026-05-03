---
title: "NBTscan"
mitre_id: "S0590"
type: "tool"
stix_id: "tool--b63970b7-ddfb-4aee-97b1-80d335e033a8"
created: "2021-03-17T15:26:20.015Z"
modified: "2025-04-25T14:45:26.872Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Daniyal Naeem, BT Security"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0590"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0590"
    url: "https://attack.mitre.org/software/S0590"
  - source_name: "Debian nbtscan Nov 2019"
    url: "https://manpages.debian.org/testing/nbtscan/nbtscan.1.en.html"
  - source_name: "FireEye APT39 Jan 2019"
    url: "https://www.fireeye.com/blog/threat-research/2019/01/apt39-iranian-cyber-espionage-group-focused-on-personal-information.html"
  - source_name: "SecTools nbtscan June 2003"
    url: "https://sectools.org/tool/nbtscan/"
  - source_name: "Symantec Waterbug Jun 2019"
    url: "https://www.symantec.com/blogs/threat-intelligence/waterbug-espionage-governments"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "NBTscan"
platforms:
  - "Windows"
  - "Linux"
  - "macOS"
techniques:
  - "T1016"
  - "T1018"
  - "T1033"
  - "T1040"
  - "T1046"
---

[[kb/mitre/tools/nbtscan_s0590|NBTscan]] is an open source tool that has been used by state groups to conduct internal reconnaissance within a compromised network.([Debian nbtscan Nov 2019](https://manpages.debian.org/testing/nbtscan/nbtscan.1.en.html))([SecTools nbtscan June 2003](https://sectools.org/tool/nbtscan/))([Symantec Waterbug Jun 2019](https://www.symantec.com/blogs/threat-intelligence/waterbug-espionage-governments))([FireEye APT39 Jan 2019](https://www.fireeye.com/blog/threat-research/2019/01/apt39-iranian-cyber-espionage-group-focused-on-personal-information.html))

- [[ws/mitre/tools/nbtscan_s0590-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1018-remote-system-discovery|T1018 Remote System Discovery]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1040-network-sniffing|T1040 Network Sniffing]]
- [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]

## References

- [Debian nbtscan Nov 2019](https://manpages.debian.org/testing/nbtscan/nbtscan.1.en.html)
- [FireEye APT39 Jan 2019](https://www.fireeye.com/blog/threat-research/2019/01/apt39-iranian-cyber-espionage-group-focused-on-personal-information.html)
- [SecTools nbtscan June 2003](https://sectools.org/tool/nbtscan/)
- [Symantec Waterbug Jun 2019](https://www.symantec.com/blogs/threat-intelligence/waterbug-espionage-governments)
