---
title: "Lslsass"
mitre_id: "S0121"
type: "tool"
stix_id: "tool--2fab555f-7664-4623-b4e0-1675ae38190b"
created: "2017-05-31T21:33:10.962Z"
modified: "2025-04-25T14:45:15.980Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0121"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0121"
    url: "https://attack.mitre.org/software/S0121"
  - source_name: "Mandiant APT1"
    url: "https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Lslsass"
platforms:
  - "Windows"
techniques:
  - "T1003.001"
---

[[kb/mitre/tools/lslsass_s0121|Lslsass]] is a publicly-available tool that can dump active logon session password hashes from the lsass process. ([Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf))

- [[ws/mitre/tools/lslsass_s0121-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]

## References

- [Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf)
