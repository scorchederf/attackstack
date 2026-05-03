---
title: "Network Connection Creation"
mitre_id: "DC0082"
type: "data-component"
stix_id: "x-mitre-data-component--181a9f8c-c780-4f1f-91a8-edb770e904ba"
created: "2021-10-20T15:05:19.274Z"
modified: "2026-04-23T18:37:33.992Z"
version: "2.1"
domains:
  - "ics-attack"
  - "mobile-attack"
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0082"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0082"
    url: "https://attack.mitre.org/datacomponents/DC0082"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

The initial establishment of a network session, where a system or process initiates a connection to a local or remote endpoint. This typically involves capturing socket information (source/destination IP, ports, protocol) and tracking session metadata. Monitoring these events helps detect lateral movement, exfiltration, and command-and-control (C2) activities.

*Data Collection Measures:*

- Windows:
    - Event ID 5156 – Filtering Platform Connection - Logs network connections permitted by Windows Filtering Platform (WFP).
    - Sysmon Event ID 3 – Network Connection Initiated - Captures process, source/destination IP, ports, and parent process.
- Linux/macOS:
    - Netfilter (iptables), nftables logs - Tracks incoming and outgoing network connections.
    - AuditD (`connect` syscall) - Logs TCP, UDP, and ICMP connections.
    - Zeek (`conn.log`) - Captures protocol, duration, and bytes transferred.
- Cloud & Network Infrastructure:
    - AWS VPC Flow Logs / Azure NSG Flow Logs - Logs IP traffic at the network level in cloud environments.
    - Zeek (conn.log) or Suricata (network events) - Captures packet metadata for detection and correlation.
- Endpoint Detection & Response (EDR):
    - Detect anomalous network activity such as new C2 connections or data exfiltration attempts.

- [[ws/mitre/data-components/DC0082-network-connection-creation-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
