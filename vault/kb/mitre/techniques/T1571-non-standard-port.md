---
title: "Non-Standard Port"
mitre_id: "T1571"
type: "technique"
stix_id: "attack-pattern--b18eae87-b469-4e14-b454-b171b416bc18"
created: "2020-03-14T18:18:32.443Z"
modified: "2025-10-24T17:49:14.187Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1571"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1571"
    url: "https://attack.mitre.org/techniques/T1571"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
  - source_name: "Symantec Elfin Mar 2019"
    url: "https://www.symantec.com/blogs/threat-intelligence/elfin-apt33-espionage"
  - source_name: "change_rdp_port_conti"
    url: "https://x.com/TheDFIRReport/status/1498657772254240768"
  - source_name: "Fortinet Agent Tesla April 2018"
    url: "https://www.fortinet.com/blog/threat-research/analysis-of-new-agent-tesla-spyware-variant.html"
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
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0038"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools:
  - "S1155"
  - "S0262"
---

Adversaries may communicate using a protocol and port pairing that are typically not associated. For example, HTTPS over port 8088([Symantec Elfin Mar 2019](https://www.symantec.com/blogs/threat-intelligence/elfin-apt33-espionage)) or port 587([Fortinet Agent Tesla April 2018](https://www.fortinet.com/blog/threat-research/analysis-of-new-agent-tesla-spyware-variant.html)) as opposed to the traditional port 443. Adversaries may make changes to the standard port used by a protocol to bypass filtering or muddle analysis/parsing of network data.

Adversaries may also make changes to victim systems to abuse non-standard ports. For example, Registry keys and other configuration settings can be used to modify protocol and port pairings.([change_rdp_port_conti](https://x.com/TheDFIRReport/status/1498657772254240768))

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1571-non-standard-port|T1571 Non-Standard Port]]

- [[ws/mitre/techniques/T1571-non-standard-port-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/covenant_s1155|Covenant (S1155)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]

## Detection

- [DET0227 Detection Strategy for Non-Standard Ports](https://attack.mitre.org/detectionstrategies/DET0227)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Symantec Elfin Mar 2019](https://www.symantec.com/blogs/threat-intelligence/elfin-apt33-espionage)
- [change_rdp_port_conti](https://x.com/TheDFIRReport/status/1498657772254240768)
- [Fortinet Agent Tesla April 2018](https://www.fortinet.com/blog/threat-research/analysis-of-new-agent-tesla-spyware-variant.html)
