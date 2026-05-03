---
title: "Application Layer Protocol"
mitre_id: "T1071"
type: "technique"
stix_id: "attack-pattern--355be19c-ffc9-46d5-8d50-d6a036c675b6"
created: "2017-05-31T21:30:56.776Z"
modified: "2025-10-24T17:48:38.368Z"
version: "2.4"
domains:
  - "enterprise-attack"
contributors:
  - "Duane Michael"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1071"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1071"
    url: "https://attack.mitre.org/techniques/T1071"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
  - source_name: "Mandiant APT29 Eye Spy Email Nov 22"
    url: "https://www.mandiant.com/resources/blog/unc3524-eye-spy-email"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/command-and-control"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0011"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
  - "Network Devices"
  - "ESXi"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0064"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools:
  - "S1063"
  - "S0465"
  - "S1155"
  - "S0527"
  - "S0695"
  - "S0363"
  - "S9003"
  - "S1144"
  - "S0250"
  - "S0500"
  - "S0699"
  - "S0594"
  - "S1050"
  - "S0378"
  - "S0192"
  - "S1209"
  - "S0445"
  - "S0633"
---

Adversaries may communicate using OSI application layer protocols to avoid detection/network filtering by blending in with existing traffic. Commands to the remote system, and often the results of those commands, will be embedded within the protocol traffic between the client and server. 

Adversaries may utilize many different protocols, including those used for web browsing, transferring files, electronic mail, DNS, or publishing/subscribing. For connections that occur internally within an enclave (such as those between a proxy or pivot node and other nodes), commonly used protocols are SMB, SSH, or RDP.([Mandiant APT29 Eye Spy Email Nov 22](https://www.mandiant.com/resources/blog/unc3524-eye-spy-email)) 

**Tactics:** [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1071-application-layer-protocol|T1071 Application Layer Protocol]]

- [[ws/mitre/techniques/T1071-application-layer-protocol-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/carrotball_s0465|CARROTBALL (S0465)]]
- [[kb/mitre/tools/covenant_s1155|Covenant (S1155)]]
- [[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader (S0527)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]
- [[kb/mitre/tools/frp_s1144|FRP (S1144)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/mcmd_s0500|MCMD (S0500)]]
- [[kb/mitre/tools/mythic_s0699|Mythic (S0699)]]
- [[kb/mitre/tools/out1_s0594|Out1 (S0594)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quick_assist_s1209|Quick Assist (S1209)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/sliver_s0633|Sliver (S0633)]]

## Detection

- [DET0444 Detection of Command and Control Over Application Layer Protocols](https://attack.mitre.org/detectionstrategies/DET0444)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Mandiant APT29 Eye Spy Email Nov 22](https://www.mandiant.com/resources/blog/unc3524-eye-spy-email)
