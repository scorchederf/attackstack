---
title: "Deploy Container"
mitre_id: "T1610"
type: "technique"
stix_id: "attack-pattern--56e0d8b8-3e25-49dd-9050-3aa252f5aa92"
created: "2021-03-29T16:51:26.020Z"
modified: "2026-04-15T19:59:11.024Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Alfredo Oliveira, Trend Micro"
  - "Ariel Shuper, Cisco"
  - "Center for Threat-Informed Defense (CTID)"
  - "Idan Frimark, Cisco"
  - "Joas Antonio dos Santos, @C0d3Cr4zy"
  - "Magno Logan, @magnologan, Trend Micro"
  - "Pawan Kinger, @kingerpawan, Trend Micro"
  - "Vishwas Manral, McAfee"
  - "Yossi Weizman, Azure Defender Research Team"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1610"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1610"
    url: "https://attack.mitre.org/techniques/T1610"
  - source_name: "AppSecco Kubernetes Namespace Breakout 2020"
    url: "https://blog.appsecco.com/kubernetes-namespace-breakout-using-insecure-host-path-volume-part-1-b382f2a6e216"
  - source_name: "Aqua Build Images on Hosts"
    url: "https://blog.aquasec.com/malicious-container-image-docker-container-host"
  - source_name: "Docker Container"
    url: "https://docs.docker.com/reference/cli/docker/container/create/"
  - source_name: "Kubernetes Workload Management"
    url: "https://kubernetes.io/docs/concepts/workloads/controllers/"
  - source_name: "Kubeflow Pipelines"
    url: "https://www.kubeflow.org/docs/components/pipelines/overview/pipelines-overview/"
  - source_name: "Kubernetes Dashboard"
    url: "https://kubernetes.io/docs/tasks/access-application-cluster/web-ui-dashboard/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "Containers"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0038"
  - "DC0077"
  - "DC0085"
tools:
  - "S0683"
---

Adversaries may deploy a container into an environment to facilitate execution or evade defenses. In some cases, adversaries may deploy a new container to execute processes associated with a particular image or deployment, such as processes that execute or download malware. In others, an adversary may deploy a new container configured without network rules, user limitations, etc. to bypass existing defenses within the environment. In Kubernetes environments, an adversary may attempt to deploy a privileged or vulnerable container into a specific node in order to [[kb/mitre/techniques/T1611-escape-to-host|Escape to Host]] and access other containers running on the node. ([AppSecco Kubernetes Namespace Breakout 2020](https://blog.appsecco.com/kubernetes-namespace-breakout-using-insecure-host-path-volume-part-1-b382f2a6e216))

Containers can be deployed by various means, such as via Docker's `create` and `start` APIs or via a web application such as the Kubernetes dashboard or Kubeflow. ([Docker Container](https://docs.docker.com/reference/cli/docker/container/create/))([Kubernetes Dashboard](https://kubernetes.io/docs/tasks/access-application-cluster/web-ui-dashboard/))([Kubeflow Pipelines](https://www.kubeflow.org/docs/components/pipelines/overview/pipelines-overview/)) In Kubernetes environments, containers may be deployed through workloads such as ReplicaSets or DaemonSets, which can allow containers to be deployed across multiple nodes.([Kubernetes Workload Management](https://kubernetes.io/docs/concepts/workloads/controllers/)) Adversaries may deploy containers based on retrieved or built malicious images or from benign images that download and execute malicious payloads at runtime.([Aqua Build Images on Hosts](https://blog.aquasec.com/malicious-container-image-docker-container-host))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1610-deploy-container|T1610 Deploy Container]]

- [[ws/mitre/techniques/T1610-deploy-container-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]

## Detection

- [DET0249 Behavior-chain detection for T1610 Deploy Container across Docker & Kubernetes control/node planes](https://attack.mitre.org/detectionstrategies/DET0249)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0077-container-start|DC0077 Container Start]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [AppSecco Kubernetes Namespace Breakout 2020](https://blog.appsecco.com/kubernetes-namespace-breakout-using-insecure-host-path-volume-part-1-b382f2a6e216)
- [Aqua Build Images on Hosts](https://blog.aquasec.com/malicious-container-image-docker-container-host)
- [Docker Container](https://docs.docker.com/reference/cli/docker/container/create/)
- [Kubernetes Workload Management](https://kubernetes.io/docs/concepts/workloads/controllers/)
- [Kubeflow Pipelines](https://www.kubeflow.org/docs/components/pipelines/overview/pipelines-overview/)
- [Kubernetes Dashboard](https://kubernetes.io/docs/tasks/access-application-cluster/web-ui-dashboard/)
