---
title: "Container Administration Command"
mitre_id: "T1609"
type: "technique"
stix_id: "attack-pattern--7b50a1d3-4ca7-45d1-989d-a6503f04bfe1"
created: "2021-03-29T16:39:26.183Z"
modified: "2025-10-24T17:48:59.945Z"
version: "1.3"
domains:
  - "enterprise-attack"
contributors:
  - "Alfredo Oliveira, Trend Micro"
  - "David Fiser, @anu4is, Trend Micro"
  - "Brad Geesaman, @bradgeesaman"
  - "Center for Threat-Informed Defense (CTID)"
  - "Magno Logan, @magnologan, Trend Micro"
  - "Vishwas Manral, McAfee"
  - "Yossi Weizman, Azure Defender Research Team"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1609"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1609"
    url: "https://attack.mitre.org/techniques/T1609"
  - source_name: "Docker Exec"
    url: "https://docs.docker.com/engine/reference/commandline/exec/"
  - source_name: "Docker Entrypoint"
    url: "https://docs.docker.com/engine/reference/run/#entrypoint-default-command-to-execute-at-runtime"
  - source_name: "Docker Daemon CLI"
    url: "https://docs.docker.com/engine/reference/commandline/dockerd/"
  - source_name: "Kubectl Exec Get Shell"
    url: "https://kubernetes.io/docs/tasks/debug-application-cluster/get-shell-running-container/"
  - source_name: "Kubernetes Kubelet"
    url: "https://kubernetes.io/docs/reference/command-line-tools-reference/kubelet/"
  - source_name: "Kubernetes API"
    url: "https://kubernetes.io/docs/concepts/overview/kubernetes-api/"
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
  - "DC0064"
tools:
  - "S0683"
---

Adversaries may abuse a container administration service to execute commands within a container. A container administration service such as the Docker daemon, the Kubernetes API server, or the kubelet may allow remote management of containers within an environment.([Docker Daemon CLI](https://docs.docker.com/engine/reference/commandline/dockerd/))([Kubernetes API](https://kubernetes.io/docs/concepts/overview/kubernetes-api/))([Kubernetes Kubelet](https://kubernetes.io/docs/reference/command-line-tools-reference/kubelet/))

In Docker, adversaries may specify an entrypoint during container deployment that executes a script or command, or they may use a command such as `docker exec` to execute a command within a running container.([Docker Entrypoint](https://docs.docker.com/engine/reference/run/#entrypoint-default-command-to-execute-at-runtime))([Docker Exec](https://docs.docker.com/engine/reference/commandline/exec/)) In Kubernetes, if an adversary has sufficient permissions, they may gain remote execution in a container in the cluster via interaction with the Kubernetes API server, the kubelet, or by running a command such as `kubectl exec`.([Kubectl Exec Get Shell](https://kubernetes.io/docs/tasks/debug-application-cluster/get-shell-running-container/))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1609-container-administration-command|T1609 Container Administration Command]]

- [[ws/mitre/techniques/T1609-container-administration-command-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]

## Detection

- [DET0065 Detection Strategy for Container Administration Command Abuse](https://attack.mitre.org/detectionstrategies/DET0065)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Docker Exec](https://docs.docker.com/engine/reference/commandline/exec/)
- [Docker Entrypoint](https://docs.docker.com/engine/reference/run/#entrypoint-default-command-to-execute-at-runtime)
- [Docker Daemon CLI](https://docs.docker.com/engine/reference/commandline/dockerd/)
- [Kubectl Exec Get Shell](https://kubernetes.io/docs/tasks/debug-application-cluster/get-shell-running-container/)
- [Kubernetes Kubelet](https://kubernetes.io/docs/reference/command-line-tools-reference/kubelet/)
- [Kubernetes API](https://kubernetes.io/docs/concepts/overview/kubernetes-api/)
