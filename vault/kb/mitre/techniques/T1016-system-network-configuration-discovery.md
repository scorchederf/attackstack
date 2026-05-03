---
title: "System Network Configuration Discovery"
mitre_id: "T1016"
type: "technique"
stix_id: "attack-pattern--707399d6-ab3e-4963-9315-d9d3818cd6a0"
created: "2017-05-31T21:30:27.342Z"
modified: "2025-10-24T17:48:56.618Z"
version: "1.7"
domains:
  - "enterprise-attack"
contributors:
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1016"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1016"
    url: "https://attack.mitre.org/techniques/T1016"
  - source_name: "Mandiant APT41 Global Intrusion"
    url: "https://www.mandiant.com/resources/apt41-initiates-global-intrusion-campaign-using-multiple-exploits"
  - source_name: "Trellix Rnasomhouse 2024"
    url: "https://www.trellix.com/en-au/blogs/research/ransomhouse-am-see/"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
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
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0064"
tools:
  - "S0552"
  - "S0099"
  - "S1087"
  - "S0488"
  - "S0363"
  - "S9003"
  - "S0101"
  - "S0100"
  - "S0250"
  - "S0590"
  - "S0102"
  - "S0359"
  - "S1050"
  - "S0378"
  - "S0192"
  - "S0262"
  - "S0103"
  - "S0445"
  - "S0633"
---

Adversaries may look for details about the network configuration and settings, such as IP and/or MAC addresses, of systems they access or through information discovery of remote systems. Several operating system administration utilities exist that can be used to gather this information. Examples include [[kb/mitre/tools/arp_s0099|Arp]], [[kb/mitre/tools/ipconfig_s0100|ipconfig]]/[[kb/mitre/tools/ifconfig_s0101|ifconfig]], [[kb/mitre/tools/nbtstat_s0102|nbtstat]], and [[kb/mitre/tools/route_s0103|route]].

Adversaries may also leverage a [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] on network devices to gather information about configurations and settings, such as IP addresses of configured interfaces and static/dynamic routes (e.g. `show ip route`, `show ip interface`).([US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A))([Mandiant APT41 Global Intrusion](https://www.mandiant.com/resources/apt41-initiates-global-intrusion-campaign-using-multiple-exploits)) On ESXi, adversaries may leverage esxcli to gather network configuration information. For example, the command `esxcli network nic list` will retrieve the MAC address, while `esxcli network ip interface ipv4 get` will retrieve the local IPv4 address.([Trellix Rnasomhouse 2024](https://www.trellix.com/en-au/blogs/research/ransomhouse-am-see/))

Adversaries may use the information from [[kb/mitre/techniques/T1016-system-network-configuration-discovery|System Network Configuration Discovery]] during automated discovery to shape follow-on behaviors, including determining certain access within the target network and what actions to do next. 

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]

- [[ws/mitre/techniques/T1016-system-network-configuration-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/adfind_s0552|AdFind (S0552)]]
- [[kb/mitre/tools/arp_s0099|Arp (S0099)]]
- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]
- [[kb/mitre/tools/ifconfig_s0101|ifconfig (S0101)]]
- [[kb/mitre/tools/ipconfig_s0100|ipconfig (S0100)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/nbtscan_s0590|NBTscan (S0590)]]
- [[kb/mitre/tools/nbtstat_s0102|nbtstat (S0102)]]
- [[kb/mitre/tools/nltest_s0359|Nltest (S0359)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/route_s0103|route (S0103)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

- [DET0195 Behavioral Detection of System Network Configuration Discovery](https://attack.mitre.org/detectionstrategies/DET0195)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Mandiant APT41 Global Intrusion](https://www.mandiant.com/resources/apt41-initiates-global-intrusion-campaign-using-multiple-exploits)
- [Trellix Rnasomhouse 2024](https://www.trellix.com/en-au/blogs/research/ransomhouse-am-see/)
- [US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)
