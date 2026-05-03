---
title: "Non-Application Layer Protocol"
mitre_id: "T1095"
type: "technique"
stix_id: "attack-pattern--c21d5a77-d422-4a69-acd7-2c53c1faa34b"
created: "2017-05-31T21:31:10.728Z"
modified: "2025-10-24T17:49:20.136Z"
version: "2.4"
domains:
  - "enterprise-attack"
contributors:
  - "Ryan Becwar"
  - "Duane Michael"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1095"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1095"
    url: "https://attack.mitre.org/techniques/T1095"
  - source_name: "Google Cloud Threat Intelligence VMWare ESXi Zero-Day 2023"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/vmware-esxi-zero-day-bypass/"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
  - source_name: "Cisco Synful Knock Evolution"
    url: "https://blogs.cisco.com/security/evolution-of-attacks-on-cisco-ios-devices"
  - source_name: "Microsoft ICMP"
    url: "http://support.microsoft.com/KB/170292"
  - source_name: "Cisco Blog Legacy Device Attacks"
    url: "https://community.cisco.com/t5/security-blogs/attackers-continue-to-target-legacy-devices/ba-p/4169954"
  - source_name: "Wikipedia OSI"
    url: "http://en.wikipedia.org/wiki/List_of_network_protocols_%28OSI_model%29"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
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
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools:
  - "S1063"
  - "S1144"
  - "S0699"
  - "S0262"
---

Adversaries may use an OSI non-application layer protocol for communication between host and C2 server or among infected hosts within a network. The list of possible protocols is extensive.([Wikipedia OSI](http://en.wikipedia.org/wiki/List_of_network_protocols_%28OSI_model%29)) Specific examples include use of network layer protocols, such as the Internet Control Message Protocol (ICMP), transport layer protocols, such as the User Datagram Protocol (UDP), session layer protocols, such as Socket Secure (SOCKS), as well as redirected/tunneled protocols, such as Serial over LAN (SOL).

ICMP communication between hosts is one example.([Cisco Synful Knock Evolution](https://blogs.cisco.com/security/evolution-of-attacks-on-cisco-ios-devices)) Because ICMP is part of the Internet Protocol Suite, it is required to be implemented by all IP-compatible hosts.([Microsoft ICMP](http://support.microsoft.com/KB/170292)) However, it is not as commonly monitored as other Internet Protocols such as TCP or UDP and may be used by adversaries to hide communications.

In ESXi environments, adversaries may leverage the Virtual Machine Communication Interface (VMCI) for communication between guest virtual machines and the ESXi host. This traffic is similar to client-server communications on traditional network sockets but is localized to the physical machine running the ESXi host, meaning it does not traverse external networks (routers, switches). This results in communications that are invisible to external monitoring and standard networking tools like tcpdump, netstat, nmap, and Wireshark. By adding a VMCI backdoor to a compromised ESXi host, adversaries may persistently regain access from any guest VM to the compromised ESXi host’s backdoor, regardless of network segmentation or firewall rules in place.([Google Cloud Threat Intelligence VMWare ESXi Zero-Day 2023](https://cloud.google.com/blog/topics/threat-intelligence/vmware-esxi-zero-day-bypass/))

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1095-non-application-layer-protocol|T1095 Non-Application Layer Protocol]]

- [[ws/mitre/techniques/T1095-non-application-layer-protocol-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/frp_s1144|FRP (S1144)]]
- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]

## Detection

- [DET0457 Detection of Non-Application Layer Protocols for C2](https://attack.mitre.org/detectionstrategies/DET0457)

## Data Components

- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Google Cloud Threat Intelligence VMWare ESXi Zero-Day 2023](https://cloud.google.com/blog/topics/threat-intelligence/vmware-esxi-zero-day-bypass/)
- [Cisco Synful Knock Evolution](https://blogs.cisco.com/security/evolution-of-attacks-on-cisco-ios-devices)
- [Microsoft ICMP](http://support.microsoft.com/KB/170292)
- [Wikipedia OSI](http://en.wikipedia.org/wiki/List_of_network_protocols_%28OSI_model%29)
