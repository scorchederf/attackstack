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
data_sources: []
data_components: []
tools:
  - "S0445"
---

Adversaries may attempt to discover group and permission settings. This information can help adversaries determine which user accounts and groups are available, the membership of users in particular groups, and which users and groups have elevated permissions.

Adversaries may attempt to discover group permission settings in many different ways. This data may provide the adversary with information about the compromised environment that can be used in follow-on activity and targeting.(Citation: CrowdStrike BloodHound April 2018)

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1069-permission-groups-discovery|T1069 Permission Groups Discovery]]

- [[ws/mitre/techniques/T1069-permission-groups-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1069](https://attack.mitre.org/techniques/T1069)
- [K8s Authorization Overview](https://kubernetes.io/docs/reference/access-authn-authz/authorization/)
- [CrowdStrike BloodHound April 2018](https://www.crowdstrike.com/blog/hidden-administrative-accounts-bloodhound-to-the-rescue/)
