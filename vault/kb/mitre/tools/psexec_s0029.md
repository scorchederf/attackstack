---
title: "PsExec"
mitre_id: "S0029"
type: "tool"
stix_id: "tool--ff6caf67-ea1f-4895-b80e-4bb0fc31c6db"
created: "2017-05-31T21:32:21.771Z"
modified: "2024-09-25T20:31:21.768Z"
version: "1.7"
domains:
  - "enterprise-attack"
contributors:
  - "Janantha Marasinghe"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0029"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0029"
    url: "https://attack.mitre.org/software/S0029"
  - source_name: "SANS PsExec"
    url: "https://www.sans.org/blog/protecting-privileged-domain-accounts-psexec-deep-dive/"
  - source_name: "Russinovich Sysinternals"
    url: "https://technet.microsoft.com/en-us/sysinternals/bb897553.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "PsExec"
platforms:
  - "Windows"
techniques:
  - "T1021.002"
  - "T1136.002"
  - "T1543.003"
  - "T1569.002"
  - "T1570"
---

[[kb/mitre/tools/psexec_s0029|PsExec]] is a free Microsoft tool that can be used to execute a program on another computer. It is used by IT administrators and attackers.([Russinovich Sysinternals](https://technet.microsoft.com/en-us/sysinternals/bb897553.aspx))([SANS PsExec](https://www.sans.org/blog/protecting-privileged-domain-accounts-psexec-deep-dive/))

- [[ws/mitre/tools/psexec_s0029-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1021.002-smb-windows-admin-shares|T1021.002 SMB/Windows Admin Shares]]
- [[kb/mitre/techniques/T1136.002-domain-account|T1136.002 Domain Account]]
- [[kb/mitre/techniques/T1543.003-windows-service|T1543.003 Windows Service]]
- [[kb/mitre/techniques/T1569.002-service-execution|T1569.002 Service Execution]]
- [[kb/mitre/techniques/T1570-lateral-tool-transfer|T1570 Lateral Tool Transfer]]

## References

- [SANS PsExec](https://www.sans.org/blog/protecting-privileged-domain-accounts-psexec-deep-dive/)
- [Russinovich Sysinternals](https://technet.microsoft.com/en-us/sysinternals/bb897553.aspx)
