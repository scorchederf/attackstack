---
title: "Peirates"
mitre_id: "S0683"
type: "tool"
stix_id: "tool--79dd477a-8226-4b3d-ad15-28623675f221"
created: "2022-02-08T16:11:38.528Z"
modified: "2025-04-16T20:38:52.924Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0683"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0683"
    url: "https://attack.mitre.org/software/S0683"
  - source_name: "Peirates GitHub"
    url: "https://github.com/inguardians/peirates"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/containers"
aliases:
  - "Peirates"
platforms:
  - "Containers"
techniques:
  - "T1046"
  - "T1078.004"
  - "T1528"
  - "T1530"
  - "T1550.001"
  - "T1552.005"
  - "T1552.007"
  - "T1609"
  - "T1610"
  - "T1611"
  - "T1613"
  - "T1619"
---

[[kb/mitre/tools/peirates_s0683|Peirates]] is a post-exploitation Kubernetes exploitation framework with a focus on gathering service account tokens for lateral movement and privilege escalation. The tool is written in GoLang and publicly available on GitHub.([Peirates GitHub](https://github.com/inguardians/peirates))

- [[ws/mitre/tools/peirates_s0683-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]
- [[kb/mitre/techniques/T1078.004-cloud-accounts|T1078.004 Cloud Accounts]]
- [[kb/mitre/techniques/T1528-steal-application-access-token|T1528 Steal Application Access Token]]
- [[kb/mitre/techniques/T1530-data-from-cloud-storage|T1530 Data from Cloud Storage]]
- [[kb/mitre/techniques/T1550.001-application-access-token|T1550.001 Application Access Token]]
- [[kb/mitre/techniques/T1552.005-cloud-instance-metadata-api|T1552.005 Cloud Instance Metadata API]]
- [[kb/mitre/techniques/T1552.007-container-api|T1552.007 Container API]]
- [[kb/mitre/techniques/T1609-container-administration-command|T1609 Container Administration Command]]
- [[kb/mitre/techniques/T1610-deploy-container|T1610 Deploy Container]]
- [[kb/mitre/techniques/T1611-escape-to-host|T1611 Escape to Host]]
- [[kb/mitre/techniques/T1613-container-and-resource-discovery|T1613 Container and Resource Discovery]]
- [[kb/mitre/techniques/T1619-cloud-storage-object-discovery|T1619 Cloud Storage Object Discovery]]

## References

- [Peirates GitHub](https://github.com/inguardians/peirates)
