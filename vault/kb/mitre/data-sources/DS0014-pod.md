---
title: "Pod"
mitre_id: "DS0014"
type: "data-source"
stix_id: "x-mitre-data-source--06bb1e05-533b-4de3-ae87-9b99910465cf"
created: "2021-10-20T15:05:19.272Z"
modified: "2025-10-21T15:10:28.402Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Center for Threat-Informed Defense (CTID)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datasources/DS0014"
external_references:
  - source_name: "mitre-attack"
    external_id: "DS0014"
    url: "https://attack.mitre.org/datasources/DS0014"
  - source_name: "Kube Kubectl"
    url: "https://kubernetes.io/docs/reference/kubectl/kubectl/"
  - source_name: "Kube Pod"
    url: "https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.19/#pod-v1-core"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-source"
  - "status/deprecated"
data_components: []
---

A single unit of shared resources within a cluster, comprised of one or more containers([Kube Kubectl](https://kubernetes.io/docs/reference/kubectl/kubectl/))([Kube Pod](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.19/#pod-v1-core))

- [[ws/mitre/data-sources/DS0014-pod-note|Note does not exist, click to create]]

## Data Components

- DS0014 Pod

## References

- [Kube Kubectl](https://kubernetes.io/docs/reference/kubectl/kubectl/)
- [Kube Pod](https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.19/#pod-v1-core)
