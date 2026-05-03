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
external_references:
  - source_name: "mitre-attack"
    external_id: "T1496"
    url: "https://attack.mitre.org/techniques/T1496"
  - source_name: "Sysdig Cryptojacking Proxyjacking 2023"
    url: "https://sysdig.com/blog/labrat-cryptojacking-proxyjacking-campaign/"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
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
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0018"
  - "DC0032"
  - "DC0038"
  - "DC0069"
  - "DC0078"
  - "DC0080"
  - "DC0082"
  - "DC0085"
tools:
  - "S0434"
---

Adversaries may leverage the resources of co-opted systems to complete resource-intensive tasks, which may impact system and/or hosted service availability. 

Resource hijacking may take a number of different forms. For example, adversaries may:

* Leverage compute resources in order to mine cryptocurrency
* Sell network bandwidth to proxy networks
* Generate SMS traffic for profit
* Abuse cloud-based messaging services to send large quantities of spam messages

In some cases, adversaries may leverage multiple types of Resource Hijacking at once.([Sysdig Cryptojacking Proxyjacking 2023](https://sysdig.com/blog/labrat-cryptojacking-proxyjacking-campaign/))

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1496-resource-hijacking|T1496 Resource Hijacking]]

- [[ws/mitre/techniques/T1496-resource-hijacking-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]

## Detection

- [DET0267 Resource Hijacking Detection Strategy](https://attack.mitre.org/detectionstrategies/DET0267)

## Data Components

- [[kb/mitre/data-components/DC0018-host-status|DC0018 Host Status]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0069-cloud-service-modification|DC0069 Cloud Service Modification]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0080-instance-start|DC0080 Instance Start]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Sysdig Cryptojacking Proxyjacking 2023](https://sysdig.com/blog/labrat-cryptojacking-proxyjacking-campaign/)
