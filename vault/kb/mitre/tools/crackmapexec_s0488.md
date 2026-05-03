---
title: "CrackMapExec"
mitre_id: "S0488"
type: "tool"
stix_id: "tool--c4810609-7da6-48ec-8057-1b70a7814db0"
created: "2020-07-17T14:23:05.958Z"
modified: "2024-03-14T17:29:49.200Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0488"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0488"
    url: "https://attack.mitre.org/software/S0488"
  - source_name: "CME Github September 2018"
    url: "https://github.com/byt3bl33d3r/CrackMapExec/wiki/SMB-Command-Reference"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "CrackMapExec"
platforms:
  - "Windows"
techniques:
  - "T1003.002"
  - "T1003.003"
  - "T1003.004"
  - "T1016"
  - "T1018"
  - "T1047"
  - "T1049"
  - "T1053.002"
  - "T1059.001"
  - "T1069.002"
  - "T1083"
  - "T1087.002"
  - "T1110"
  - "T1110.001"
  - "T1110.003"
  - "T1112"
  - "T1135"
  - "T1201"
  - "T1550.002"
  - "T1680"
---

[[kb/mitre/tools/crackmapexec_s0488|CrackMapExec]], or CME, is a post-exploitation tool developed in Python and designed for penetration testing against networks. [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec]] collects Active Directory information to conduct lateral movement through targeted networks.([CME Github September 2018](https://github.com/byt3bl33d3r/CrackMapExec/wiki/SMB-Command-Reference))

- [[ws/mitre/tools/crackmapexec_s0488-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.002-security-account-manager|T1003.002 Security Account Manager]]
- [[kb/mitre/techniques/T1003.003-ntds|T1003.003 NTDS]]
- [[kb/mitre/techniques/T1003.004-lsa-secrets|T1003.004 LSA Secrets]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1018-remote-system-discovery|T1018 Remote System Discovery]]
- [[kb/mitre/techniques/T1047-windows-management-instrumentation|T1047 Windows Management Instrumentation]]
- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]
- [[kb/mitre/techniques/T1053.002-at|T1053.002 At]]
- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1069.002-domain-groups|T1069.002 Domain Groups]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1087.002-domain-account|T1087.002 Domain Account]]
- [[kb/mitre/techniques/T1110-brute-force|T1110 Brute Force]]
  - [[kb/mitre/techniques/T1110.001-password-guessing|T1110.001 Password Guessing]]
  - [[kb/mitre/techniques/T1110.003-password-spraying|T1110.003 Password Spraying]]
- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1135-network-share-discovery|T1135 Network Share Discovery]]
- [[kb/mitre/techniques/T1201-password-policy-discovery|T1201 Password Policy Discovery]]
- [[kb/mitre/techniques/T1550.002-pass-the-hash|T1550.002 Pass the Hash]]
- [[kb/mitre/techniques/T1680-local-storage-discovery|T1680 Local Storage Discovery]]

## References

- [CME Github September 2018](https://github.com/byt3bl33d3r/CrackMapExec/wiki/SMB-Command-Reference)
