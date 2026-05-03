---
title: "System Service Discovery"
mitre_id: "T1007"
type: "technique"
stix_id: "attack-pattern--322bad5a-1c49-4d23-ab79-76d641794afa"
created: "2017-05-31T21:30:21.315Z"
modified: "2025-10-24T17:48:36.812Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors:
  - "Harshal Tupsamudre, Qualys"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1007"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1007"
    url: "https://attack.mitre.org/techniques/T1007"
  - source_name: "Aquasec Kinsing 2020"
    url: "https://www.aquasec.com/blog/threat-alert-kinsing-malware-container-vulnerability/"
  - source_name: "Elastic Security Labs GOSAR 2024"
    url: "https://www.elastic.co/security-labs/under-the-sadbridge-with-gosar"
  - source_name: "SentinelLabs macOS Malware 2021"
    url: "https://www.sentinelone.com/labs/20-common-tools-techniques-used-by-macos-threat-actors-malware/"
  - source_name: "Splunk Linux Gormir 2024"
    url: "https://www.splunk.com/en_us/blog/security/breaking-down-linux-gomir-understanding-this-backdoors-ttps.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0064"
tools:
  - "S0039"
  - "S0378"
  - "S0692"
  - "S0057"
---

Adversaries may try to gather information about registered local system services. Adversaries may obtain information about services using tools as well as OS utility commands such as `sc query`, `tasklist /svc`, `systemctl --type=service`, and `net start`. Adversaries may also gather information about schedule tasks via commands such as `schtasks` on Windows or `crontab -l` on Linux and macOS.([Elastic Security Labs GOSAR 2024](https://www.elastic.co/security-labs/under-the-sadbridge-with-gosar))([SentinelLabs macOS Malware 2021](https://www.sentinelone.com/labs/20-common-tools-techniques-used-by-macos-threat-actors-malware/))([Splunk Linux Gormir 2024](https://www.splunk.com/en_us/blog/security/breaking-down-linux-gomir-understanding-this-backdoors-ttps.html))([Aquasec Kinsing 2020](https://www.aquasec.com/blog/threat-alert-kinsing-malware-container-vulnerability/))

Adversaries may use the information from [[kb/mitre/techniques/T1007-system-service-discovery|System Service Discovery]] during automated discovery to shape follow-on behaviors, including whether or not the adversary fully infects the target and/or attempts specific actions.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1007-system-service-discovery|T1007 System Service Discovery]]

- [[ws/mitre/techniques/T1007-system-service-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/tasklist_s0057|Tasklist (S0057)]]

## Detection

- [DET0483 Detection of System Service Discovery Commands Across OS Platforms](https://attack.mitre.org/detectionstrategies/DET0483)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Aquasec Kinsing 2020](https://www.aquasec.com/blog/threat-alert-kinsing-malware-container-vulnerability/)
- [Elastic Security Labs GOSAR 2024](https://www.elastic.co/security-labs/under-the-sadbridge-with-gosar)
- [SentinelLabs macOS Malware 2021](https://www.sentinelone.com/labs/20-common-tools-techniques-used-by-macos-threat-actors-malware/)
- [Splunk Linux Gormir 2024](https://www.splunk.com/en_us/blog/security/breaking-down-linux-gomir-understanding-this-backdoors-ttps.html)
