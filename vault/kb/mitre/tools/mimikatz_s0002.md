---
title: "Mimikatz"
mitre_id: "S0002"
type: "tool"
stix_id: "tool--afc079f3-c0ea-4096-b75d-3f05338b7f60"
created: "2017-05-31T21:32:11.544Z"
modified: "2026-04-19T18:13:24.015Z"
version: "1.11"
domains:
  - "enterprise-attack"
contributors:
  - "Vincent Le Toux"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0002"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0002"
    url: "https://attack.mitre.org/software/S0002"
  - source_name: "Deply Mimikatz"
    url: "https://github.com/gentilkiwi/mimikatz"
  - source_name: "Adsecurity Mimikatz Guide"
    url: "https://adsecurity.org/?page_id=1821"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Mimikatz"
platforms:
  - "Windows"
techniques:
  - "T1003.001"
  - "T1003.002"
  - "T1003.004"
  - "T1003.006"
  - "T1098"
  - "T1134.005"
  - "T1207"
  - "T1547.005"
  - "T1550.002"
  - "T1550.003"
  - "T1552.004"
  - "T1555"
  - "T1555.003"
  - "T1555.004"
  - "T1558.001"
  - "T1558.002"
  - "T1649"
---

[[kb/mitre/tools/mimikatz_s0002|Mimikatz]] is a credential dumper capable of obtaining plaintext Windows account logins and passwords, along with many other features that make it useful for testing the security of networks. ([Deply Mimikatz](https://github.com/gentilkiwi/mimikatz)) ([Adsecurity Mimikatz Guide](https://adsecurity.org/?page_id=1821))

- [[ws/mitre/tools/mimikatz_s0002-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
- [[kb/mitre/techniques/T1003.002-security-account-manager|T1003.002 Security Account Manager]]
- [[kb/mitre/techniques/T1003.004-lsa-secrets|T1003.004 LSA Secrets]]
- [[kb/mitre/techniques/T1003.006-dcsync|T1003.006 DCSync]]
- [[kb/mitre/techniques/T1098-account-manipulation|T1098 Account Manipulation]]
- [[kb/mitre/techniques/T1134.005-sid-history-injection|T1134.005 SID-History Injection]]
- [[kb/mitre/techniques/T1207-rogue-domain-controller|T1207 Rogue Domain Controller]]
- [[kb/mitre/techniques/T1547.005-security-support-provider|T1547.005 Security Support Provider]]
- [[kb/mitre/techniques/T1550.002-pass-the-hash|T1550.002 Pass the Hash]]
- [[kb/mitre/techniques/T1550.003-pass-the-ticket|T1550.003 Pass the Ticket]]
- [[kb/mitre/techniques/T1552.004-private-keys|T1552.004 Private Keys]]
- [[kb/mitre/techniques/T1555-credentials-from-password-stores|T1555 Credentials from Password Stores]]
  - [[kb/mitre/techniques/T1555.003-credentials-from-web-browsers|T1555.003 Credentials from Web Browsers]]
  - [[kb/mitre/techniques/T1555.004-windows-credential-manager|T1555.004 Windows Credential Manager]]
- [[kb/mitre/techniques/T1558.001-golden-ticket|T1558.001 Golden Ticket]]
- [[kb/mitre/techniques/T1558.002-silver-ticket|T1558.002 Silver Ticket]]
- [[kb/mitre/techniques/T1649-steal-or-forge-authentication-certificates|T1649 Steal or Forge Authentication Certificates]]

## References

- [Deply Mimikatz](https://github.com/gentilkiwi/mimikatz)
- [Adsecurity Mimikatz Guide](https://adsecurity.org/?page_id=1821)
