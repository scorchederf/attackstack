---
title: "Search Threat Vendor Data"
mitre_id: "T1681"
type: "technique"
stix_id: "attack-pattern--63b24abc-5702-4745-b1e4-ac70b20a43f2"
created: "2025-09-26T15:42:30.468Z"
modified: "2025-10-24T17:48:51.996Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1681"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1681"
    url: "https://attack.mitre.org/techniques/T1681"
  - source_name: "Sentinel One Contagious Interview ClickFix September 2025"
    url: "https://www.sentinelone.com/labs/contagious-interview-threat-actors-scout-cyber-intel-platforms-reveal-plans-and-ops/"
  - source_name: "Google Cloud Threat Intelligence VMWare ESXi Zero-Day 2023"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/vmware-esxi-zero-day-bypass/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/reconnaissance"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0043"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components: []
tools: []
---

Threat actors may seek information/indicators from closed or open threat intelligence sources gathered about their own campaigns, as well as those conducted by other adversaries that may align with their target industries, capabilities/objectives, or other operational concerns. These reports may include descriptions of behavior, detailed breakdowns of attacks, atomic indicators such as malware hashes or IP addresses, timelines of a group’s activity, and more. Adversaries may change their behavior when planning their future operations. 

Adversaries have been observed replacing atomic indicators mentioned in blog posts in under a week.([Google Cloud Threat Intelligence VMWare ESXi Zero-Day 2023](https://cloud.google.com/blog/topics/threat-intelligence/vmware-esxi-zero-day-bypass/)) Adversaries have also been seen searching for their own domain names in threat vendor data and then taking them down, likely to avoid seizure or further investigation.([Sentinel One Contagious Interview ClickFix September 2025](https://www.sentinelone.com/labs/contagious-interview-threat-actors-scout-cyber-intel-platforms-reveal-plans-and-ops/))

This technique is distinct from [[kb/mitre/techniques/T1597.001-threat-intel-vendors|Threat Intel Vendors]] in that it describes threat actors performing reconnaissance on their own activity, not in search of victim information. 

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1681-search-threat-vendor-data|T1681 Search Threat Vendor Data]]

- [[ws/mitre/techniques/T1681-search-threat-vendor-data-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0866 Detection of Search Threat Vendor Data](https://attack.mitre.org/detectionstrategies/DET0866)



## References

- [Sentinel One Contagious Interview ClickFix September 2025](https://www.sentinelone.com/labs/contagious-interview-threat-actors-scout-cyber-intel-platforms-reveal-plans-and-ops/)
- [Google Cloud Threat Intelligence VMWare ESXi Zero-Day 2023](https://cloud.google.com/blog/topics/threat-intelligence/vmware-esxi-zero-day-bypass/)
