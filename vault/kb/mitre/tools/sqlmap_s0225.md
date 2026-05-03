---
title: "sqlmap"
mitre_id: "S0225"
type: "tool"
stix_id: "tool--9a2640c2-9f43-46fe-b13f-bde881e55555"
created: "2018-04-18T17:59:24.739Z"
modified: "2026-04-19T18:21:12.122Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0225"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0225"
    url: "https://attack.mitre.org/software/S0225"
  - source_name: "sqlmap Introduction"
    url: "http://sqlmap.org/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases:
  - "sqlmap"
platforms: []
techniques:
  - "T1190"
---

[[kb/mitre/tools/sqlmap_s0225|sqlmap]] is an open source penetration testing tool that can be used to automate the process of detecting and exploiting SQL injection flaws. ([sqlmap Introduction](http://sqlmap.org/))

- [[ws/mitre/tools/sqlmap_s0225-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1190-exploit-public-facing-application|T1190 Exploit Public-Facing Application]]

## References

- [sqlmap Introduction](http://sqlmap.org/)
