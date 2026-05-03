---
title: "BITSAdmin"
mitre_id: "S0190"
type: "tool"
stix_id: "tool--64764dc6-a032-495f-8250-1e4c06bdc163"
created: "2018-04-18T17:59:24.739Z"
modified: "2026-04-17T14:09:31.571Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Edward Millington"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0190"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0190"
    url: "https://attack.mitre.org/software/S0190"
  - source_name: "Microsoft BITSAdmin"
    url: "https://msdn.microsoft.com/library/aa362813.aspx"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "BITSAdmin"
platforms:
  - "Windows"
techniques:
  - "T1048.003"
  - "T1105"
  - "T1197"
  - "T1570"
---

[[kb/mitre/tools/bitsadmin_s0190|BITSAdmin]] is a command line tool used to create and manage [[kb/mitre/techniques/T1197-bits-jobs|BITS Jobs]]. ([Microsoft BITSAdmin](https://msdn.microsoft.com/library/aa362813.aspx))

- [[ws/mitre/tools/bitsadmin_s0190-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1048.003-exfiltration-over-unencrypted-non-c2-protocol|T1048.003 Exfiltration Over Unencrypted Non-C2 Protocol]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1197-bits-jobs|T1197 BITS Jobs]]
- [[kb/mitre/techniques/T1570-lateral-tool-transfer|T1570 Lateral Tool Transfer]]

## References

- [Microsoft BITSAdmin](https://msdn.microsoft.com/library/aa362813.aspx)
