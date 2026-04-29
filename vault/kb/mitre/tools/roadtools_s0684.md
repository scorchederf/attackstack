---
title: "ROADTools"
mitre_id: "S0684"
type: "tool"
stix_id: "tool--6dbdc657-d8e0-4f2f-909b-7251b3e72c6d"
created: "2022-02-18T13:29:23.577Z"
modified: "2024-09-16T17:02:37.377Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0684"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/identity-provider"
aliases:
  - "ROADTools"
platforms:
  - "Identity Provider"
techniques:
  - "T1018"
  - "T1069.003"
  - "T1078.004"
  - "T1087.004"
  - "T1119"
  - "T1526"
---

[ROADTools](https://attack.mitre.org/software/S0684) is a framework for enumerating Azure Active Directory environments. The tool is written in Python and publicly available on GitHub.(Citation: ROADtools Github)

- [[ws/mitre/tools/roadtools_s0684-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1018-remote-system-discovery|T1018 Remote System Discovery]]
- [[kb/mitre/techniques/T1069.003-cloud-groups|T1069.003 Cloud Groups]]
- [[kb/mitre/techniques/T1078.004-cloud-accounts|T1078.004 Cloud Accounts]]
- [[kb/mitre/techniques/T1087.004-cloud-account|T1087.004 Cloud Account]]
- [[kb/mitre/techniques/T1119-automated-collection|T1119 Automated Collection]]
- [[kb/mitre/techniques/T1526-cloud-service-discovery|T1526 Cloud Service Discovery]]

## References

- [mitre-attack S0684](https://attack.mitre.org/software/S0684)
- [ROADtools Github](https://github.com/dirkjanm/ROADtools)
