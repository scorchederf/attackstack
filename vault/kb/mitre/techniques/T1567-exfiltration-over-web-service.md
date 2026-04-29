---
title: "Exfiltration Over Web Service"
mitre_id: "T1567"
type: "technique"
stix_id: "attack-pattern--40597f16-0963-4249-bf4c-ac93b7fb9807"
created: "2020-03-09T12:51:45.570Z"
modified: "2025-10-24T17:48:42.061Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "William Cain"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1567"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/exfiltration"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0010"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Office Suite"
  - "SaaS"
  - "Windows"
data_sources: []
data_components: []
tools:
  - "S0508"
---

Adversaries may use an existing, legitimate external Web service to exfiltrate data rather than their primary command and control channel. Popular Web services acting as an exfiltration mechanism may give a significant amount of cover due to the likelihood that hosts within a network are already communicating with them prior to compromise. Firewall rules may also already exist to permit traffic to these services.

Web service providers also commonly use SSL/TLS encryption, giving adversaries an added level of protection.

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1567-exfiltration-over-web-service|T1567 Exfiltration Over Web Service]]

- [[ws/mitre/techniques/T1567-exfiltration-over-web-service-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/ngrok_s0508|ngrok (S0508)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1567](https://attack.mitre.org/techniques/T1567)
