---
title: "Create or Modify System Process"
mitre_id: "T1543"
type: "technique"
stix_id: "attack-pattern--106c0cf6-bf73-4601-9aa8-0945c2715ec5"
created: "2020-01-10T16:03:18.865Z"
modified: "2025-10-24T17:48:24.896Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1543"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1543"
    url: "https://attack.mitre.org/techniques/T1543"
  - source_name: "AppleDocs Launch Agent Daemons"
    url: "https://developer.apple.com/library/content/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html"
  - source_name: "TechNet Services"
    url: "https://technet.microsoft.com/en-us/library/cc772408.aspx"
  - source_name: "OSX Malware Detection"
    url: "https://papers.put.as/papers/macosx/2016/RSA_OSX_Malware.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/persistence"
  - "tactic/privilege-escalation"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
  - "TA0004"
platforms:
  - "Containers"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0060"
  - "DC0061"
  - "DC0063"
  - "DC0064"
  - "DC0072"
tools:
  - "S0363"
  - "S0194"
  - "S0029"
  - "S0192"
  - "S0332"
  - "S0692"
---

Adversaries may create or modify system-level processes to repeatedly execute malicious payloads as part of persistence. When operating systems boot up, they can start processes that perform background system functions. On Windows and Linux, these system processes are referred to as services.([TechNet Services](https://technet.microsoft.com/en-us/library/cc772408.aspx)) On macOS, launchd processes known as [[kb/mitre/techniques/T1543.004-launch-daemon|Launch Daemon]] and [[kb/mitre/techniques/T1543.001-launch-agent|Launch Agent]] are run to finish system initialization and load user specific parameters.([AppleDocs Launch Agent Daemons](https://developer.apple.com/library/content/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html)) 

Adversaries may install new services, daemons, or agents that can be configured to execute at startup or a repeatable interval in order to establish persistence. Similarly, adversaries may modify existing services, daemons, or agents to achieve the same effect.  

Services, daemons, or agents may be created with administrator privileges but executed under root/SYSTEM privileges. Adversaries may leverage this functionality to create or modify system processes in order to escalate privileges.([OSX Malware Detection](https://papers.put.as/papers/macosx/2016/RSA_OSX_Malware.pdf))  

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1543-create-or-modify-system-process|T1543 Create or Modify System Process]]

- [[ws/mitre/techniques/T1543-create-or-modify-system-process-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/psexec_s0029|PsExec (S0029)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0571 Detection of System Process Creation or Modification Across Platforms](https://attack.mitre.org/detectionstrategies/DET0571)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0060-service-creation|DC0060 Service Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0072-container-creation|DC0072 Container Creation]]

## References

- [AppleDocs Launch Agent Daemons](https://developer.apple.com/library/content/documentation/MacOSX/Conceptual/BPSystemStartup/Chapters/CreatingLaunchdJobs.html)
- [TechNet Services](https://technet.microsoft.com/en-us/library/cc772408.aspx)
- [OSX Malware Detection](https://papers.put.as/papers/macosx/2016/RSA_OSX_Malware.pdf)
