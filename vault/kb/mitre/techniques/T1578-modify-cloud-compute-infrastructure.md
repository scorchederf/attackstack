---
title: "Modify Cloud Compute Infrastructure"
mitre_id: "T1578"
type: "technique"
stix_id: "attack-pattern--144e007b-e638-431d-a894-45d90c54ab90"
created: "2019-08-30T18:03:05.864Z"
modified: "2026-04-16T20:07:52.919Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1578"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1578"
    url: "https://attack.mitre.org/techniques/T1578"
  - source_name: "Mandiant M-Trends 2020"
    url: "https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "IaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0049"
  - "DC0057"
  - "DC0058"
  - "DC0070"
  - "DC0080"
  - "DC0089"
  - "DC0092"
  - "DC0097"
  - "DC0098"
tools:
  - "S1091"
---

An adversary may attempt to modify a cloud account's compute service infrastructure to evade defenses. A modification to the compute service infrastructure can include the creation, deletion, or modification of one or more components such as compute instances, virtual machines, and snapshots.

Permissions gained from the modification of infrastructure components may bypass restrictions that prevent access to existing infrastructure. Modifying infrastructure components may also allow an adversary to evade detection and remove evidence of their presence.([Mandiant M-Trends 2020](https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf))

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1578-modify-cloud-compute-infrastructure|T1578 Modify Cloud Compute Infrastructure]]

- [[ws/mitre/techniques/T1578-modify-cloud-compute-infrastructure-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]

## Detection

- [DET0308 Detection Strategy for Modify Cloud Compute Infrastructure](https://attack.mitre.org/detectionstrategies/DET0308)

## Data Components

- [[kb/mitre/data-components/DC0049-snapshot-deletion|DC0049 Snapshot Deletion]]
- [[kb/mitre/data-components/DC0057-snapshot-creation|DC0057 Snapshot Creation]]
- [[kb/mitre/data-components/DC0058-snapshot-modification|DC0058 Snapshot Modification]]
- [[kb/mitre/data-components/DC0070-cloud-service-metadata|DC0070 Cloud Service Metadata]]
- [[kb/mitre/data-components/DC0080-instance-start|DC0080 Instance Start]]
- [[kb/mitre/data-components/DC0089-instance-stop|DC0089 Instance Stop]]
- [[kb/mitre/data-components/DC0092-volume-modification|DC0092 Volume Modification]]
- [[kb/mitre/data-components/DC0097-volume-creation|DC0097 Volume Creation]]
- [[kb/mitre/data-components/DC0098-volume-deletion|DC0098 Volume Deletion]]

## References

- [Mandiant M-Trends 2020](https://www.mandiant.com/sites/default/files/2021-09/mtrends-2020.pdf)
