---
title: "Active Scanning"
mitre_id: "T1595"
type: "technique"
stix_id: "attack-pattern--67073dde-d720-45ae-83da-b12d5e73ca3b"
created: "2020-10-02T16:53:16.526Z"
modified: "2025-10-24T17:48:53.018Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1595"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1595"
    url: "https://attack.mitre.org/techniques/T1595"
  - source_name: "Botnet Scan"
    url: "https://www.caida.org/publications/papers/2012/analysis_slash_zero/analysis_slash_zero.pdf"
  - source_name: "OWASP Fingerprinting"
    url: "https://wiki.owasp.org/index.php/OAT-004_Fingerprinting"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/reconnaissance"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0043"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0078"
  - "DC0085"
tools: []
---

Adversaries may execute active reconnaissance scans to gather information that can be used during targeting. Active scans are those where the adversary probes victim infrastructure via network traffic, as opposed to other forms of reconnaissance that do not involve direct interaction.

Adversaries may perform different forms of active scanning depending on what information they seek to gather. These scans can also be performed in various ways, including using native features of network protocols such as ICMP.([Botnet Scan](https://www.caida.org/publications/papers/2012/analysis_slash_zero/analysis_slash_zero.pdf))([OWASP Fingerprinting](https://wiki.owasp.org/index.php/OAT-004_Fingerprinting)) Information from these scans may reveal opportunities for other forms of reconnaissance (ex: [[kb/mitre/techniques/T1593-search-open-websites-domains|Search Open Websites/Domains]] or [[kb/mitre/techniques/T1596-search-open-technical-databases|Search Open Technical Databases]]), establishing operational resources (ex: [[kb/mitre/techniques/T1587-develop-capabilities|Develop Capabilities]] or [[kb/mitre/techniques/T1588-obtain-capabilities|Obtain Capabilities]]), and/or initial access (ex: [[kb/mitre/techniques/T1133-external-remote-services|External Remote Services]] or [[kb/mitre/techniques/T1190-exploit-public-facing-application|Exploit Public-Facing Application]]).

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1595-active-scanning|T1595 Active Scanning]]

- [[ws/mitre/techniques/T1595-active-scanning-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0830 Detection of Active Scanning](https://attack.mitre.org/detectionstrategies/DET0830)

## Data Components

- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Botnet Scan](https://www.caida.org/publications/papers/2012/analysis_slash_zero/analysis_slash_zero.pdf)
- [OWASP Fingerprinting](https://wiki.owasp.org/index.php/OAT-004_Fingerprinting)
