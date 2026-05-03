---
title: "MailSniper"
mitre_id: "S0413"
type: "tool"
stix_id: "tool--999c4e6e-b8dc-4b4f-8d6e-1b829f29997e"
created: "2019-10-05T02:34:01.189Z"
modified: "2024-10-14T22:11:30.271Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0413"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0413"
    url: "https://attack.mitre.org/software/S0413"
  - source_name: "GitHub MailSniper"
    url: "https://github.com/dafthack/MailSniper"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/office-suite"
  - "os/windows"
aliases:
  - "MailSniper"
platforms:
  - "Windows"
  - "Office Suite"
techniques:
  - "T1087.003"
  - "T1110.003"
  - "T1114.002"
---

MailSniper is a penetration testing tool for searching through email in a Microsoft Exchange environment for specific terms (passwords, insider intel, network architecture information, etc.). It can be used by a non-administrative user to search their own email, or by an Exchange administrator to search the mailboxes of every user in a domain.([GitHub MailSniper](https://github.com/dafthack/MailSniper))

- [[ws/mitre/tools/mailsniper_s0413-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1087.003-email-account|T1087.003 Email Account]]
- [[kb/mitre/techniques/T1110.003-password-spraying|T1110.003 Password Spraying]]
- [[kb/mitre/techniques/T1114.002-remote-email-collection|T1114.002 Remote Email Collection]]

## References

- [GitHub MailSniper](https://github.com/dafthack/MailSniper)
