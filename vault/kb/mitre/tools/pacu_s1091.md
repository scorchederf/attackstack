---
title: "Pacu"
mitre_id: "S1091"
type: "tool"
stix_id: "tool--1b3b8f96-43b1-4460-8e02-1f53d7802fb9"
created: "2023-09-28T13:21:49.652Z"
modified: "2023-10-19T12:18:43.123Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Thanabodi Phrakhun, @naikordian"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1091"
external_references:
  - source_name: "mitre-attack"
    external_id: "S1091"
    url: "https://attack.mitre.org/software/S1091"
  - source_name: "GitHub Pacu"
    url: "https://github.com/RhinoSecurityLabs/pacu"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/iaas"
aliases:
  - "Pacu"
platforms:
  - "IaaS"
techniques:
  - "T1049"
  - "T1059.009"
  - "T1069.003"
  - "T1078.004"
  - "T1087.004"
  - "T1098.001"
  - "T1119"
  - "T1518.001"
  - "T1526"
  - "T1530"
  - "T1546"
  - "T1552"
  - "T1555.006"
  - "T1578.001"
  - "T1580"
  - "T1619"
  - "T1648"
  - "T1651"
  - "T1654"
  - "T1685.002"
  - "T1686.001"
---

Pacu is an open-source AWS exploitation framework. The tool is written in Python and publicly available on GitHub.([GitHub Pacu](https://github.com/RhinoSecurityLabs/pacu))

- [[ws/mitre/tools/pacu_s1091-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]
- [[kb/mitre/techniques/T1059.009-cloud-api|T1059.009 Cloud API]]
- [[kb/mitre/techniques/T1069.003-cloud-groups|T1069.003 Cloud Groups]]
- [[kb/mitre/techniques/T1078.004-cloud-accounts|T1078.004 Cloud Accounts]]
- [[kb/mitre/techniques/T1087.004-cloud-account|T1087.004 Cloud Account]]
- [[kb/mitre/techniques/T1098.001-additional-cloud-credentials|T1098.001 Additional Cloud Credentials]]
- [[kb/mitre/techniques/T1119-automated-collection|T1119 Automated Collection]]
- [[kb/mitre/techniques/T1518.001-security-software-discovery|T1518.001 Security Software Discovery]]
- [[kb/mitre/techniques/T1526-cloud-service-discovery|T1526 Cloud Service Discovery]]
- [[kb/mitre/techniques/T1530-data-from-cloud-storage|T1530 Data from Cloud Storage]]
- [[kb/mitre/techniques/T1546-event-triggered-execution|T1546 Event Triggered Execution]]
- [[kb/mitre/techniques/T1552-unsecured-credentials|T1552 Unsecured Credentials]]
- [[kb/mitre/techniques/T1555.006-cloud-secrets-management-stores|T1555.006 Cloud Secrets Management Stores]]
- [[kb/mitre/techniques/T1578.001-create-snapshot|T1578.001 Create Snapshot]]
- [[kb/mitre/techniques/T1580-cloud-infrastructure-discovery|T1580 Cloud Infrastructure Discovery]]
- [[kb/mitre/techniques/T1619-cloud-storage-object-discovery|T1619 Cloud Storage Object Discovery]]
- [[kb/mitre/techniques/T1648-serverless-execution|T1648 Serverless Execution]]
- [[kb/mitre/techniques/T1651-cloud-administration-command|T1651 Cloud Administration Command]]
- [[kb/mitre/techniques/T1654-log-enumeration|T1654 Log Enumeration]]
- [[kb/mitre/techniques/T1685.002-disable-or-modify-cloud-log|T1685.002 Disable or Modify Cloud Log]]
- [[kb/mitre/techniques/T1686.001-cloud-firewall|T1686.001 Cloud Firewall]]

## References

- [GitHub Pacu](https://github.com/RhinoSecurityLabs/pacu)
