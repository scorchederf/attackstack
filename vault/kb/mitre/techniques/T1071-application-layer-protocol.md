---
title: "Application Layer Protocol"
mitre_id: "T1071"
type: "technique"
stix_id: "attack-pattern--355be19c-ffc9-46d5-8d50-d6a036c675b6"
created: "2017-05-31T21:30:56.776Z"
modified: "2025-10-24T17:48:38.368Z"
version: "2.4"
domains:
  - "enterprise-attack"
contributors:
  - "Duane Michael"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1071"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/command-and-control"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0011"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
  - "Network Devices"
  - "ESXi"
data_sources: []
data_components: []
tools:
  - "S0633"
---

Adversaries may communicate using OSI application layer protocols to avoid detection/network filtering by blending in with existing traffic. Commands to the remote system, and often the results of those commands, will be embedded within the protocol traffic between the client and server. 

Adversaries may utilize many different protocols, including those used for web browsing, transferring files, electronic mail, DNS, or publishing/subscribing. For connections that occur internally within an enclave (such as those between a proxy or pivot node and other nodes), commonly used protocols are SMB, SSH, or RDP.(Citation: Mandiant APT29 Eye Spy Email Nov 22) 

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1071-application-layer-protocol|T1071 Application Layer Protocol]]

- [[ws/mitre/techniques/T1071-application-layer-protocol-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1071](https://attack.mitre.org/techniques/T1071)
- [University of Birmingham C2](https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf)
- [Mandiant APT29 Eye Spy Email Nov 22](https://www.mandiant.com/resources/blog/unc3524-eye-spy-email)
