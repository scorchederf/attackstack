---
title: "Resource Hijacking"
mitre_id: "T1496"
type: "technique"
stix_id: "attack-pattern--cd25c1b4-935c-4f0e-ba8d-552f28bc4783"
created: "2019-04-17T14:50:05.682Z"
modified: "2025-10-24T17:49:24.276Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "David Fiser, @anu4is, Trend Micro"
  - "Alfredo Oliveira, Trend Micro"
  - "Jay Chen, Palo Alto Networks"
  - "Magno Logan, @magnologan, Trend Micro"
  - "Vishwas Manral, McAfee"
  - "Yossi Weizman, Azure Defender Research Team"
  - "Menachem Goldstein"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1496"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/saas"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "Windows"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Containers"
  - "SaaS"
data_sources: []
data_components: []
tools: []
---

Adversaries may leverage the resources of co-opted systems to complete resource-intensive tasks, which may impact system and/or hosted service availability. 

Resource hijacking may take a number of different forms. For example, adversaries may:

* Leverage compute resources in order to mine cryptocurrency
* Sell network bandwidth to proxy networks
* Generate SMS traffic for profit
* Abuse cloud-based messaging services to send large quantities of spam messages

In some cases, adversaries may leverage multiple types of Resource Hijacking at once.(Citation: Sysdig Cryptojacking Proxyjacking 2023)

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1496-resource-hijacking|T1496 Resource Hijacking]]

- [[ws/mitre/techniques/T1496-resource-hijacking-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1496](https://attack.mitre.org/techniques/T1496)
- [Sysdig Cryptojacking Proxyjacking 2023](https://sysdig.com/blog/labrat-cryptojacking-proxyjacking-campaign/)
