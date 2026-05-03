---
title: "Pass-The-Hash Toolkit"
mitre_id: "S0122"
type: "tool"
stix_id: "tool--a52edc76-328d-4596-85e7-d56ef5a9eb69"
created: "2017-05-31T21:33:11.426Z"
modified: "2025-04-25T14:45:25.272Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0122"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0122"
    url: "https://attack.mitre.org/software/S0122"
  - source_name: "Mandiant APT1"
    url: "https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
aliases: []
platforms: []
techniques:
  - "T1550.002"
---

[[kb/mitre/tools/pass_the_hash_toolkit_s0122|Pass-The-Hash Toolkit]] is a toolkit that allows an adversary to "pass" a password hash (without knowing the original password) to log in to systems. ([Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf))

- [[ws/mitre/tools/pass_the_hash_toolkit_s0122-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1550.002-pass-the-hash|T1550.002 Pass the Hash]]

## References

- [Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf)
