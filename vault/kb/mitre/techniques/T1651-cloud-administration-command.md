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
data_sources: []
data_components: []
tools:
  - "S0677"
  - "S1091"
---

Adversaries may abuse cloud management services to execute commands within virtual machines. Resources such as AWS Systems Manager, Azure RunCommand, and Runbooks allow users to remotely run scripts in virtual machines by leveraging installed virtual machine agents. (Citation: AWS Systems Manager Run Command)(Citation: Microsoft Run Command)

If an adversary gains administrative access to a cloud environment, they may be able to abuse cloud management services to execute commands in the environment’s virtual machines. Additionally, an adversary that compromises a service provider or delegated administrator account may similarly be able to leverage a [Trusted Relationship](https://attack.mitre.org/techniques/T1199) to execute commands in connected virtual machines.(Citation: MSTIC Nobelium Oct 2021)

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1651-cloud-administration-command|T1651 Cloud Administration Command]]

- [[ws/mitre/techniques/T1651-cloud-administration-command-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1651](https://attack.mitre.org/techniques/T1651)
- [AWS Systems Manager Run Command](https://docs.aws.amazon.com/systems-manager/latest/userguide/run-command.html)
- [MSTIC Nobelium Oct 2021](https://www.microsoft.com/security/blog/2021/10/25/nobelium-targeting-delegated-administrative-privileges-to-facilitate-broader-attacks/)
- [Microsoft Run Command](https://learn.microsoft.com/en-us/azure/virtual-machines/run-command-overview)
