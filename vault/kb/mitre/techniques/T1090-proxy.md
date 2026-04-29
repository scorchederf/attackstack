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
data_sources: []
data_components: []
tools:
  - "S1144"
  - "S0040"
  - "S0108"
  - "S0508"
  - "S0378"
  - "S0262"
  - "S0332"
---

Adversaries may use a connection proxy to direct network traffic between systems or act as an intermediary for network communications to a command and control server to avoid direct connections to their infrastructure. Many tools exist that enable traffic redirection through proxies or port redirection, including [HTRAN](https://attack.mitre.org/software/S0040), ZXProxy, and ZXPortMap. (Citation: Trend Micro APT Attack Tools) Adversaries use these types of proxies to manage command and control communications, reduce the number of simultaneous outbound network connections, provide resiliency in the face of connection loss, or to ride over existing trusted communications paths between victims to avoid suspicion. Adversaries may chain together multiple proxies to further disguise the source of malicious traffic.

Adversaries can also take advantage of routing schemes in Content Delivery Networks (CDNs) to proxy command and control traffic.

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1090-proxy|T1090 Proxy]]

- [[ws/mitre/techniques/T1090-proxy-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/frp_s1144|FRP (S1144)]]
- [[kb/mitre/tools/htran_s0040|HTRAN (S0040)]]
- [[kb/mitre/tools/netsh_s0108|netsh (S0108)]]
- [[kb/mitre/tools/ngrok_s0508|ngrok (S0508)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1090](https://attack.mitre.org/techniques/T1090)
- [University of Birmingham C2](https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf)
- [Trend Micro APT Attack Tools](http://blog.trendmicro.com/trendlabs-security-intelligence/in-depth-look-apt-attack-tools-of-the-trade/)
