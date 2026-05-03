---
title: "Drive"
mitre_id: "DS0016"
type: "data-source"
stix_id: "x-mitre-data-source--61bbbf27-f7c3-46ba-a6bc-48ae76928065"
created: "2021-10-20T15:05:19.272Z"
modified: "2025-10-21T15:10:28.402Z"
version: "1.0"
domains:
  - "ics-attack"
  - "enterprise-attack"
contributors:
  - "Center for Threat-Informed Defense (CTID)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datasources/DS0016"
external_references:
  - source_name: "mitre-attack"
    external_id: "DS0016"
    url: "https://attack.mitre.org/datasources/DS0016"
  - source_name: "Sysmon EID 9"
    url: "https://docs.microsoft.com/sysinternals/downloads/sysmon#event-id-9-rawaccessread"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-source"
  - "status/deprecated"
data_components: []
---

A non-volatile data storage device (hard drive, floppy disk, USB flash drive) with at least one formatted partition, typically mounted to the file system and/or assigned a drive letter([Sysmon EID 9](https://docs.microsoft.com/sysinternals/downloads/sysmon#event-id-9-rawaccessread))

- [[ws/mitre/data-sources/DS0016-drive-note|Note does not exist, click to create]]

## Data Components

- DS0016 Drive

## References

- [Sysmon EID 9](https://docs.microsoft.com/sysinternals/downloads/sysmon#event-id-9-rawaccessread)
