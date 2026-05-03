---
title: "Expand"
mitre_id: "S0361"
type: "tool"
stix_id: "tool--ca656c25-44f1-471b-9d9f-e2a3bbb84973"
created: "2019-02-19T19:17:14.971Z"
modified: "2025-04-25T14:45:29.018Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Matthew Demaske, Adaptforward"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0361"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0361"
    url: "https://attack.mitre.org/software/S0361"
  - source_name: "Microsoft Expand Utility"
    url: "https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/expand"
  - source_name: "Palo Alto Networks BBSRAT"
    url: "http://researchcenter.paloaltonetworks.com/2015/12/bbsrat-attacks-targeting-russian-organizations-linked-to-roaming-tiger/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Expand"
platforms:
  - "Windows"
techniques:
  - "T1140"
  - "T1564.004"
  - "T1570"
---

[[kb/mitre/tools/expand_s0361|Expand]] is a Windows utility used to expand one or more compressed CAB files.([Microsoft Expand Utility](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/expand)) It has been used by [BBSRAT](https://attack.mitre.org/software/S0127) to decompress a CAB file into executable content.([Palo Alto Networks BBSRAT](http://researchcenter.paloaltonetworks.com/2015/12/bbsrat-attacks-targeting-russian-organizations-linked-to-roaming-tiger/))

- [[ws/mitre/tools/expand_s0361-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1140-deobfuscate-decode-files-or-information|T1140 Deobfuscate/Decode Files or Information]]
- [[kb/mitre/techniques/T1564.004-ntfs-file-attributes|T1564.004 NTFS File Attributes]]
- [[kb/mitre/techniques/T1570-lateral-tool-transfer|T1570 Lateral Tool Transfer]]

## References

- [Microsoft Expand Utility](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/expand)
- [Palo Alto Networks BBSRAT](http://researchcenter.paloaltonetworks.com/2015/12/bbsrat-attacks-targeting-russian-organizations-linked-to-roaming-tiger/)
