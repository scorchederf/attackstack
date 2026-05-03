---
title: "MimiPenguin"
mitre_id: "S0179"
type: "tool"
stix_id: "tool--5a33468d-844d-4b1f-98c9-0e786c556b27"
created: "2018-01-16T16:13:52.465Z"
modified: "2025-04-25T14:45:19.566Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Vincent Le Toux"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0179"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0179"
    url: "https://attack.mitre.org/software/S0179"
  - source_name: "MimiPenguin GitHub May 2017"
    url: "https://github.com/huntergregal/mimipenguin"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
aliases:
  - "MimiPenguin"
platforms:
  - "Linux"
techniques:
  - "T1003.007"
---

[[kb/mitre/tools/mimipenguin_s0179|MimiPenguin]] is a credential dumper, similar to [[kb/mitre/tools/mimikatz_s0002|Mimikatz]], designed specifically for Linux platforms. ([MimiPenguin GitHub May 2017](https://github.com/huntergregal/mimipenguin))

- [[ws/mitre/tools/mimipenguin_s0179-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.007-proc-filesystem|T1003.007 Proc Filesystem]]

## References

- [MimiPenguin GitHub May 2017](https://github.com/huntergregal/mimipenguin)
