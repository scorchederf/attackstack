---
title: "LaZagne"
mitre_id: "S0349"
type: "tool"
stix_id: "tool--b76b2d94-60e4-4107-a903-4a3a7622fb3b"
created: "2019-01-30T16:44:59.887Z"
modified: "2024-04-04T03:49:27.035Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0349"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0349"
    url: "https://attack.mitre.org/software/S0349"
  - source_name: "LaZagne"
  - source_name: "GitHub LaZagne Dec 2018"
    url: "https://github.com/AlessandroZ/LaZagne"
  - source_name: "GitHub LaZange Dec 2018"
    url: "https://github.com/AlessandroZ/LaZagne"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "LaZagne"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
techniques:
  - "T1003.001"
  - "T1003.004"
  - "T1003.005"
  - "T1003.007"
  - "T1003.008"
  - "T1552.001"
  - "T1555"
  - "T1555.001"
  - "T1555.003"
  - "T1555.004"
---

[[kb/mitre/tools/lazagne_s0349|LaZagne]] is a post-exploitation, open-source tool used to recover stored passwords on a system. It has modules for Windows, Linux, and OSX, but is mainly focused on Windows systems. [[kb/mitre/tools/lazagne_s0349|LaZagne]] is publicly available on GitHub.([GitHub LaZagne Dec 2018](https://github.com/AlessandroZ/LaZagne))

- [[ws/mitre/tools/lazagne_s0349-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
- [[kb/mitre/techniques/T1003.004-lsa-secrets|T1003.004 LSA Secrets]]
- [[kb/mitre/techniques/T1003.005-cached-domain-credentials|T1003.005 Cached Domain Credentials]]
- [[kb/mitre/techniques/T1003.007-proc-filesystem|T1003.007 Proc Filesystem]]
- [[kb/mitre/techniques/T1003.008-etc-passwd-and-etc-shadow|T1003.008 /etc/passwd and /etc/shadow]]
- [[kb/mitre/techniques/T1552.001-credentials-in-files|T1552.001 Credentials In Files]]
- [[kb/mitre/techniques/T1555-credentials-from-password-stores|T1555 Credentials from Password Stores]]
  - [[kb/mitre/techniques/T1555.001-keychain|T1555.001 Keychain]]
  - [[kb/mitre/techniques/T1555.003-credentials-from-web-browsers|T1555.003 Credentials from Web Browsers]]
  - [[kb/mitre/techniques/T1555.004-windows-credential-manager|T1555.004 Windows Credential Manager]]

## References

- [GitHub LaZagne Dec 2018](https://github.com/AlessandroZ/LaZagne)
