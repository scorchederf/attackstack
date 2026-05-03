---
title: "Permission Groups Discovery"
mitre_id: "T1069"
type: "technique"
stix_id: "attack-pattern--15dbf668-795c-41e6-8219-f0447c0e64ce"
created: "2017-05-31T21:30:55.471Z"
modified: "2025-10-24T17:48:26.378Z"
version: "2.6"
domains:
  - "enterprise-attack"
contributors:
  - "Daniel Prizmant, Palo Alto Networks"
  - "Yuval Avrahami, Palo Alto Networks"
  - "Microsoft Threat Intelligence Center (MSTIC)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1069"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1069"
    url: "https://attack.mitre.org/techniques/T1069"
  - source_name: "K8s Authorization Overview"
    url: "https://kubernetes.io/docs/reference/access-authn-authz/authorization/"
  - source_name: "CrowdStrike BloodHound April 2018"
    url: "https://www.crowdstrike.com/blog/hidden-administrative-accounts-bloodhound-to-the-rescue/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/iaas"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Containers"
  - "IaaS"
  - "Identity Provider"
  - "Linux"
  - "macOS"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0064"
tools:
  - "S0677"
  - "S0552"
  - "S0521"
  - "S1063"
  - "S0488"
  - "S0105"
  - "S0039"
  - "S1091"
  - "S0378"
  - "S0684"
  - "S0445"
  - "S0692"
---

Adversaries may attempt to discover group and permission settings. This information can help adversaries determine which user accounts and groups are available, the membership of users in particular groups, and which users and groups have elevated permissions.

Adversaries may attempt to discover group permission settings in many different ways. This data may provide the adversary with information about the compromised environment that can be used in follow-on activity and targeting.([CrowdStrike BloodHound April 2018](https://www.crowdstrike.com/blog/hidden-administrative-accounts-bloodhound-to-the-rescue/))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1069-permission-groups-discovery|T1069 Permission Groups Discovery]]

- [[ws/mitre/techniques/T1069-permission-groups-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/adfind_s0552|AdFind (S0552)]]
- [[kb/mitre/tools/bloodhound_s0521|BloodHound (S0521)]]
- [[kb/mitre/tools/brute_ratel_c4_s1063|Brute Ratel C4 (S1063)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/dsquery_s0105|dsquery (S0105)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/roadtools_s0684|ROADTools (S0684)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0179 Behavioral Detection of Permission Groups Discovery](https://attack.mitre.org/detectionstrategies/DET0179)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [CrowdStrike BloodHound April 2018](https://www.crowdstrike.com/blog/hidden-administrative-accounts-bloodhound-to-the-rescue/)
