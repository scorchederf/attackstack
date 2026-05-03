---
title: "File Access"
mitre_id: "DC0055"
type: "data-component"
stix_id: "x-mitre-data-component--235b7491-2d2b-4617-9a52-3c0783680f71"
created: "2021-10-20T15:05:19.273Z"
modified: "2026-04-23T18:39:07.536Z"
version: "3.0"
domains:
  - "ics-attack"
  - "enterprise-attack"
  - "mobile-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0055"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0055"
    url: "https://attack.mitre.org/datacomponents/DC0055"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

To events where a file is opened or accessed, making its contents available to the requester. This includes reading, executing, or interacting with files by authorized or unauthorized entities. Examples include logging file access events (e.g., Windows Event ID 4663), monitoring file reads, and detecting unusual file access patterns. Examples: 

- File Read Operations: A user opens a sensitive document (e.g., financial_report.xlsx) on a shared drive.
- File Execution: A script or executable file is accessed and executed (e.g., malware.exe is run from a temporary directory).
- Unauthorized File Access: An unauthorized user attempts to access a protected configuration file (e.g., `/etc/passwd` on Linux or `System32` files on Windows).
- File Access Patterns: Bulk access to multiple files in a short time (e.g., mass access to documents on a file server).
- File Access via Network: Files on a network share are accessed remotely (e.g., logs of SMB file access).

- [[ws/mitre/data-components/DC0055-file-access-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
