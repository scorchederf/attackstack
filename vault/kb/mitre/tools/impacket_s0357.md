---
title: "Impacket"
mitre_id: "S0357"
type: "tool"
stix_id: "tool--26c87906-d750-42c5-946c-d4162c73fc7b"
created: "2019-01-31T01:39:56.283Z"
modified: "2025-04-04T17:16:12.597Z"
version: "1.8"
domains:
  - "enterprise-attack"
contributors:
  - "Jacob Wilkin, Trustwave, SpiderLabs"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0357"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0357"
    url: "https://attack.mitre.org/software/S0357"
  - source_name: "Impacket Tools"
    url: "https://www.secureauth.com/labs/open-source-tools/impacket"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "Impacket"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
techniques:
  - "T1003.001"
  - "T1003.002"
  - "T1003.003"
  - "T1003.004"
  - "T1040"
  - "T1047"
  - "T1557.001"
  - "T1558.003"
  - "T1558.005"
  - "T1569.002"
  - "T1570"
---

[[kb/mitre/tools/impacket_s0357|Impacket]] is an open source collection of modules written in Python for programmatically constructing and manipulating network protocols. [[kb/mitre/tools/impacket_s0357|Impacket]] contains several tools for remote service execution, Kerberos manipulation, Windows credential dumping, packet sniffing, and relay attacks.([Impacket Tools](https://www.secureauth.com/labs/open-source-tools/impacket))

- [[ws/mitre/tools/impacket_s0357-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
- [[kb/mitre/techniques/T1003.002-security-account-manager|T1003.002 Security Account Manager]]
- [[kb/mitre/techniques/T1003.003-ntds|T1003.003 NTDS]]
- [[kb/mitre/techniques/T1003.004-lsa-secrets|T1003.004 LSA Secrets]]
- [[kb/mitre/techniques/T1040-network-sniffing|T1040 Network Sniffing]]
- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1557.001-name-resolution-poisoning-and-smb-relay|T1557.001 Name Resolution Poisoning and SMB Relay]]
- [[kb/mitre/techniques/T1558.003-kerberoasting|T1558.003 Kerberoasting]]
- [[kb/mitre/techniques/T1558.005-ccache-files|T1558.005 Ccache Files]]
- [[kb/mitre/techniques/T1569.002-service-execution|T1569.002 Service Execution]]
- [[kb/mitre/techniques/T1570-lateral-tool-transfer|T1570 Lateral Tool Transfer]]

## References

- [Impacket Tools](https://www.secureauth.com/labs/open-source-tools/impacket)
