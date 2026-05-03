---
title: "Browser Information Discovery"
mitre_id: "T1217"
type: "technique"
stix_id: "attack-pattern--5e4a2073-9643-44cb-a0b5-e7f4048446c7"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-10-24T17:48:50.561Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Mike Kemmerer"
  - "Manikantan Srinivasan, NEC Corporation India"
  - "Yinon Engelsman, Talon Cyber Security"
  - "Yonatan Gotlib, Talon Cyber Security"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1217"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1217"
    url: "https://attack.mitre.org/techniques/T1217"
  - source_name: "Chrome Roaming Profiles"
    url: "https://support.google.com/chrome/a/answer/7349337"
  - source_name: "Kaspersky Autofill"
    url: "https://www.kaspersky.com/blog/browser-data-theft/27871/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0055"
  - "DC0064"
tools:
  - "S0363"
---

Adversaries may enumerate information about browsers to learn more about compromised environments. Data saved by browsers (such as bookmarks, accounts, and browsing history) may reveal a variety of personal information about users (e.g., banking sites, relationships/interests, social media, etc.) as well as details about internal network resources such as servers, tools/dashboards, or other related infrastructure.([Kaspersky Autofill](https://www.kaspersky.com/blog/browser-data-theft/27871/))

Browser information may also highlight additional targets after an adversary has access to valid credentials, especially [[kb/mitre/techniques/T1552.001-credentials-in-files|Credentials In Files]] associated with logins cached by a browser.

Specific storage locations vary based on platform and/or application, but browser information is typically stored in local files and databases (e.g., `%APPDATA%/Google/Chrome`).([Chrome Roaming Profiles](https://support.google.com/chrome/a/answer/7349337))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1217-browser-information-discovery|T1217 Browser Information Discovery]]

- [[ws/mitre/techniques/T1217-browser-information-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]

## Detection

- [DET0013 Detection of Local Browser Artifact Access for Reconnaissance](https://attack.mitre.org/detectionstrategies/DET0013)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Chrome Roaming Profiles](https://support.google.com/chrome/a/answer/7349337)
- [Kaspersky Autofill](https://www.kaspersky.com/blog/browser-data-theft/27871/)
