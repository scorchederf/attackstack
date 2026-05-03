---
title: "Module"
mitre_id: "DS0011"
type: "data-source"
stix_id: "x-mitre-data-source--f424e4b4-a8a4-4c58-a4ae-4f53bfd08563"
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
mitre_url: "https://attack.mitre.org/datasources/DS0011"
external_references:
  - source_name: "mitre-attack"
    external_id: "DS0011"
    url: "https://attack.mitre.org/datasources/DS0011"
  - source_name: "Microsoft LoadLibrary"
    url: "https://docs.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibrarya"
  - source_name: "Microsoft Module Class"
    url: "https://docs.microsoft.com/en-us/dotnet/api/system.reflection.module"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-source"
  - "status/deprecated"
data_components: []
---

Executable files consisting of one or more shared classes and interfaces, such as portable executable (PE) format binaries/dynamic link libraries (DLL), executable and linkable format (ELF) binaries/shared libraries, and Mach-O format binaries/shared libraries([Microsoft LoadLibrary](https://docs.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibrarya))([Microsoft Module Class](https://docs.microsoft.com/en-us/dotnet/api/system.reflection.module))

- [[ws/mitre/data-sources/DS0011-module-note|Note does not exist, click to create]]

## Data Components

- DS0011 Module

## References

- [Microsoft LoadLibrary](https://docs.microsoft.com/en-us/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibrarya)
- [Microsoft Module Class](https://docs.microsoft.com/en-us/dotnet/api/system.reflection.module)
