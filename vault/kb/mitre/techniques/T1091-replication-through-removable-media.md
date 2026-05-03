---
title: "Replication Through Removable Media"
mitre_id: "T1091"
type: "technique"
stix_id: "attack-pattern--3b744087-9945-4a6f-91e8-9dbceda417a4"
created: "2017-05-31T21:31:08.977Z"
modified: "2025-10-24T17:48:40.752Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "Joas Antonio dos Santos, @C0d3Cr4zy"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1091"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1091"
    url: "https://attack.mitre.org/techniques/T1091"
  - source_name: "Windows Malware Infecting Android"
    url: "https://www.computerworld.com/article/2486903/windows-malware-tries-to-infect-android-devices-connected-to-pcs.html"
  - source_name: "iPhone Charging Cable Hack"
    url: "https://techcrunch.com/2019/08/12/iphone-charging-cable-hack-computer-def-con/"
  - source_name: "Exploiting Smartphone USB"
    url: "https://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.226.3427&rep=rep1&type=pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/initial-access"
  - "tactic/lateral-movement"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0001"
  - "TA0008"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0042"
  - "DC0055"
tools: []
---

Adversaries may move onto systems, possibly those on disconnected or air-gapped networks, by copying malware to removable media and taking advantage of Autorun features when the media is inserted into a system and executes. In the case of Lateral Movement, this may occur through modification of executable files stored on removable media or by copying malware and renaming it to look like a legitimate file to trick users into executing it on a separate system. In the case of Initial Access, this may occur through manual manipulation of the media, modification of systems used to initially format the media, or modification to the media's firmware itself.

Mobile devices may also be used to infect PCs with malware if connected via USB.([Exploiting Smartphone USB](https://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.226.3427&rep=rep1&type=pdf)) This infection may be achieved using devices (Android, iOS, etc.) and, in some instances, USB charging cables.([Windows Malware Infecting Android](https://www.computerworld.com/article/2486903/windows-malware-tries-to-infect-android-devices-connected-to-pcs.html))([iPhone Charging Cable Hack](https://techcrunch.com/2019/08/12/iphone-charging-cable-hack-computer-def-con/)) For example, when a smartphone is connected to a system, it may appear to be mounted similar to a USB-connected disk drive. If malware that is compatible with the connected system is on the mobile device, the malware could infect the machine (especially if Autorun features are enabled).

**Tactics:** [[kb/mitre/tactics/TA0001-initial-access|TA0001 Initial Access]], [[kb/mitre/tactics/TA0008-lateral-movement|TA0008 Lateral Movement]]  
**Technique:** [[kb/mitre/techniques/T1091-replication-through-removable-media|T1091 Replication Through Removable Media]]

- [[ws/mitre/techniques/T1091-replication-through-removable-media-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0301 Removable Media Execution Chain Detection via File and Process Activity](https://attack.mitre.org/detectionstrategies/DET0301)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0042-drive-creation|DC0042 Drive Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]

## References

- [Windows Malware Infecting Android](https://www.computerworld.com/article/2486903/windows-malware-tries-to-infect-android-devices-connected-to-pcs.html)
- [iPhone Charging Cable Hack](https://techcrunch.com/2019/08/12/iphone-charging-cable-hack-computer-def-con/)
- [Exploiting Smartphone USB](https://citeseerx.ist.psu.edu/viewdoc/download?doi=10.1.1.226.3427&rep=rep1&type=pdf)
