---
title: "Compromise Host Software Binary"
mitre_id: "T1554"
type: "technique"
stix_id: "attack-pattern--960c3c86-1480-4d72-b4e0-8c242e84a5c5"
created: "2020-02-11T18:18:34.279Z"
modified: "2026-04-16T18:57:08.883Z"
version: "2.2"
domains:
  - "enterprise-attack"
contributors:
  - "CrowdStrike Falcon OverWatch"
  - "Liran Ravich, CardinalOps"
  - "Jamie Williams (U \u03c9 U), PANW Unit 42"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1554"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1554"
    url: "https://attack.mitre.org/techniques/T1554"
  - source_name: "Google Cloud Mandiant UNC3886 2024"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/uncovering-unc3886-espionage-operations"
  - source_name: "Unit42 Banking Trojans Hooking 2022"
    url: "https://unit42.paloaltonetworks.com/banking-trojan-techniques/#post-125550-_rm3d6xxbk52n"
  - source_name: "ESET FontOnLake Analysis 2021"
    url: "https://web-assets.esetstatic.com/wls/2021/10/eset_fontonlake.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0039"
  - "DC0061"
tools: []
---

Adversaries may modify host software binaries to establish persistent access to systems. Software binaries/executables provide a wide range of system commands or services, programs, and libraries. Common software binaries are SSH clients, FTP clients, email clients, web browsers, and many other user or server applications.

Adversaries may establish persistence though modifications to host software binaries. For example, an adversary may replace or otherwise infect a legitimate application binary (or support files) with a backdoor. Since these binaries may be routinely executed by applications or the user, the adversary can leverage this for persistent access to the host. An adversary may also modify a software binary such as an SSH client in order to persistently collect credentials during logins (i.e., [[kb/mitre/techniques/T1556-modify-authentication-process|Modify Authentication Process]]).([Google Cloud Mandiant UNC3886 2024](https://cloud.google.com/blog/topics/threat-intelligence/uncovering-unc3886-espionage-operations))

An adversary may also modify an existing binary by patching in malicious functionality (e.g., IAT Hooking/Entry point patching)([Unit42 Banking Trojans Hooking 2022](https://unit42.paloaltonetworks.com/banking-trojan-techniques/#post-125550-_rm3d6xxbk52n)) prior to the binary’s legitimate execution. For example, an adversary may modify the entry point of a binary to point to malicious code patched in by the adversary before resuming normal execution flow.([ESET FontOnLake Analysis 2021](https://web-assets.esetstatic.com/wls/2021/10/eset_fontonlake.pdf))

After modifying a binary, an adversary may attempt to impair defenses by preventing it from updating (e.g., via the `yum-versionlock` command or `versionlock.list` file in Linux systems that use the yum package manager).([Google Cloud Mandiant UNC3886 2024](https://cloud.google.com/blog/topics/threat-intelligence/uncovering-unc3886-espionage-operations))

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1554-compromise-host-software-binary|T1554 Compromise Host Software Binary]]

- [[ws/mitre/techniques/T1554-compromise-host-software-binary-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0336 Detect Compromise of Host Software Binaries](https://attack.mitre.org/detectionstrategies/DET0336)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]

## References

- [Google Cloud Mandiant UNC3886 2024](https://cloud.google.com/blog/topics/threat-intelligence/uncovering-unc3886-espionage-operations)
- [Unit42 Banking Trojans Hooking 2022](https://unit42.paloaltonetworks.com/banking-trojan-techniques/#post-125550-_rm3d6xxbk52n)
- [ESET FontOnLake Analysis 2021](https://web-assets.esetstatic.com/wls/2021/10/eset_fontonlake.pdf)
