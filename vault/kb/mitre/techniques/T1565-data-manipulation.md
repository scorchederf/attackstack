---
title: "Data Manipulation"
mitre_id: "T1565"
type: "technique"
stix_id: "attack-pattern--ac9e6b22-11bf-45d7-9181-c1cb08360931"
created: "2020-03-02T14:19:22.609Z"
modified: "2026-01-20T15:10:23.526Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1565"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1565"
    url: "https://attack.mitre.org/techniques/T1565"
  - source_name: "Sygnia Elephant Beetle Jan 2022"
    url: "https://web.archive.org/web/20220105132433/https://f.hubspotusercontent30.net/hubfs/8776530/Sygnia-%20Elephant%20Beetle_Jan2022.pdf"
generated_by: "attackstack build.py"
tags:
  - "cia/integrity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type:
  - "Integrity"
data_sources: []
data_components:
  - "DC0021"
  - "DC0039"
  - "DC0055"
  - "DC0059"
  - "DC0061"
  - "DC0085"
tools: []
---

Adversaries may insert, delete, or manipulate data in order to influence external outcomes or hide activity, thus threatening the integrity of the data.([Sygnia Elephant Beetle Jan 2022](https://web.archive.org/web/20220105132433/https://f.hubspotusercontent30.net/hubfs/8776530/Sygnia-%20Elephant%20Beetle_Jan2022.pdf)) By manipulating data, adversaries may attempt to affect a business process, organizational understanding, or decision making.

The type of modification and the impact it will have depends on the target application and process as well as the goals and objectives of the adversary. For complex systems, an adversary would likely need special expertise and possibly access to specialized software related to the system that would typically be gained through a prolonged information gathering campaign in order to have the desired impact.

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1565-data-manipulation|T1565 Data Manipulation]]

- [[ws/mitre/techniques/T1565-data-manipulation-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0059 Detection Strategy for Data Manipulation](https://attack.mitre.org/detectionstrategies/DET0059)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Sygnia Elephant Beetle Jan 2022](https://web.archive.org/web/20220105132433/https://f.hubspotusercontent30.net/hubfs/8776530/Sygnia-%20Elephant%20Beetle_Jan2022.pdf)
