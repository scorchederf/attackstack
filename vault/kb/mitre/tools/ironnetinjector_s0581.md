---
title: "IronNetInjector"
mitre_id: "S0581"
type: "tool"
stix_id: "tool--b1595ddd-a783-482a-90e1-8afc8d48467e"
created: "2021-02-24T21:28:44.175Z"
modified: "2024-04-11T02:14:36.791Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0581"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0581"
    url: "https://attack.mitre.org/software/S0581"
  - source_name: "Unit 42 IronNetInjector February 2021"
    url: "https://unit42.paloaltonetworks.com/ironnetinjector/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "IronNetInjector"
platforms:
  - "Windows"
techniques:
  - "T1027.013"
  - "T1036.004"
  - "T1053.005"
  - "T1055"
  - "T1055.001"
  - "T1057"
  - "T1059.006"
  - "T1140"
---

[[kb/mitre/tools/ironnetinjector_s0581|IronNetInjector]] is a [Turla](https://attack.mitre.org/groups/G0010) toolchain that utilizes scripts from the open-source IronPython implementation of Python with a .NET injector to drop one or more payloads including [ComRAT](https://attack.mitre.org/software/S0126).([Unit 42 IronNetInjector February 2021](https://unit42.paloaltonetworks.com/ironnetinjector/))

- [[ws/mitre/tools/ironnetinjector_s0581-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1027.013-encrypted-encoded-file|T1027.013 Encrypted/Encoded File]]
- [[kb/mitre/techniques/T1036.004-masquerade-task-or-service|T1036.004 Masquerade Task or Service]]
- [[kb/mitre/techniques/T1053.005-scheduled-task|T1053.005 Scheduled Task]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
  - [[kb/mitre/techniques/T1055.001-dynamic-link-library-injection|T1055.001 Dynamic-link Library Injection]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1059.006-python|T1059.006 Python]]
- [[kb/mitre/techniques/T1140-deobfuscate-decode-files-or-information|T1140 Deobfuscate/Decode Files or Information]]

## References

- [Unit 42 IronNetInjector February 2021](https://unit42.paloaltonetworks.com/ironnetinjector/)
