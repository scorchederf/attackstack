---
title: "Process"
mitre_id: "DS0009"
type: "data-source"
stix_id: "x-mitre-data-source--e8b8ede7-337b-4c0c-8c32-5c7872c1ee22"
created: "2021-10-20T15:05:19.272Z"
modified: "2025-10-21T15:10:28.402Z"
version: "1.2"
domains:
  - "ics-attack"
  - "mobile-attack"
  - "enterprise-attack"
contributors:
  - "Center for Threat-Informed Defense (CTID)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datasources/DS0009"
external_references:
  - source_name: "mitre-attack"
    external_id: "DS0009"
    url: "https://attack.mitre.org/datasources/DS0009"
  - source_name: "Microsoft Processes and Threads"
    url: "https://docs.microsoft.com/en-us/windows/win32/procthread/processes-and-threads"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-source"
  - "status/deprecated"
data_components: []
---

Instances of computer programs that are being executed by at least one thread. Processes have memory space for process executables, loaded modules (DLLs or shared libraries), and allocated memory regions containing everything from user input to application-specific data structures([Microsoft Processes and Threads](https://docs.microsoft.com/en-us/windows/win32/procthread/processes-and-threads))

- [[ws/mitre/data-sources/DS0009-process-note|Note does not exist, click to create]]

## Data Components

- DS0009 Process

## References

- [Microsoft Processes and Threads](https://docs.microsoft.com/en-us/windows/win32/procthread/processes-and-threads)
