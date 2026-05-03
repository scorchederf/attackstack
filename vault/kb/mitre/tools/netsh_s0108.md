---
title: "netsh"
mitre_id: "S0108"
type: "tool"
stix_id: "tool--5a63f900-5e7e-4928-a746-dd4558e1df71"
created: "2017-05-31T21:33:06.083Z"
modified: "2025-02-25T17:54:17.038Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0108"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0108"
    url: "https://attack.mitre.org/software/S0108"
  - source_name: "TechNet Netsh"
    url: "https://technet.microsoft.com/library/bb490939.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "netsh"
  - "netsh.exe"
platforms:
  - "Windows"
techniques:
  - "T1090"
  - "T1518.001"
  - "T1546.007"
  - "T1686"
---

[[kb/mitre/tools/netsh_s0108|netsh]] is a scripting utility used to interact with networking components on local or remote systems. ([TechNet Netsh](https://technet.microsoft.com/library/bb490939.aspx))

- [[ws/mitre/tools/netsh_s0108-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1090-proxy|T1090 Proxy]]
- [[kb/mitre/techniques/T1518.001-security-software-discovery|T1518.001 Security Software Discovery]]
- [[kb/mitre/techniques/T1546.007-netsh-helper-dll|T1546.007 Netsh Helper DLL]]
- [[kb/mitre/techniques/T1686-disable-or-modify-system-firewall|T1686 Disable or Modify System Firewall]]

## References

- [TechNet Netsh](https://technet.microsoft.com/library/bb490939.aspx)
