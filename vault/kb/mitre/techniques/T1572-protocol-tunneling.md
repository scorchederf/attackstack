---
title: "Protocol Tunneling"
mitre_id: "T1572"
type: "technique"
stix_id: "attack-pattern--4fe28b27-b13c-453e-a386-c2ef362a573b"
created: "2020-03-15T16:03:39.082Z"
modified: "2025-10-24T17:48:45.888Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1572"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1572"
    url: "https://attack.mitre.org/techniques/T1572"
  - source_name: "Sygnia Abyss Locker 2025"
    url: "https://www.sygnia.co/blog/abyss-locker-ransomware-attack-analysis/"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
  - source_name: "BleepingComp Godlua JUL19"
    url: "https://www.bleepingcomputer.com/news/security/new-godlua-malware-evades-traffic-monitoring-via-dns-over-https/"
  - source_name: "SSH Tunneling"
    url: "https://www.ssh.com/ssh/tunneling"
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
  - "S1063"
  - "S1144"
  - "S0699"
  - "S0508"
---

Adversaries may tunnel network communications to and from a victim system within a separate protocol to avoid detection/network filtering and/or enable access to otherwise unreachable systems. Tunneling involves explicitly encapsulating a protocol within another. This behavior may conceal malicious traffic by blending in with existing traffic and/or provide an outer layer of encryption (similar to a VPN). Tunneling could also enable routing of network packets that would otherwise not reach their intended destination, such as SMB, RDP, or other traffic that would be filtered by network appliances or not routed over the Internet. 

There are various means to encapsulate a protocol within another protocol. For example, adversaries may perform SSH tunneling (also known as SSH port forwarding), which involves forwarding arbitrary data over an encrypted SSH tunnel.([SSH Tunneling](https://www.ssh.com/ssh/tunneling))([Sygnia Abyss Locker 2025](https://www.sygnia.co/blog/abyss-locker-ransomware-attack-analysis/)) 

[[kb/mitre/techniques/T1572-protocol-tunneling|Protocol Tunneling]] may also be abused by adversaries during [[kb/mitre/techniques/T1568-dynamic-resolution|Dynamic Resolution]]. Known as DNS over HTTPS (DoH), queries to resolve C2 infrastructure may be encapsulated within encrypted HTTPS packets.([BleepingComp Godlua JUL19](https://www.bleepingcomputer.com/news/security/new-godlua-malware-evades-traffic-monitoring-via-dns-over-https/)) 

Adversaries may also leverage [[kb/mitre/techniques/T1572-protocol-tunneling|Protocol Tunneling]] in conjunction with [[kb/mitre/techniques/T1090-proxy|Proxy]] and/or [[kb/mitre/techniques/T1001.003-protocol-or-service-impersonation|Protocol or Service Impersonation]] to further conceal C2 communications and infrastructure. 

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1572-protocol-tunneling|T1572 Protocol Tunneling]]

- [[ws/mitre/techniques/T1572-protocol-tunneling-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/frp_s1144|FRP (S1144)]]
- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]
- [[kb/mitre/tools/ngrok_s0508|ngrok (S0508)]]

## Detection

- [DET0538 Detection Strategy for Protocol Tunneling accross OS platforms.](https://attack.mitre.org/detectionstrategies/DET0538)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Sygnia Abyss Locker 2025](https://www.sygnia.co/blog/abyss-locker-ransomware-attack-analysis/)
- [BleepingComp Godlua JUL19](https://www.bleepingcomputer.com/news/security/new-godlua-malware-evades-traffic-monitoring-via-dns-over-https/)
- [SSH Tunneling](https://www.ssh.com/ssh/tunneling)
