---
title: "System Binary Proxy Execution"
mitre_id: "T1218"
type: "technique"
stix_id: "attack-pattern--457c7820-d331-465a-915e-42f85500ccc4"
created: "2018-04-18T17:59:24.739Z"
modified: "2026-04-15T22:37:10.607Z"
version: "4.0"
domains:
  - "enterprise-attack"
contributors:
  - "Hans Christoffer Gaardl\u00f8s"
  - "Nishan Maharjan, @loki248"
  - "Praetorian"
  - "Wes Hurd"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1218"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1218"
    url: "https://attack.mitre.org/techniques/T1218"
  - source_name: "GTFO split"
    url: "https://gtfobins.github.io/gtfobins/split/"
  - source_name: "LOLBAS Project"
    url: "https://github.com/LOLBAS-Project/LOLBAS#criteria"
  - source_name: "split man page"
    url: "https://man7.org/linux/man-pages/man1/split.1.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0082"
tools:
  - "S1155"
  - "S0250"
  - "S1050"
  - "S0592"
---

Adversaries may bypass process and/or signature-based defenses by proxying execution of malicious content with signed, or otherwise trusted, binaries. Binaries used in this technique are often Microsoft-signed files, indicating that they have been either downloaded from Microsoft or are already native in the operating system.([LOLBAS Project](https://github.com/LOLBAS-Project/LOLBAS#criteria)) Binaries signed with trusted digital certificates can typically execute on Windows systems protected by digital signature validation. Several Microsoft signed binaries that are default on Windows installations can be used to proxy execution of other files or commands.

Similarly, on Linux systems adversaries may abuse trusted binaries such as `split` to proxy execution of malicious commands.([split man page](https://man7.org/linux/man-pages/man1/split.1.html))([GTFO split](https://gtfobins.github.io/gtfobins/split/))

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1218-system-binary-proxy-execution|T1218 System Binary Proxy Execution]]

- [[ws/mitre/techniques/T1218-system-binary-proxy-execution-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/covenant_s1155|Covenant (S1155)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/remoteutilities_s0592|RemoteUtilities (S0592)]]

## Detection

- [DET0081 Detection of Proxy Execution via Trusted Signed Binaries Across Platforms](https://attack.mitre.org/detectionstrategies/DET0081)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [GTFO split](https://gtfobins.github.io/gtfobins/split/)
- [LOLBAS Project](https://github.com/LOLBAS-Project/LOLBAS#criteria)
- [split man page](https://man7.org/linux/man-pages/man1/split.1.html)
