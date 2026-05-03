---
title: "Proxy"
mitre_id: "T1090"
type: "technique"
stix_id: "attack-pattern--731f4f55-b6d0-41d1-a7a9-072a66389aea"
created: "2017-05-31T21:31:08.479Z"
modified: "2025-10-24T17:48:57.330Z"
version: "3.2"
domains:
  - "enterprise-attack"
contributors:
  - "Jon Sheedy"
  - "Heather Linn"
  - "Walker Johnson"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1090"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1090"
    url: "https://attack.mitre.org/techniques/T1090"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
  - source_name: "Trend Micro APT Attack Tools"
    url: "http://blog.trendmicro.com/trendlabs-security-intelligence/in-depth-look-apt-attack-tools-of-the-trade/"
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
  - "DC0032"
  - "DC0051"
  - "DC0064"
  - "DC0078"
  - "DC0082"
tools:
  - "S1087"
  - "S9003"
  - "S1144"
  - "S0040"
  - "S0175"
  - "S0699"
  - "S0108"
  - "S0508"
  - "S0378"
  - "S0262"
  - "S0332"
  - "S0633"
  - "S0183"
---

Adversaries may use a connection proxy to direct network traffic between systems or act as an intermediary for network communications to a command and control server to avoid direct connections to their infrastructure. Many tools exist that enable traffic redirection through proxies or port redirection, including [[kb/mitre/tools/htran_s0040|HTRAN]], ZXProxy, and ZXPortMap. ([Trend Micro APT Attack Tools](http://blog.trendmicro.com/trendlabs-security-intelligence/in-depth-look-apt-attack-tools-of-the-trade/)) Adversaries use these types of proxies to manage command and control communications, reduce the number of simultaneous outbound network connections, provide resiliency in the face of connection loss, or to ride over existing trusted communications paths between victims to avoid suspicion. Adversaries may chain together multiple proxies to further disguise the source of malicious traffic.

Adversaries can also take advantage of routing schemes in Content Delivery Networks (CDNs) to proxy command and control traffic.

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1090-proxy|T1090 Proxy]]

- [[ws/mitre/techniques/T1090-proxy-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]
- [[kb/mitre/tools/frp_s1144|FRP (S1144)]]
- [[kb/mitre/tools/htran_s0040|HTRAN (S0040)]]
- [[kb/mitre/tools/meek_s0175|meek (S0175)]]
- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]
- [[kb/mitre/tools/netsh_s0108|netsh (S0108)]]
- [[kb/mitre/tools/ngrok_s0508|ngrok (S0508)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]
- [[kb/mitre/tools/tor_s0183|Tor (S0183)]]

## Detection

- [DET0445 Detection of Proxy Infrastructure Setup and Traffic Bridging](https://attack.mitre.org/detectionstrategies/DET0445)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0051-firewall-rule-modification|DC0051 Firewall Rule Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [Trend Micro APT Attack Tools](http://blog.trendmicro.com/trendlabs-security-intelligence/in-depth-look-apt-attack-tools-of-the-trade/)
