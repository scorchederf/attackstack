---
title: "Hardware Additions"
mitre_id: "T1200"
type: "technique"
stix_id: "attack-pattern--d40239b3-05ff-46d8-9bdd-b46d13463ef9"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-10-24T17:49:26.803Z"
version: "1.7"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1200"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1200"
    url: "https://attack.mitre.org/techniques/T1200"
  - source_name: "Ossmann Star Feb 2011"
    url: "https://ossmann.blogspot.com/2011/02/throwing-star-lan-tap.html"
  - source_name: "Aleks Weapons Nov 2015"
    url: "https://www.youtube.com/watch?v=lDvf4ScWbcQ"
  - source_name: "McMillan Pwn March 2012"
    url: "https://arstechnica.com/information-technology/2012/03/the-pwn-plug-is-a-little-white-box-that-can-hack-your-network/"
  - source_name: "Frisk DMA August 2016"
    url: "https://www.youtube.com/watch?v=fXthwl6ShOg"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/initial-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0001"
platforms:
  - "Windows"
  - "Linux"
  - "macOS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0038"
  - "DC0039"
  - "DC0042"
  - "DC0078"
  - "DC0079"
  - "DC0082"
tools: []
---

Adversaries may physically introduce computer accessories, networking hardware, or other computing devices into a system or network that can be used as a vector to gain access. Rather than just connecting and distributing payloads via removable storage (i.e. [[kb/mitre/techniques/T1091-replication-through-removable-media|Replication Through Removable Media]]), more robust hardware additions can be used to introduce new functionalities and/or features into a system that can then be abused.

While public references of usage by threat actors are scarce, many red teams/penetration testers leverage hardware additions for initial access. Commercial and open source products can be leveraged with capabilities such as passive network tapping, network traffic modification (i.e. [[kb/mitre/techniques/T1557-adversary-in-the-middle|Adversary-in-the-Middle]]), keystroke injection, kernel memory reading via DMA, addition of new wireless access points to an existing network, and others.([Ossmann Star Feb 2011](https://ossmann.blogspot.com/2011/02/throwing-star-lan-tap.html))([Aleks Weapons Nov 2015](https://www.youtube.com/watch?v=lDvf4ScWbcQ))([Frisk DMA August 2016](https://www.youtube.com/watch?v=fXthwl6ShOg))([McMillan Pwn March 2012](https://arstechnica.com/information-technology/2012/03/the-pwn-plug-is-a-little-white-box-that-can-hack-your-network/))

**Tactics:** [[kb/mitre/tactics/TA0001-initial-access|TA0001 Initial Access]]  
**Technique:** [[kb/mitre/techniques/T1200-hardware-additions|T1200 Hardware Additions]]

- [[ws/mitre/techniques/T1200-hardware-additions-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0069 Detect unauthorized or suspicious Hardware Additions (USB/Thunderbolt/Network)](https://attack.mitre.org/detectionstrategies/DET0069)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0042-drive-creation|DC0042 Drive Creation]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0079-driver-load|DC0079 Driver Load]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [Ossmann Star Feb 2011](https://ossmann.blogspot.com/2011/02/throwing-star-lan-tap.html)
- [Aleks Weapons Nov 2015](https://www.youtube.com/watch?v=lDvf4ScWbcQ)
- [McMillan Pwn March 2012](https://arstechnica.com/information-technology/2012/03/the-pwn-plug-is-a-little-white-box-that-can-hack-your-network/)
- [Frisk DMA August 2016](https://www.youtube.com/watch?v=fXthwl6ShOg)
