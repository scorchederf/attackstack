---
title: "certutil"
mitre_id: "S0160"
type: "tool"
stix_id: "tool--0a68f1f1-da74-4d28-8d9a-696c082706cc"
created: "2017-12-14T16:46:06.044Z"
modified: "2026-04-22T21:03:22.466Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0160"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0160"
    url: "https://attack.mitre.org/software/S0160"
  - source_name: "TechNet Certutil"
    url: "https://technet.microsoft.com/library/cc732443.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "certutil"
  - "certutil.exe"
platforms:
  - "Windows"
techniques:
  - "T1105"
  - "T1140"
  - "T1553.004"
  - "T1560.001"
---

[[kb/mitre/tools/certutil_s0160|certutil]] is a command-line utility that can be used to obtain certificate authority information and configure Certificate Services. ([TechNet Certutil](https://technet.microsoft.com/library/cc732443.aspx))

- [[ws/mitre/tools/certutil_s0160-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1140-deobfuscate-decode-files-or-information|T1140 Deobfuscate/Decode Files or Information]]
- [[kb/mitre/techniques/T1553.004-install-root-certificate|T1553.004 Install Root Certificate]]
- [[kb/mitre/techniques/T1560.001-archive-via-utility|T1560.001 Archive via Utility]]

## References

- [TechNet Certutil](https://technet.microsoft.com/library/cc732443.aspx)
