---
title: "Exfiltration"
mitre_id: "TA0010"
type: "tactic"
stix_id: "x-mitre-tactic--9a4e74ab-5008-408c-84bf-a10dfbc53462"
created: "2018-10-17T00:14:20.652Z"
modified: "2025-04-25T14:45:34.933Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0010"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0010"
    url: "https://attack.mitre.org/tactics/TA0010"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/exfiltration"
shortname: "exfiltration"
technique_count: 19
techniques:
  - "T1011"
  - "T1011.001"
  - "T1020"
  - "T1020.001"
  - "T1029"
  - "T1030"
  - "T1041"
  - "T1048"
  - "T1048.001"
  - "T1048.002"
  - "T1048.003"
  - "T1052"
  - "T1052.001"
  - "T1537"
  - "T1567"
  - "T1567.001"
  - "T1567.002"
  - "T1567.003"
  - "T1567.004"
---

The adversary is trying to steal data.

Exfiltration consists of techniques that adversaries may use to steal data from your network. Once they’ve collected data, adversaries often package it to avoid detection while removing it. This can include compression and encryption. Techniques for getting data out of a target network typically include transferring it over their command and control channel or an alternate channel and may also include putting size limits on the transmission.

- [[ws/mitre/tactics/TA0010-exfiltration-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1011-exfiltration-over-other-network-medium|T1011 Exfiltration Over Other Network Medium]]
  - [[kb/mitre/techniques/T1011.001-exfiltration-over-bluetooth|T1011.001 Exfiltration Over Bluetooth]]
- [[kb/mitre/techniques/T1020-automated-exfiltration|T1020 Automated Exfiltration]]
  - [[kb/mitre/techniques/T1020.001-traffic-duplication|T1020.001 Traffic Duplication]]
- [[kb/mitre/techniques/T1029-scheduled-transfer|T1029 Scheduled Transfer]]
- [[kb/mitre/techniques/T1030-data-transfer-size-limits|T1030 Data Transfer Size Limits]]
- [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|T1041 Exfiltration Over C2 Channel]]
- [[kb/mitre/techniques/T1048-exfiltration-over-alternative-protocol|T1048 Exfiltration Over Alternative Protocol]]
  - [[kb/mitre/techniques/T1048.001-exfiltration-over-symmetric-encrypted-non-c2-protocol|T1048.001 Exfiltration Over Symmetric Encrypted Non-C2 Protocol]]
  - [[kb/mitre/techniques/T1048.002-exfiltration-over-asymmetric-encrypted-non-c2-protocol|T1048.002 Exfiltration Over Asymmetric Encrypted Non-C2 Protocol]]
  - [[kb/mitre/techniques/T1048.003-exfiltration-over-unencrypted-non-c2-protocol|T1048.003 Exfiltration Over Unencrypted Non-C2 Protocol]]
- [[kb/mitre/techniques/T1052-exfiltration-over-physical-medium|T1052 Exfiltration Over Physical Medium]]
  - [[kb/mitre/techniques/T1052.001-exfiltration-over-usb|T1052.001 Exfiltration over USB]]
- [[kb/mitre/techniques/T1537-transfer-data-to-cloud-account|T1537 Transfer Data to Cloud Account]]
- [[kb/mitre/techniques/T1567-exfiltration-over-web-service|T1567 Exfiltration Over Web Service]]
  - [[kb/mitre/techniques/T1567.001-exfiltration-to-code-repository|T1567.001 Exfiltration to Code Repository]]
  - [[kb/mitre/techniques/T1567.002-exfiltration-to-cloud-storage|T1567.002 Exfiltration to Cloud Storage]]
  - [[kb/mitre/techniques/T1567.003-exfiltration-to-text-storage-sites|T1567.003 Exfiltration to Text Storage Sites]]
  - [[kb/mitre/techniques/T1567.004-exfiltration-over-webhook|T1567.004 Exfiltration Over Webhook]]

## References

None.
