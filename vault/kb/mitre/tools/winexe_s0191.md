---
title: "Winexe"
mitre_id: "S0191"
type: "tool"
stix_id: "tool--96fd6cc4-a693-4118-83ec-619e5352d07d"
created: "2018-04-18T17:59:24.739Z"
modified: "2024-09-04T21:09:10.255Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0191"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0191"
    url: "https://attack.mitre.org/software/S0191"
  - source_name: "\u00dcberwachung APT28 Forfiles June 2015"
    url: "https://netzpolitik.org/2015/digital-attack-on-german-parliament-investigative-report-on-the-hack-of-the-left-party-infrastructure-in-bundestag/"
  - source_name: "Winexe Github Sept 2013"
    url: "https://github.com/skalkoto/winexe/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases:
  - "Winexe"
platforms: []
techniques:
  - "T1569.002"
---

[[kb/mitre/tools/winexe_s0191|Winexe]] is a lightweight, open source tool similar to [[kb/mitre/tools/psexec_s0029|PsExec]] designed to allow system administrators to execute commands on remote servers. ([Winexe Github Sept 2013](https://github.com/skalkoto/winexe/)) [[kb/mitre/tools/winexe_s0191|Winexe]] is unique in that it is a GNU/Linux based client. ([Überwachung APT28 Forfiles June 2015](https://netzpolitik.org/2015/digital-attack-on-german-parliament-investigative-report-on-the-hack-of-the-left-party-infrastructure-in-bundestag/))

- [[ws/mitre/tools/winexe_s0191-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1569.002-service-execution|T1569.002 Service Execution]]

## References

- [Überwachung APT28 Forfiles June 2015](https://netzpolitik.org/2015/digital-attack-on-german-parliament-investigative-report-on-the-hack-of-the-left-party-infrastructure-in-bundestag/)
- [Winexe Github Sept 2013](https://github.com/skalkoto/winexe/)
