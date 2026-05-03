---
title: "Network Service Discovery"
mitre_id: "T1046"
type: "technique"
stix_id: "attack-pattern--e3a12395-188d-4051-9a16-ea8e14d07b88"
created: "2017-05-31T21:30:43.915Z"
modified: "2025-10-24T17:49:31.494Z"
version: "3.2"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
  - "Aaron Sullivan aka ZerkerEOD"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1046"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1046"
    url: "https://attack.mitre.org/techniques/T1046"
  - source_name: "apple doco bonjour description"
    url: "https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/NetServices/Introduction.html"
  - source_name: "CISA AR21-126A FIVEHANDS May 2021"
    url: "https://us-cert.cisa.gov/ncas/analysis-reports/ar21-126a"
  - source_name: "macOS APT Activity Bradley"
    url: "https://themittenmac.com/what-does-apt-activity-look-like-on-macos/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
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
  - "Containers"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools:
  - "S1063"
  - "S0363"
  - "S1144"
  - "S0250"
  - "S0590"
  - "S0683"
  - "S0378"
  - "S0192"
  - "S0692"
---

Adversaries may attempt to get a listing of services running on remote hosts and local network infrastructure devices, including those that may be vulnerable to remote software exploitation. Common methods to acquire this information include port, vulnerability, and/or wordlist scans using tools that are brought onto a system.([CISA AR21-126A FIVEHANDS May 2021](https://us-cert.cisa.gov/ncas/analysis-reports/ar21-126a))   

Within cloud environments, adversaries may attempt to discover services running on other cloud hosts. Additionally, if the cloud environment is connected to a on-premises environment, adversaries may be able to identify services running on non-cloud systems as well.

Within macOS environments, adversaries may use the native Bonjour application to discover services running on other macOS hosts within a network. The Bonjour mDNSResponder daemon automatically registers and advertises a host’s registered services on the network. For example, adversaries can use a mDNS query (such as `dns-sd -B _ssh._tcp .`) to find other systems broadcasting the ssh service.([apple doco bonjour description](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/NetServices/Introduction.html))([macOS APT Activity Bradley](https://themittenmac.com/what-does-apt-activity-look-like-on-macos/))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]

- [[ws/mitre/techniques/T1046-network-service-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/frp_s1144|FRP (S1144)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/nbtscan_s0590|NBTscan (S0590)]]
- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0376 Behavioral Detection Strategy for Network Service Discovery Across Platforms](https://attack.mitre.org/detectionstrategies/DET0376)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [apple doco bonjour description](https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/NetServices/Introduction.html)
- [CISA AR21-126A FIVEHANDS May 2021](https://us-cert.cisa.gov/ncas/analysis-reports/ar21-126a)
- [macOS APT Activity Bradley](https://themittenmac.com/what-does-apt-activity-look-like-on-macos/)
