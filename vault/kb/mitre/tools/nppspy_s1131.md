---
title: "NPPSPY"
mitre_id: "S1131"
type: "tool"
stix_id: "tool--0630d1a7-54da-4a48-a6af-eb8a62b13c17"
created: "2024-05-17T18:49:15.318Z"
modified: "2024-10-28T19:00:14.732Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Dray Agha, @Purp1eW0lf, Huntress Labs"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S1131"
external_references:
  - source_name: "mitre-attack"
    external_id: "S1131"
    url: "https://attack.mitre.org/software/S1131"
  - source_name: "Huntress NPPSPY 2022"
    url: "https://www.huntress.com/blog/cleartext-shenanigans-gifting-user-passwords-to-adversaries-with-nppspy"
  - source_name: "Polak NPPSPY 2004"
    url: "https://www.blackhat.com/presentations/win-usa-04/bh-win-04-polak/bh-win-04-polak2.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "NPPSPY"
platforms:
  - "Windows"
techniques:
  - "T1005"
  - "T1056"
  - "T1112"
  - "T1119"
  - "T1552"
  - "T1557"
  - "T1684.001"
---

NPPSPY is an implementation of a theoretical mechanism first presented in 2004 for capturing credentials submitted to a Windows system via a rogue Network Provider API item. NPPSPY captures credentials following submission and writes them to a file on the victim system for follow-on exfiltration.([Huntress NPPSPY 2022](https://www.huntress.com/blog/cleartext-shenanigans-gifting-user-passwords-to-adversaries-with-nppspy))([Polak NPPSPY 2004](https://www.blackhat.com/presentations/win-usa-04/bh-win-04-polak/bh-win-04-polak2.pdf))

- [[ws/mitre/tools/nppspy_s1131-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1056-input-capture|T1056 Input Capture]]
- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1119-automated-collection|T1119 Automated Collection]]
- [[kb/mitre/techniques/T1552-unsecured-credentials|T1552 Unsecured Credentials]]
- [[kb/mitre/techniques/T1557-adversary-in-the-middle|T1557 Adversary-in-the-Middle]]
- [[kb/mitre/techniques/T1684.001-impersonation|T1684.001 Impersonation]]

## References

- [Huntress NPPSPY 2022](https://www.huntress.com/blog/cleartext-shenanigans-gifting-user-passwords-to-adversaries-with-nppspy)
- [Polak NPPSPY 2004](https://www.blackhat.com/presentations/win-usa-04/bh-win-04-polak/bh-win-04-polak2.pdf)
