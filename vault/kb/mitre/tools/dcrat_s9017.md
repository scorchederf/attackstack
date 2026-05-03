---
title: "DCRAT"
mitre_id: "S9017"
type: "tool"
stix_id: "tool--2f481072-e9f8-4452-be00-d1d7e43c2edc"
created: "2026-04-16T18:23:44.020Z"
modified: "2026-04-16T18:27:09.265Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S9017"
external_references:
  - source_name: "mitre-attack"
    external_id: "S9017"
    url: "https://attack.mitre.org/software/S9017"
  - source_name: "Zscaler BlindEagle DEC 2025"
    url: "https://www.zscaler.com/blogs/security-research/blindeagle-targets-colombian-government-agency-caminho-and-dcrat"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "DCRAT"
platforms:
  - "Windows"
techniques:
  - "T1027.013"
  - "T1056.001"
  - "T1573.002"
  - "T1685"
---

[[kb/mitre/tools/dcrat_s9017|DCRAT]] is a variant of the open-source [[kb/mitre/tools/asyncrat_s1087|AsyncRAT]] developed in C# with additional capabilities such as patching Microsoft’s Antimalware Scan Interface (AMSI).([Zscaler BlindEagle DEC 2025](https://www.zscaler.com/blogs/security-research/blindeagle-targets-colombian-government-agency-caminho-and-dcrat))

- [[ws/mitre/tools/dcrat_s9017-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1027.013-encrypted-encoded-file|T1027.013 Encrypted/Encoded File]]
- [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
- [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|T1573.002 Asymmetric Cryptography]]
- [[kb/mitre/techniques/T1685-disable-or-modify-tools|T1685 Disable or Modify Tools]]

## References

- [Zscaler BlindEagle DEC 2025](https://www.zscaler.com/blogs/security-research/blindeagle-targets-colombian-government-agency-caminho-and-dcrat)
