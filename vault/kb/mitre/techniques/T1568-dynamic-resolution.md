---
title: "Dynamic Resolution"
mitre_id: "T1568"
type: "technique"
stix_id: "attack-pattern--7bd9c723-2f78-4309-82c5-47cad406572b"
created: "2020-03-10T17:28:11.747Z"
modified: "2025-10-24T17:49:00.128Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Chris Roffe"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1568"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/command-and-control"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0011"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
data_sources: []
data_components: []
tools:
  - "S1087"
  - "S0332"
---

Adversaries may dynamically establish connections to command and control infrastructure to evade common detections and remediations. This may be achieved by using malware that shares a common algorithm with the infrastructure the adversary uses to receive the malware's communications. These calculations can be used to dynamically adjust parameters such as the domain name, IP address, or port number the malware uses for command and control.

Adversaries may use dynamic resolution for the purpose of [Fallback Channels](https://attack.mitre.org/techniques/T1008). When contact is lost with the primary command and control server malware may employ dynamic resolution as a means to reestablishing command and control.(Citation: Talos CCleanup 2017)(Citation: FireEye POSHSPY April 2017)(Citation: ESET Sednit 2017 Activity)

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1568-dynamic-resolution|T1568 Dynamic Resolution]]

- [[ws/mitre/techniques/T1568-dynamic-resolution-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1568](https://attack.mitre.org/techniques/T1568)
- [Talos CCleanup 2017](http://blog.talosintelligence.com/2017/09/avast-distributes-malware.html)
- [FireEye POSHSPY April 2017](https://www.fireeye.com/blog/threat-research/2017/03/dissecting_one_ofap.html)
- [ESET Sednit 2017 Activity](https://www.welivesecurity.com/2017/12/21/sednit-update-fancy-bear-spent-year/)
- [Data Driven Security DGA](https://datadrivensecurity.info/blog/posts/2014/Oct/dga-part2/)
