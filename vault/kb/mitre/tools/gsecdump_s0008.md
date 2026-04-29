---
title: "gsecdump"
mitre_id: "S0008"
type: "tool"
stix_id: "tool--b07c2c47-fefb-4d7c-a69e-6a3296171f54"
created: "2017-05-31T21:32:13.755Z"
modified: "2024-11-17T23:49:27.288Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0008"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "gsecdump"
platforms:
  - "Windows"
techniques:
  - "T1003.002"
  - "T1003.004"
---

[gsecdump](https://attack.mitre.org/software/S0008) is a publicly-available credential dumper used to obtain password hashes and LSA secrets from Windows operating systems. (Citation: TrueSec Gsecdump)

- [[ws/mitre/tools/gsecdump_s0008-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.002-security-account-manager|T1003.002 Security Account Manager]]
- [[kb/mitre/techniques/T1003.004-lsa-secrets|T1003.004 LSA Secrets]]

## References

- [mitre-attack S0008](https://attack.mitre.org/software/S0008)
- [TrueSec Gsecdump](https://web.archive.org/web/20140328102838/https://www.truesec.se/sakerhet/verktyg/saakerhet/gsecdump_v2.0b5)
