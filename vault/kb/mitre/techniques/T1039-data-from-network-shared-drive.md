---
title: "Data from Network Shared Drive"
mitre_id: "T1039"
type: "technique"
stix_id: "attack-pattern--ae676644-d2d2-41b7-af7e-9bed1b55898c"
created: "2017-05-31T21:30:41.022Z"
modified: "2025-10-24T17:49:13.555Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "David Tayouri"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1039"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
data_sources: []
data_components: []
tools: []
---

Adversaries may search network shares on computers they have compromised to find files of interest. Sensitive data can be collected from remote systems via shared network drives (host shared directory, network file server, etc.) that are accessible from the current system prior to Exfiltration. Interactive command shells may be in use, and common functionality within [cmd](https://attack.mitre.org/software/S0106) may be used to gather information.

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1039-data-from-network-shared-drive|T1039 Data from Network Shared Drive]]

- [[ws/mitre/techniques/T1039-data-from-network-shared-drive-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1039](https://attack.mitre.org/techniques/T1039)
