---
title: "Server Software Component"
mitre_id: "T1505"
type: "technique"
stix_id: "attack-pattern--d456de47-a16f-4e46-8980-e67478a12dcb"
created: "2019-06-28T17:52:07.296Z"
modified: "2025-10-24T17:49:27.065Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1505"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1505"
    url: "https://attack.mitre.org/techniques/T1505"
  - source_name: "volexity_0day_sophos_FW"
    url: "https://www.volexity.com/blog/2022/06/15/driftingcloud-zero-day-sophos-firewall-exploitation-and-an-insidious-breach/"
  - source_name: "US-CERT Alert TA15-314A Web Shells"
    url: "https://www.us-cert.gov/ncas/alerts/TA15-314A"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
platforms:
  - "Windows"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "ESXi"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0001"
  - "DC0032"
  - "DC0038"
  - "DC0064"
  - "DC0078"
  - "DC0085"
tools: []
---

Adversaries may abuse legitimate extensible development features of servers to establish persistent access to systems. Enterprise server applications may include features that allow developers to write and install software or scripts to extend the functionality of the main application. Adversaries may install malicious components to extend and abuse server applications.([volexity_0day_sophos_FW](https://www.volexity.com/blog/2022/06/15/driftingcloud-zero-day-sophos-firewall-exploitation-and-an-insidious-breach/))

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1505-server-software-component|T1505 Server Software Component]]

- [[ws/mitre/techniques/T1505-server-software-component-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0547 Detection Strategy for T1505 - Server Software Component](https://attack.mitre.org/detectionstrategies/DET0547)

## Data Components

- [[kb/mitre/data-components/DC0001-scheduled-job-creation|DC0001 Scheduled Job Creation]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [volexity_0day_sophos_FW](https://www.volexity.com/blog/2022/06/15/driftingcloud-zero-day-sophos-firewall-exploitation-and-an-insidious-breach/)
