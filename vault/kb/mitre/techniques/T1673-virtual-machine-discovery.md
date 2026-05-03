---
title: "Virtual Machine Discovery"
mitre_id: "T1673"
type: "technique"
stix_id: "attack-pattern--6bc7f9aa-b91f-4b23-84b8-5e756eba68eb"
created: "2025-03-27T15:32:17.400Z"
modified: "2025-04-15T21:24:32.155Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Janantha Marasinghe"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1673"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1673"
    url: "https://attack.mitre.org/techniques/T1673"
  - source_name: "TrendMicro Play"
    url: "https://www.trendmicro.com/en_us/research/24/g/new-play-ransomware-linux-variant-targets-esxi-shows-ties-with-p.html"
  - source_name: "Crowdstrike Hypervisor Jackpotting Pt 2 2021"
    url: "https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0064"
tools: []
---

An adversary may attempt to enumerate running virtual machines (VMs) after gaining access to a host or hypervisor. For example, adversaries may enumerate a list of VMs on an ESXi hypervisor using a [[kb/mitre/techniques/T1059.012-hypervisor-cli|Hypervisor CLI]] such as `esxcli` or `vim-cmd` (e.g. `esxcli vm process list or vim-cmd vmsvc/getallvms`).([Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/))([TrendMicro Play](https://www.trendmicro.com/en_us/research/24/g/new-play-ransomware-linux-variant-targets-esxi-shows-ties-with-p.html)) Adversaries may also directly leverage a graphical user interface, such as VMware vCenter, in order to view virtual machines on a host. 

Adversaries may use the information from [[kb/mitre/techniques/T1673-virtual-machine-discovery|Virtual Machine Discovery]] during discovery to shape follow-on behaviors. Subsequently discovered VMs may be leveraged for follow-on activities such as [[kb/mitre/techniques/T1489-service-stop|Service Stop]] or [[kb/mitre/techniques/T1486-data-encrypted-for-impact|Data Encrypted for Impact]].([Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1673-virtual-machine-discovery|T1673 Virtual Machine Discovery]]

- [[ws/mitre/techniques/T1673-virtual-machine-discovery-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0199 Detection Strategy for Virtual Machine Discovery](https://attack.mitre.org/detectionstrategies/DET0199)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [TrendMicro Play](https://www.trendmicro.com/en_us/research/24/g/new-play-ransomware-linux-variant-targets-esxi-shows-ties-with-p.html)
- [Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/)
