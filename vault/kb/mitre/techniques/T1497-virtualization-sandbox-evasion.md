---
title: "Virtualization/Sandbox Evasion"
mitre_id: "T1497"
type: "technique"
stix_id: "attack-pattern--82caa33e-d11a-433a-94ea-9b5a5fbef81d"
created: "2019-04-17T22:22:24.505Z"
modified: "2026-04-15T22:52:12.932Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Deloitte Threat Library Team"
  - "Sunny Neo"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1497"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1497"
    url: "https://attack.mitre.org/techniques/T1497"
  - source_name: "Unit 42 Pirpi July 2015"
    url: "https://unit42.paloaltonetworks.com/ups-observations-on-cve-2015-3113-prior-zero-days-and-the-pirpi-payload/"
  - source_name: "Deloitte Environment Awareness"
    url: "https://drive.google.com/file/d/1t0jn3xr4ff2fR30oQAUn_RsWSnMpOAQc/edit"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
  - "TA0007"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0032"
  - "DC0064"
tools:
  - "S1087"
  - "S1063"
  - "S0527"
  - "S9003"
  - "S0192"
  - "S0332"
---

Adversaries may employ various means to detect and avoid virtualization and analysis environments. This may include changing behaviors based on the results of checks for the presence of artifacts indicative of a virtual machine environment (VME) or sandbox. If the adversary detects a VME, they may alter their malware to disengage from the victim or conceal the core functions of the implant. They may also search for VME artifacts before dropping secondary or additional payloads. Adversaries may use the information learned from [[kb/mitre/techniques/T1497-virtualization-sandbox-evasion|Virtualization/Sandbox Evasion]] during automated discovery to shape follow-on behaviors.([Deloitte Environment Awareness](https://drive.google.com/file/d/1t0jn3xr4ff2fR30oQAUn_RsWSnMpOAQc/edit))

Adversaries may use several methods to accomplish [[kb/mitre/techniques/T1497-virtualization-sandbox-evasion|Virtualization/Sandbox Evasion]] such as checking for security monitoring tools (e.g., Sysinternals, Wireshark, etc.) or other system artifacts associated with analysis or virtualization. Adversaries may also check for legitimate user activity to help determine if it is in an analysis environment. Additional methods include use of sleep timers or loops within malware code to avoid operating within a temporary sandbox.([Unit 42 Pirpi July 2015](https://unit42.paloaltonetworks.com/ups-observations-on-cve-2015-3113-prior-zero-days-and-the-pirpi-payload/))



**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]], [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1497-virtualization-sandbox-evasion|T1497 Virtualization/Sandbox Evasion]]

- [[ws/mitre/techniques/T1497-virtualization-sandbox-evasion-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader (S0527)]]
- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]

## Detection

- [DET0046 Detection Strategy for T1497 Virtualization/Sandbox Evasion](https://attack.mitre.org/detectionstrategies/DET0046)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Unit 42 Pirpi July 2015](https://unit42.paloaltonetworks.com/ups-observations-on-cve-2015-3113-prior-zero-days-and-the-pirpi-payload/)
- [Deloitte Environment Awareness](https://drive.google.com/file/d/1t0jn3xr4ff2fR30oQAUn_RsWSnMpOAQc/edit)
