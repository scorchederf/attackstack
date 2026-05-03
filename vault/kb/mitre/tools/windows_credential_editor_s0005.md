---
title: "Windows Credential Editor"
mitre_id: "S0005"
type: "tool"
stix_id: "tool--242f3da3-4425-4d11-8f5c-b842886da966"
created: "2017-05-31T21:32:12.684Z"
modified: "2024-09-12T15:17:22.004Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0005"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0005"
    url: "https://attack.mitre.org/software/S0005"
  - source_name: "Amplia WCE"
    url: "https://web.archive.org/web/20240904163410/https://www.ampliasecurity.com/research/wcefaq.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Windows Credential Editor"
  - "WCE"
platforms:
  - "Windows"
techniques:
  - "T1003.001"
---

[[kb/mitre/tools/windows_credential_editor_s0005|Windows Credential Editor]] is a password dumping tool. ([Amplia WCE](https://web.archive.org/web/20240904163410/https://www.ampliasecurity.com/research/wcefaq.html))

- [[ws/mitre/tools/windows_credential_editor_s0005-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]

## References

- [Amplia WCE](https://web.archive.org/web/20240904163410/https://www.ampliasecurity.com/research/wcefaq.html)
