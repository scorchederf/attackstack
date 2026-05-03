---
title: "Cloud Administration Command"
mitre_id: "T1651"
type: "technique"
stix_id: "attack-pattern--d94b3ae9-8059-4989-8e9f-ea0f601f80a7"
created: "2023-03-13T15:26:11.741Z"
modified: "2025-04-15T19:59:13.081Z"
version: "2.1"
domains:
  - "enterprise-attack"
contributors:
  - "Cisco"
  - "Nichols Jasper"
  - "Jared Wilson"
  - "Caio Silva"
  - "Adrien Bataille"
  - "Anders Vejlby"
  - "Nader Zaveri"
  - "Tamir Yehuda"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1651"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1651"
    url: "https://attack.mitre.org/techniques/T1651"
  - source_name: "AWS Systems Manager Run Command"
    url: "https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html"
  - source_name: "MSTIC Nobelium Oct 2021"
    url: "https://www.microsoft.com/security/blog/2021/10/25/nobelium-targeting-delegated-administrative-privileges-to-facilitate-broader-attacks/"
  - source_name: "Microsoft Run Command"
    url: "https://learn.microsoft.com/en-us/azure/virtual-machines/run-command-overview"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "IaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0029"
  - "DC0032"
  - "DC0064"
tools:
  - "S0677"
  - "S1091"
---

Adversaries may abuse cloud management services to execute commands within virtual machines. Resources such as AWS Systems Manager, Azure RunCommand, and Runbooks allow users to remotely run scripts in virtual machines by leveraging installed virtual machine agents. ([AWS Systems Manager Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html))([Microsoft Run Command](https://learn.microsoft.com/en-us/azure/virtual-machines/run-command-overview))

If an adversary gains administrative access to a cloud environment, they may be able to abuse cloud management services to execute commands in the environment’s virtual machines. Additionally, an adversary that compromises a service provider or delegated administrator account may similarly be able to leverage a [[kb/mitre/techniques/T1199-trusted-relationship|Trusted Relationship]] to execute commands in connected virtual machines.([MSTIC Nobelium Oct 2021](https://www.microsoft.com/security/blog/2021/10/25/nobelium-targeting-delegated-administrative-privileges-to-facilitate-broader-attacks/))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1651-cloud-administration-command|T1651 Cloud Administration Command]]

- [[ws/mitre/techniques/T1651-cloud-administration-command-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]

## Detection

- [DET0545 Detection Strategy for Cloud Administration Command](https://attack.mitre.org/detectionstrategies/DET0545)

## Data Components

- [[kb/mitre/data-components/DC0029-script-execution|DC0029 Script Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [AWS Systems Manager Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html)
- [MSTIC Nobelium Oct 2021](https://www.microsoft.com/security/blog/2021/10/25/nobelium-targeting-delegated-administrative-privileges-to-facilitate-broader-attacks/)
- [Microsoft Run Command](https://learn.microsoft.com/en-us/azure/virtual-machines/run-command-overview)
