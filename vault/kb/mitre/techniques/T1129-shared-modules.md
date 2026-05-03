---
title: "Shared Modules"
mitre_id: "T1129"
type: "technique"
stix_id: "attack-pattern--0a5231ec-41af-4a35-83d0-6bdf11f28c65"
created: "2017-05-31T21:31:40.542Z"
modified: "2025-10-24T17:48:22.302Z"
version: "2.3"
domains:
  - "enterprise-attack"
contributors:
  - "Stefan Kanthak"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1129"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1129"
    url: "https://attack.mitre.org/techniques/T1129"
  - source_name: "RotaJakiro 2021 netlab360 analysis"
    url: "https://blog.netlab.360.com/stealth_rotajakiro_backdoor_en/"
  - source_name: "Apple Dev Dynamic Libraries"
    url: "https://developer.apple.com/library/archive/documentation/DeveloperTools/Conceptual/DynamicLibraries/100-Articles/OverviewOfDynamicLibraries.html"
  - source_name: "Unit42 OceanLotus 2017"
    url: "https://unit42.paloaltonetworks.com/unit42-new-improved-macos-backdoor-oceanlotus/"
  - source_name: "Microsoft DLL"
    url: "https://learn.microsoft.com/troubleshoot/windows-client/deployment/dynamic-link-library"
  - source_name: "Linux Shared Libraries"
    url: "https://tldp.org/HOWTO/Program-Library-HOWTO/shared-libraries.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0034"
  - "DC0039"
  - "DC0055"
  - "DC0082"
  - "DC0085"
tools: []
---

Adversaries may execute malicious payloads via loading shared modules. Shared modules are executable files that are loaded into processes to provide access to reusable code, such as specific custom functions or invoking OS API functions (i.e., [[kb/mitre/techniques/T1106-native-api|Native API]]).

Adversaries may use this functionality as a way to execute arbitrary payloads on a victim system. For example, adversaries can modularize functionality of their malware into shared objects that perform various functions such as managing C2 network communications or execution of specific actions on objective.

The Linux & macOS module loader can load and execute shared objects from arbitrary local paths. This functionality resides in `dlfcn.h` in functions such as `dlopen` and `dlsym`. Although macOS can execute `.so` files, common practice uses `.dylib` files.([Apple Dev Dynamic Libraries](https://developer.apple.com/library/archive/documentation/DeveloperTools/Conceptual/DynamicLibraries/100-Articles/OverviewOfDynamicLibraries.html))([Linux Shared Libraries](https://tldp.org/HOWTO/Program-Library-HOWTO/shared-libraries.html))([RotaJakiro 2021 netlab360 analysis](https://blog.netlab.360.com/stealth_rotajakiro_backdoor_en/))([Unit42 OceanLotus 2017](https://unit42.paloaltonetworks.com/unit42-new-improved-macos-backdoor-oceanlotus/))

The Windows module loader can be instructed to load DLLs from arbitrary local paths and arbitrary Universal Naming Convention (UNC) network paths. This functionality resides in `NTDLL.dll` and is part of the Windows [[kb/mitre/techniques/T1106-native-api|Native API]] which is called from functions like `LoadLibrary` at run time.([Microsoft DLL](https://learn.microsoft.com/troubleshoot/windows-client/deployment/dynamic-link-library))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1129-shared-modules|T1129 Shared Modules]]

- [[ws/mitre/techniques/T1129-shared-modules-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0018 Behavior-chain, platform-aware detection strategy for T1129 Shared Modules](https://attack.mitre.org/detectionstrategies/DET0018)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [RotaJakiro 2021 netlab360 analysis](https://blog.netlab.360.com/stealth_rotajakiro_backdoor_en/)
- [Apple Dev Dynamic Libraries](https://developer.apple.com/library/archive/documentation/DeveloperTools/Conceptual/DynamicLibraries/100-Articles/OverviewOfDynamicLibraries.html)
- [Unit42 OceanLotus 2017](https://unit42.paloaltonetworks.com/unit42-new-improved-macos-backdoor-oceanlotus/)
- [Microsoft DLL](https://learn.microsoft.com/troubleshoot/windows-client/deployment/dynamic-link-library)
- [Linux Shared Libraries](https://tldp.org/HOWTO/Program-Library-HOWTO/shared-libraries.html)
