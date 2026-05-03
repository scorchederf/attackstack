---
title: "Ruler"
mitre_id: "S0358"
type: "tool"
stix_id: "tool--90ac9266-68ce-46f2-b24f-5eb3b2a8ea38"
created: "2019-02-04T18:27:00.501Z"
modified: "2025-04-25T14:45:22.953Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0358"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0358"
    url: "https://attack.mitre.org/software/S0358"
  - source_name: "SensePost Ruler GitHub"
    url: "https://github.com/sensepost/ruler"
  - source_name: "SensePost NotRuler"
    url: "https://github.com/sensepost/notruler"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/office-suite"
  - "os/windows"
aliases:
  - "Ruler"
platforms:
  - "Windows"
  - "Office Suite"
techniques:
  - "T1087.003"
  - "T1137.003"
  - "T1137.004"
  - "T1137.005"
---

[[kb/mitre/tools/ruler_s0358|Ruler]] is a tool to abuse Microsoft Exchange services. It is publicly available on GitHub and the tool is executed via the command line. The creators of [[kb/mitre/tools/ruler_s0358|Ruler]] have also released a defensive tool, NotRuler, to detect its usage.([SensePost Ruler GitHub](https://github.com/sensepost/ruler))([SensePost NotRuler](https://github.com/sensepost/notruler))

- [[ws/mitre/tools/ruler_s0358-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1087.003-email-account|T1087.003 Email Account]]
- [[kb/mitre/techniques/T1137.003-outlook-forms|T1137.003 Outlook Forms]]
- [[kb/mitre/techniques/T1137.004-outlook-home-page|T1137.004 Outlook Home Page]]
- [[kb/mitre/techniques/T1137.005-outlook-rules|T1137.005 Outlook Rules]]

## References

- [SensePost Ruler GitHub](https://github.com/sensepost/ruler)
- [SensePost NotRuler](https://github.com/sensepost/notruler)
