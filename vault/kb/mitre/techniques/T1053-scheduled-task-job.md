---
title: "Scheduled Task/Job"
mitre_id: "T1053"
type: "technique"
stix_id: "attack-pattern--35dd844a-b219-4e2b-a6bb-efa9a75995a9"
created: "2017-05-31T21:30:46.977Z"
modified: "2026-04-06T13:58:22.807Z"
version: "2.5"
domains:
  - "enterprise-attack"
contributors:
  - "Prashant Verma, Paladion"
  - "Leo Loobeek, @leoloobeek"
  - "Travis Smith, Tripwire"
  - "Alain Homewood, Insomnia Security"
  - "Andrew Northern, @ex_raritas"
  - "Bryan Campbell, @bry_campbell"
  - "Zachary Abzug, @ZackDoesML"
  - "Selena Larson, @selenalarson"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1053"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/execution"
  - "tactic/persistence"
  - "tactic/privilege-escalation"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
  - "TA0003"
  - "TA0004"
platforms:
  - "Containers"
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
data_sources: []
data_components: []
tools: []
---

Adversaries may abuse task scheduling functionality to facilitate initial or recurring execution of malicious code. Utilities exist within all major operating systems to schedule programs or scripts to be executed at a specified date and time. A task can also be scheduled on a remote system, provided the proper authentication is met (ex: RPC and file and printer sharing in Windows environments). Scheduling a task on a remote system typically may require being a member of an admin or otherwise privileged group on the remote system.(Citation: TechNet Task Scheduler Security)

Adversaries may use task scheduling to execute programs at system startup or on a scheduled basis for persistence. These mechanisms can also be abused to run a process under the context of a specified account (such as one with elevated permissions/privileges). Similar to [System Binary Proxy Execution](https://attack.mitre.org/techniques/T1218), adversaries have also abused task scheduling to potentially mask one-time execution under a trusted system process.(Citation: ProofPoint Serpent)

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]], [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1053-scheduled-task-job|T1053 Scheduled Task/Job]]

- ![[ws/mitre/techniques/T1053-scheduled-task-job-note|Note]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1053](https://attack.mitre.org/techniques/T1053)
- [ProofPoint Serpent](https://www.proofpoint.com/us/blog/threat-insight/serpent-no-swiping-new-backdoor-targets-french-entities-unique-attack-chain)
- [TechNet Task Scheduler Security](https://technet.microsoft.com/en-us/library/cc785125.aspx)
