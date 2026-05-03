---
title: "Data from Configuration Repository"
mitre_id: "T1602"
type: "technique"
stix_id: "attack-pattern--0ad7bc5c-235a-4048-944b-3b286676cb74"
created: "2020-10-19T23:46:13.931Z"
modified: "2025-10-24T17:48:22.396Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1602"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1602"
    url: "https://attack.mitre.org/techniques/T1602"
  - source_name: "Cisco Advisory SNMP v3 Authentication Vulnerabilities"
    url: "https://tools.cisco.com/security/center/content/CiscoAppliedMitigationBulletin/cisco-amb-20080610-SNMPv3"
  - source_name: "US-CERT TA17-156A SNMP Abuse 2017"
    url: "https://us-cert.cisa.gov/ncas/alerts/TA17-156A"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/network-devices"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "Network Devices"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0082"
  - "DC0085"
tools: []
---

Adversaries may collect data related to managed devices from configuration repositories. Configuration repositories are used by management systems in order to configure, manage, and control data on remote systems. Configuration repositories may also facilitate remote access and administration of devices.

Adversaries may target these repositories in order to collect large quantities of sensitive system administration data. Data from configuration repositories may be exposed by various protocols and software and can store a wide variety of data, much of which may align with adversary Discovery objectives.([US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A))([US-CERT TA17-156A SNMP Abuse 2017](https://us-cert.cisa.gov/ncas/alerts/TA17-156A))

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1602-data-from-configuration-repository|T1602 Data from Configuration Repository]]

- [[ws/mitre/techniques/T1602-data-from-configuration-repository-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0592 Detection Strategy for Data from Configuration Repository on Network Devices](https://attack.mitre.org/detectionstrategies/DET0592)

## Data Components

- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [US-CERT TA17-156A SNMP Abuse 2017](https://us-cert.cisa.gov/ncas/alerts/TA17-156A)
- [US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)
