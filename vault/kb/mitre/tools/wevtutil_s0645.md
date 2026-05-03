---
title: "Wevtutil"
mitre_id: "S0645"
type: "tool"
stix_id: "tool--f91162cc-1686-4ff8-8115-bf3f61a4cc7a"
created: "2021-09-14T21:45:30.280Z"
modified: "2026-04-17T14:19:59.238Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "Viren Chaudhari, Qualys"
  - "Harshal Tupsamudre, Qualys"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0645"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0645"
    url: "https://attack.mitre.org/software/S0645"
  - source_name: "Wevtutil Microsoft Documentation"
    url: "https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "Wevtutil"
platforms:
  - "Windows"
techniques:
  - "T1005"
  - "T1685.001"
  - "T1685.005"
---

[[kb/mitre/tools/wevtutil_s0645|Wevtutil]] is a Windows command-line utility that enables administrators to retrieve information about event logs and publishers.([Wevtutil Microsoft Documentation](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil))

- [[ws/mitre/tools/wevtutil_s0645-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1685.001-disable-or-modify-windows-event-log|T1685.001 Disable or Modify Windows Event Log]]
- [[kb/mitre/techniques/T1685.005-clear-windows-event-logs|T1685.005 Clear Windows Event Logs]]

## References

- [Wevtutil Microsoft Documentation](https://docs.microsoft.com/en-us/windows-server/administration/windows-commands/wevtutil)
