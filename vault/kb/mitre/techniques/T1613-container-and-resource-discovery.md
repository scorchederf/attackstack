---
title: "Container and Resource Discovery"
mitre_id: "T1613"
type: "technique"
stix_id: "attack-pattern--0470e792-32f8-46b0-a351-652bc35e9336"
created: "2021-03-31T14:26:00.848Z"
modified: "2025-10-24T17:48:20.661Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Vishwas Manral, McAfee"
  - "Center for Threat-Informed Defense (CTID)"
  - "Yossi Weizman, Azure Defender Research Team"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1613"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1613"
    url: "https://attack.mitre.org/techniques/T1613"
  - source_name: "Docker API"
    url: "https://docs.docker.com/engine/api/v1.41/"
  - source_name: "Kubernetes API"
    url: "https://kubernetes.io/docs/concepts/overview/kubernetes-api/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Containers"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0037"
  - "DC0091"
tools:
  - "S0683"
---

Adversaries may attempt to discover containers and other resources that are available within a containers environment. Other resources may include images, deployments, pods, nodes, and other information such as the status of a cluster.

These resources can be viewed within web applications such as the Kubernetes dashboard or can be queried via the Docker and Kubernetes APIs.([Docker API](https://docs.docker.com/engine/api/v1.41/))([Kubernetes API](https://kubernetes.io/docs/concepts/overview/kubernetes-api/)) In Docker, logs may leak information about the environment, such as the environment’s configuration, which services are available, and what cloud provider the victim may be utilizing. The discovery of these resources may inform an adversary’s next steps in the environment, such as how to perform lateral movement and which methods to utilize for execution. 

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1613-container-and-resource-discovery|T1613 Container and Resource Discovery]]

- [[ws/mitre/techniques/T1613-container-and-resource-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]

## Detection

- [DET0490 Detection Strategy for Container and Resource Discovery](https://attack.mitre.org/detectionstrategies/DET0490)

## Data Components

- [[kb/mitre/data-components/DC0037-pod-enumeration|DC0037 Pod Enumeration]]
- [[kb/mitre/data-components/DC0091-container-enumeration|DC0091 Container Enumeration]]

## References

- [Docker API](https://docs.docker.com/engine/api/v1.41/)
- [Kubernetes API](https://kubernetes.io/docs/concepts/overview/kubernetes-api/)
