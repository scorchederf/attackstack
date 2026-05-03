---
title: "spwebmember"
mitre_id: "S0227"
type: "tool"
stix_id: "tool--33b9e38f-103c-412d-bdcf-904a91fff1e4"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-04-25T14:45:16.528Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0227"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0227"
    url: "https://attack.mitre.org/software/S0227"
  - source_name: "spwebmember"
  - source_name: "NCC Group APT15 Alive and Strong"
    url: "https://research.nccgroup.com/2018/03/10/apt15-is-alive-and-strong-an-analysis-of-royalcli-and-royaldns/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "spwebmember"
platforms:
  - "Windows"
techniques:
  - "T1213.002"
---

[[kb/mitre/tools/spwebmember_s0227|spwebmember]] is a Microsoft SharePoint enumeration and data dumping tool written in .NET. ([NCC Group APT15 Alive and Strong](https://research.nccgroup.com/2018/03/10/apt15-is-alive-and-strong-an-analysis-of-royalcli-and-royaldns/))

- [[ws/mitre/tools/spwebmember_s0227-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1213.002-sharepoint|T1213.002 Sharepoint]]

## References

- [NCC Group APT15 Alive and Strong](https://research.nccgroup.com/2018/03/10/apt15-is-alive-and-strong-an-analysis-of-royalcli-and-royaldns/)
