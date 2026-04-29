---
title: "Masquerading"
mitre_id: "T1036"
type: "technique"
stix_id: "attack-pattern--42e8de7b-37b2-4258-905a-6897815e58e0"
created: "2017-05-31T21:30:38.511Z"
modified: "2026-04-15T20:32:00.311Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Bartosz Jerzman"
  - "David Lu, Tripwire"
  - "Elastic"
  - "Felipe Esp\u00f3sito, @Pr0teus"
  - "Menachem Goldstein"
  - "Nick Carr, Mandiant"
  - "Oleg Kolesnikov, Securonix"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1036"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Containers"
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Windows"
data_sources: []
data_components: []
tools: []
---

Adversaries may attempt to manipulate features of their artifacts to make them appear legitimate or benign to users and/or security tools. Masquerading occurs when the name or location of an object, legitimate or malicious, is manipulated or abused for the sake of evading defenses and observation. This may include manipulating file metadata, tricking users into misidentifying the file type, and giving legitimate task or service names.

Renaming abusable system utilities to evade security monitoring is also a form of [Masquerading](https://attack.mitre.org/techniques/T1036).(Citation: LOLBAS Main Site)

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1036-masquerading|T1036 Masquerading]]

- [[ws/mitre/techniques/T1036-masquerading-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1036](https://attack.mitre.org/techniques/T1036)
- [LOLBAS Main Site](https://lolbas-project.github.io/)
