---
title: "Firmware Corruption"
mitre_id: "T1495"
type: "technique"
stix_id: "attack-pattern--f5bb433e-bdf6-4781-84bc-35e97e43be89"
created: "2019-04-12T18:28:15.451Z"
modified: "2025-10-24T17:49:37.207Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1495"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1495"
    url: "https://attack.mitre.org/techniques/T1495"
  - source_name: "cisa_malware_orgs_ukraine"
    url: "https://www.cisa.gov/uscert/ncas/alerts/aa22-057a"
  - source_name: "dhs_threat_to_net_devices"
    url: "https://cyber.dhs.gov/assets/report/ar-16-20173.pdf"
  - source_name: "MITRE Trustworthy Firmware Measurement"
    url: "http://www.mitre.org/publications/project-stories/going-deep-into-the-bios-with-mitre-firmware-security-research"
  - source_name: "Symantec Chernobyl W95.CIH"
    url: "https://web.archive.org/web/20190508170055/https://www.symantec.com/security-center/writeup/2000-122010-2655-99"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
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
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0004"
  - "DC0032"
  - "DC0079"
  - "DC0085"
tools: []
---

Adversaries may overwrite or corrupt the flash memory contents of system BIOS or other firmware in devices attached to a system in order to render them inoperable or unable to boot, thus denying the availability to use the devices and/or the system.([Symantec Chernobyl W95.CIH](https://web.archive.org/web/20190508170055/https://www.symantec.com/security-center/writeup/2000-122010-2655-99)) Firmware is software that is loaded and executed from non-volatile memory on hardware devices in order to initialize and manage device functionality. These devices may include the motherboard, hard drive, or video cards.

In general, adversaries may manipulate, overwrite, or corrupt firmware in order to deny the use of the system or devices. For example, corruption of firmware responsible for loading the operating system for network devices may render the network devices inoperable.([dhs_threat_to_net_devices](https://cyber.dhs.gov/assets/report/ar-16-20173.pdf))([cisa_malware_orgs_ukraine](https://www.cisa.gov/uscert/ncas/alerts/aa22-057a)) Depending on the device, this attack may also result in [[kb/mitre/techniques/T1485-data-destruction|Data Destruction]]. 

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1495-firmware-corruption|T1495 Firmware Corruption]]

- [[ws/mitre/techniques/T1495-firmware-corruption-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0167 Firmware Modification via Flash Tool or Corrupted Firmware Upload](https://attack.mitre.org/detectionstrategies/DET0167)

## Data Components

- [[kb/mitre/data-components/DC0004-firmware-modification|DC0004 Firmware Modification]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0079-driver-load|DC0079 Driver Load]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [cisa_malware_orgs_ukraine](https://www.cisa.gov/uscert/ncas/alerts/aa22-057a)
- [dhs_threat_to_net_devices](https://cyber.dhs.gov/assets/report/ar-16-20173.pdf)
- [Symantec Chernobyl W95.CIH](https://web.archive.org/web/20190508170055/https://www.symantec.com/security-center/writeup/2000-122010-2655-99)
