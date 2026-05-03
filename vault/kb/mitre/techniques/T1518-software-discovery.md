---
title: "Software Discovery"
mitre_id: "T1518"
type: "technique"
stix_id: "attack-pattern--e3b6daca-e963-4a69-aee6-ed4fd653ad58"
created: "2019-09-16T17:52:44.147Z"
modified: "2025-10-24T17:49:31.671Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1518"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1518"
    url: "https://attack.mitre.org/techniques/T1518"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0038"
  - "DC0064"
  - "DC0083"
tools:
  - "S1063"
  - "S0363"
  - "S0108"
  - "S1091"
  - "S0445"
  - "S0692"
  - "S0057"
---

Adversaries may attempt to get a listing of software and software versions that are installed on a system or in a cloud environment. Adversaries may use the information from [[kb/mitre/techniques/T1518-software-discovery|Software Discovery]] during automated discovery to shape follow-on behaviors, including whether or not the adversary fully infects the target and/or attempts specific actions.

Such software may be deployed widely across the environment for configuration management or security reasons, such as [[kb/mitre/techniques/T1072-software-deployment-tools|Software Deployment Tools]], and may allow adversaries broad access to infect devices or move laterally.

Adversaries may attempt to enumerate software for a variety of reasons, such as figuring out what security measures are present or if the compromised system has a version of software that is vulnerable to [[kb/mitre/techniques/T1068-exploitation-for-privilege-escalation|Exploitation for Privilege Escalation]].

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1518-software-discovery|T1518 Software Discovery]]

- [[ws/mitre/techniques/T1518-software-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/netsh_s0108|netsh (S0108)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/tasklist_s0057|Tasklist (S0057)]]

## Detection

- [DET0392 Multi-Platform Software Discovery Behavior Chain](https://attack.mitre.org/detectionstrategies/DET0392)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0083-cloud-service-enumeration|DC0083 Cloud Service Enumeration]]

## References

None.
