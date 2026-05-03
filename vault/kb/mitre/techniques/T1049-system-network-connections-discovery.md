---
title: "System Network Connections Discovery"
mitre_id: "T1049"
type: "technique"
stix_id: "attack-pattern--7e150503-88e7-4861-866b-ff1ac82c4475"
created: "2017-05-31T21:30:45.139Z"
modified: "2025-10-24T17:49:01.094Z"
version: "2.5"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1049"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1049"
    url: "https://attack.mitre.org/techniques/T1049"
  - source_name: "Amazon AWS VPC Guide"
    url: "https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html"
  - source_name: "Microsoft Azure Virtual Network Overview"
    url: "https://docs.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview"
  - source_name: "Google VPC Overview"
    url: "https://cloud.google.com/vpc/docs/vpc"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
  - source_name: "Sygnia ESXi Ransomware 2025"
    url: "https://www.sygnia.co/blog/esxi-ransomware-ssh-tunneling-defense-strategies/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0021"
  - "DC0032"
  - "DC0064"
  - "DC0085"
tools:
  - "S0488"
  - "S0363"
  - "S1144"
  - "S0102"
  - "S0039"
  - "S0104"
  - "S1091"
  - "S0378"
  - "S0192"
  - "S0445"
  - "S0633"
---

Adversaries may attempt to get a listing of network connections to or from the compromised system they are currently accessing or from remote systems by querying for information over the network. 

An adversary who gains access to a system that is part of a cloud-based environment may map out Virtual Private Clouds or Virtual Networks in order to determine what systems and services are connected. The actions performed are likely the same types of discovery techniques depending on the operating system, but the resulting information may include details about the networked cloud environment relevant to the adversary's goals. Cloud providers may have different ways in which their virtual networks operate.([Amazon AWS VPC Guide](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html))([Microsoft Azure Virtual Network Overview](https://docs.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview))([Google VPC Overview](https://cloud.google.com/vpc/docs/vpc)) Similarly, adversaries who gain access to network devices may also perform similar discovery activities to gather information about connected systems and services.

Utilities and commands that acquire this information include [[kb/mitre/tools/netstat_s0104|netstat]], "net use," and "net session" with [[kb/mitre/tools/net_s0039|Net]]. In Mac and Linux, [[kb/mitre/tools/netstat_s0104|netstat]] and `lsof` can be used to list current connections. `who -a` and `w` can be used to show which users are currently logged in, similar to "net session". Additionally, built-in features native to network devices and [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] may be used (e.g. `show ip sockets`, `show tcp brief`).([US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)) On ESXi servers, the command `esxi network ip connection list` can be used to list active network connections.([Sygnia ESXi Ransomware 2025](https://www.sygnia.co/blog/esxi-ransomware-ssh-tunneling-defense-strategies/))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]

- [[ws/mitre/techniques/T1049-system-network-connections-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/frp_s1144|FRP (S1144)]]
- [[kb/mitre/tools/nbtstat_s0102|nbtstat (S0102)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/netstat_s0104|netstat (S0104)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

- [DET0320 Detection of System Network Connections Discovery Across Platforms](https://attack.mitre.org/detectionstrategies/DET0320)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Amazon AWS VPC Guide](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html)
- [Microsoft Azure Virtual Network Overview](https://docs.microsoft.com/en-us/azure/virtual-network/virtual-networks-overview)
- [Google VPC Overview](https://cloud.google.com/vpc/docs/vpc)
- [US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)
- [Sygnia ESXi Ransomware 2025](https://www.sygnia.co/blog/esxi-ransomware-ssh-tunneling-defense-strategies/)
