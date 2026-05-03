---
title: "Drive Creation"
mitre_id: "DC0042"
type: "data-component"
stix_id: "x-mitre-data-component--3d6e6b3b-4aa8-40e1-8c47-91db0f313d9f"
created: "2021-10-20T15:05:19.273Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "ics-attack"
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0042"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0042"
    url: "https://attack.mitre.org/datacomponents/DC0042"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

The activity of assigning a new drive letter or creating a mount point for a data storage device, such as a USB, network share, or external hard drive, enabling access to its content on a host system. Examples: 

- USB Drive Insertion: A USB drive is plugged in and automatically assigned the letter `E:\` on a Windows machine.
- Network Drive Mapping: A network share `\\server\share` is mapped to the drive `Z:\`.
- Virtual Drive Creation: A virtual disk is mounted on `/mnt/virtualdrive` using an ISO image or a virtual hard disk (VHD).
- Cloud Storage Mounting: Google Drive is mounted as `G:\` on a Windows machine using a cloud sync tool.
- External Storage Integration: An external HDD or SSD is connected and assigned `/mnt/external` on a Linux system..

- [[ws/mitre/data-components/DC0042-drive-creation-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
