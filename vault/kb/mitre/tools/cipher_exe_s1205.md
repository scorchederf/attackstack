---
title: "cipher.exe"
mitre_id: "S1205"
type: "tool"
stix_id: "tool--da66959d-9875-4fde-bfed-11111a55895e"
created: "2025-02-25T17:31:00.202Z"
modified: "2025-03-10T19:48:40.412Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1205"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "cipher.exe"
platforms:
  - "Windows"
techniques:
  - "T1561.001"
---

[cipher.exe](https://attack.mitre.org/software/S1205) is a native Microsoft utility that manages encryption of directories and files on NTFS (New Technology File System) partitions by using the Encrypting File System (EFS).(Citation: cipher.exe)

- [[ws/mitre/tools/cipher_exe_s1205-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1561.001-disk-content-wipe|T1561.001 Disk Content Wipe]]

## References

- [mitre-attack S1205](https://attack.mitre.org/software/S1205)
- [cipher.exe](https://support.microsoft.com/en-us/topic/cipher-exe-security-tool-for-the-encrypting-file-system-56c85edd-85cf-ac07-f2f7-ca2d35dab7e4)
