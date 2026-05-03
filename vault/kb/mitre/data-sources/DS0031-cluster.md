---
title: "Cluster"
mitre_id: "DS0031"
type: "data-source"
stix_id: "x-mitre-data-source--c3af32ff-65c5-4ea8-912a-fb4a85197239"
created: "2021-10-20T15:05:19.274Z"
modified: "2025-04-18T15:23:44.367Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Center for Threat-Informed Defense (CTID)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datasources/DS0031"
external_references:
  - source_name: "mitre-attack"
    external_id: "DS0031"
    url: "https://attack.mitre.org/datasources/DS0031"
  - source_name: "Kube Cluster Admin"
    url: "https://kubernetes.io/docs/concepts/cluster-administration/"
  - source_name: "Kube Cluster Info"
    url: "https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands#cluster-info"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-source"
  - "status/deprecated"
data_components: []
---

A set of containerized computing resources that are managed together but have separate nodes to execute various tasks and/or applications([Kube Cluster Admin](https://kubernetes.io/docs/concepts/cluster-administration/))([Kube Cluster Info](https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands#cluster-info))

- [[ws/mitre/data-sources/DS0031-cluster-note|Note does not exist, click to create]]

## Data Components

- DS0031 Cluster

## References

- [Kube Cluster Admin](https://kubernetes.io/docs/concepts/cluster-administration/)
- [Kube Cluster Info](https://kubernetes.io/docs/reference/generated/kubectl/kubectl-commands#cluster-info)
