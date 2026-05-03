---
title: "Unused/Unsupported Cloud Regions"
mitre_id: "T1535"
type: "technique"
stix_id: "attack-pattern--59bd0dec-f8b2-4b9a-9141-37a1e6899761"
created: "2019-09-04T14:35:04.617Z"
modified: "2026-04-15T22:48:40.705Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Netskope"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1535"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1535"
    url: "https://attack.mitre.org/techniques/T1535"
  - source_name: "CloudSploit - Unused AWS Regions"
    url: "https://medium.com/cloudsploit/the-danger-of-unused-aws-regions-af0bf1b878fc"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "IaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0013"
  - "DC0024"
  - "DC0080"
  - "DC0082"
tools: []
---

Adversaries may create cloud instances in unused geographic service regions in order to evade detection. Access is usually obtained through compromising accounts used to manage cloud infrastructure.

Cloud service providers often provide infrastructure throughout the world in order to improve performance, provide redundancy, and allow customers to meet compliance requirements. Oftentimes, a customer will only use a subset of the available regions and may not actively monitor other regions. If an adversary creates resources in an unused region, they may be able to operate undetected.

A variation on this behavior takes advantage of differences in functionality across cloud regions. An adversary could utilize regions which do not support advanced detection services in order to avoid detection of their activity.

An example of adversary use of unused AWS regions is to mine cryptocurrency through [[kb/mitre/techniques/T1496-resource-hijacking|Resource Hijacking]], which can cost organizations substantial amounts of money over time depending on the processing power used.([CloudSploit - Unused AWS Regions](https://medium.com/cloudsploit/the-danger-of-unused-aws-regions-af0bf1b878fc))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1535-unused-unsupported-cloud-regions|T1535 Unused/Unsupported Cloud Regions]]

- [[ws/mitre/techniques/T1535-unused-unsupported-cloud-regions-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0247 Detection of Adversary Use of Unused or Unsupported Cloud Regions (IaaS)](https://attack.mitre.org/detectionstrategies/DET0247)

## Data Components

- [[kb/mitre/data-components/DC0013-user-account-metadata|DC0013 User Account Metadata]]
- [[kb/mitre/data-components/DC0024-cloud-storage-creation|DC0024 Cloud Storage Creation]]
- [[kb/mitre/data-components/DC0080-instance-start|DC0080 Instance Start]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [CloudSploit - Unused AWS Regions](https://medium.com/cloudsploit/the-danger-of-unused-aws-regions-af0bf1b878fc)
