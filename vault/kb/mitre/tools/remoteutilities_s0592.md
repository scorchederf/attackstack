---
title: "RemoteUtilities"
mitre_id: "S0592"
type: "tool"
stix_id: "tool--03c6e0ea-96d3-4b23-9afb-05055663cf4b"
created: "2021-03-18T14:57:34.628Z"
modified: "2025-04-25T14:45:11.980Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0592"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0592"
    url: "https://attack.mitre.org/software/S0592"
  - source_name: "Trend Micro Muddy Water March 2021"
    url: "https://www.trendmicro.com/en_us/research/21/c/earth-vetala---muddywater-continues-to-target-organizations-in-t.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "RemoteUtilities"
platforms:
  - "Windows"
techniques:
  - "T1083"
  - "T1105"
  - "T1113"
  - "T1218.007"
---

[[kb/mitre/tools/remoteutilities_s0592|RemoteUtilities]] is a legitimate remote administration tool that has been used by [MuddyWater](https://attack.mitre.org/groups/G0069) since at least 2021 for execution on target machines.([Trend Micro Muddy Water March 2021](https://www.trendmicro.com/en_us/research/21/c/earth-vetala---muddywater-continues-to-target-organizations-in-t.html))

- [[ws/mitre/tools/remoteutilities_s0592-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1218.007-msiexec|T1218.007 Msiexec]]

## References

- [Trend Micro Muddy Water March 2021](https://www.trendmicro.com/en_us/research/21/c/earth-vetala---muddywater-continues-to-target-organizations-in-t.html)
