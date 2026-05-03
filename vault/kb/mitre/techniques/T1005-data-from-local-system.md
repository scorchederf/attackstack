---
title: "Data from Local System"
mitre_id: "T1005"
type: "technique"
stix_id: "attack-pattern--3c4a2599-71ee-4405-ba1e-0e28414b4bc5"
created: "2017-05-31T21:30:20.537Z"
modified: "2025-10-24T17:48:40.839Z"
version: "1.8"
domains:
  - "enterprise-attack"
contributors:
  - "William Cain"
  - "Austin Clark, @c2defense"
  - "Liran Ravich, CardinalOps"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1005"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1005"
    url: "https://attack.mitre.org/techniques/T1005"
  - source_name: "show_run_config_cmd_cisco"
    url: "https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref/show_protocols_through_showmon.html#wp2760878733"
  - source_name: "Mandiant APT41 Global Intrusion"
    url: "https://www.mandiant.com/resources/apt41-initiates-global-intrusion-campaign-using-multiple-exploits"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0055"
  - "DC0064"
tools:
  - "S1063"
  - "S0404"
  - "S0193"
  - "S0250"
  - "S0500"
  - "S1131"
  - "S0594"
  - "S1050"
  - "S0194"
  - "S0262"
  - "S9009"
  - "S0645"
---

Adversaries may search local system sources, such as file systems, configuration files, local databases, virtual machine files, or process memory, to find files of interest and sensitive data prior to Exfiltration.

Adversaries may do this using a [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|Command and Scripting Interpreter]], such as [[kb/mitre/tools/cmd_s0106|cmd]] as well as a [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]], which have functionality to interact with the file system to gather information.([show_run_config_cmd_cisco](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref/show_protocols_through_showmon.html#wp2760878733)) Adversaries may also use [[kb/mitre/techniques/T1119-automated-collection|Automated Collection]] on the local system.


**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]

- [[ws/mitre/techniques/T1005-data-from-local-system-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/esentutl_s0404|esentutl (S0404)]]
- [[kb/mitre/tools/forfiles_s0193|Forfiles (S0193)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/mcmd_s0500|MCMD (S0500)]]
- [[kb/mitre/tools/nppspy_s1131|NPPSPY (S1131)]]
- [[kb/mitre/tools/out1_s0594|Out1 (S0594)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]
- [[kb/mitre/tools/wevtutil_s0645|Wevtutil (S0645)]]

## Detection

- [DET0380 Detection of Local Data Collection Prior to Exfiltration](https://attack.mitre.org/detectionstrategies/DET0380)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [show_run_config_cmd_cisco](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/cf_command_ref/show_protocols_through_showmon.html#wp2760878733)
