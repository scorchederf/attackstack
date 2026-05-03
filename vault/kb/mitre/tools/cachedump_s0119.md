---
title: "Cachedump"
mitre_id: "S0119"
type: "tool"
stix_id: "tool--c9cd7ec9-40b7-49db-80be-1399eddd9c52"
created: "2017-05-31T21:33:10.197Z"
modified: "2025-04-25T14:45:28.653Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0119"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0119"
    url: "https://attack.mitre.org/software/S0119"
  - source_name: "Mandiant APT1"
    url: "https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Cachedump"
platforms:
  - "Windows"
techniques:
  - "T1003.005"
---

[[kb/mitre/tools/cachedump_s0119|Cachedump]] is a publicly-available tool that program extracts cached password hashes from a system’s registry. ([Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf))

- [[ws/mitre/tools/cachedump_s0119-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.005-cached-domain-credentials|T1003.005 Cached Domain Credentials]]

## References

- [Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf)
