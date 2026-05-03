---
title: "Drive Access"
mitre_id: "DC0054"
type: "data-component"
stix_id: "x-mitre-data-component--73ff2dcc-24b1-4368-b9dc-706dd9e68354"
created: "2021-10-20T15:05:19.273Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0054"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0054"
    url: "https://attack.mitre.org/datacomponents/DC0054"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Refers to the act of accessing a data storage device, such as a hard drive, SSD, USB, or network-mounted drive. This data component logs the opening or mounting of drives, capturing activities such as reading, writing, or executing files within an assigned drive letter (e.g., `C:\`, `/mnt/drive`) or mount point. Examples: 

- Removable Drive Insertion: A USB drive is inserted, assigned the letter `F:\`, and files are accessed.
- Network Drive Mounting: A network share `\\server\share` is mapped to the drive `Z:\`.
- External Hard Drive Access: An external drive is connected, mounted at `/mnt/backup`, and accessed for copying files.
- System Volume Access: The system volume `C:\` is accessed for modifications to critical files.
- Cloud-Synced Drives: Cloud storage drives like OneDrive or Google Drive are accessed via local mounts.

- [[ws/mitre/data-components/DC0054-drive-access-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
