---
title: "Escape to Host"
mitre_id: "T1611"
type: "technique"
stix_id: "attack-pattern--4a5b7ade-8bb5-4853-84ed-23f262002665"
created: "2021-03-30T17:38:34.277Z"
modified: "2025-10-24T17:48:44.317Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors:
  - "Yuval Avrahami, Palo Alto Networks"
  - "Daniel Prizmant, Palo Alto Networks"
  - "Alfredo Oliveira, Trend Micro"
  - "David Fiser, @anu4is, Trend Micro"
  - "Idan Frimark, Cisco"
  - "Magno Logan, @magnologan, Trend Micro"
  - "Ariel Shuper, Cisco"
  - "Yossi Weizman, Azure Defender Research Team"
  - "Vishwas Manral, McAfee"
  - "CrowdStrike"
  - "Eran Ayalon, Cybereason"
  - "Oren Ofer, Cybereason"
  - "Ilan Sokol, Cybereason"
  - "Joas Antonio dos Santos, @C0d3Cr4zy"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1611"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1611"
    url: "https://attack.mitre.org/techniques/T1611"
  - source_name: "Container Escape"
    url: "https://0xn3va.gitbook.io/cheat-sheets/container/escaping"
  - source_name: "Broadcom VMSA-2025-004"
    url: "https://github.com/vmware/vcf-security-and-compliance-guidelines/tree/main/security-advisories/vmsa-2025-0004"
  - source_name: "Windows Server Containers Are Open"
    url: "https://unit42.paloaltonetworks.com/windows-server-containers-vulnerabilities/"
  - source_name: "Docker Overview"
    url: "https://docs.docker.com/get-started/overview/"
  - source_name: "Docker Bind Mounts"
    url: "https://docs.docker.com/storage/bind-mounts/"
  - source_name: "Trend Micro Privileged Container"
    url: "https://www.trendmicro.com/en_us/research/19/l/why-running-a-privileged-container-in-docker-is-a-bad-idea.html"
  - source_name: "Intezer Doki July 20"
    url: "https://www.intezer.com/blog/cloud-security/watch-your-containers-doki-infecting-docker-servers-in-the-cloud/"
  - source_name: "Crowdstrike Kubernetes Container Escape"
    url: "https://www.crowdstrike.com/blog/cve-2022-0185-kubernetes-container-escape-using-linux-kernel-exploit/"
  - source_name: "Keyctl-unmask"
    url: "https://www.antitree.com/2020/07/keyctl-unmask-going-florida-on-the-state-of-containerizing-linux-keyrings/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/esxi"
  - "os/linux"
  - "os/windows"
  - "tactic/privilege-escalation"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0004"
platforms:
  - "Windows"
  - "Linux"
  - "Containers"
  - "ESXi"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0021"
  - "DC0031"
  - "DC0032"
  - "DC0039"
  - "DC0072"
  - "DC0092"
tools:
  - "S0683"
---

Adversaries may break out of a container or virtualized environment to gain access to the underlying host. This can allow an adversary access to other containerized or virtualized resources from the host level or to the host itself. In principle, containerized / virtualized resources should provide a clear separation of application functionality and be isolated from the host environment.([Docker Overview](https://docs.docker.com/get-started/overview/))

There are multiple ways an adversary may escape from a container to a host environment. Examples include creating a container configured to mount the host’s filesystem using the bind parameter, which allows the adversary to drop payloads and execute control utilities such as cron on the host; utilizing a privileged container to run commands or load a malicious kernel module on the underlying host; or abusing system calls such as `unshare` and `keyctl` to escalate privileges and steal secrets.([Docker Bind Mounts](https://docs.docker.com/storage/bind-mounts/))([Trend Micro Privileged Container](https://www.trendmicro.com/en_us/research/19/l/why-running-a-privileged-container-in-docker-is-a-bad-idea.html))([Intezer Doki July 20](https://www.intezer.com/blog/cloud-security/watch-your-containers-doki-infecting-docker-servers-in-the-cloud/))([Container Escape](https://0xn3va.gitbook.io/cheat-sheets/container/escaping))([Crowdstrike Kubernetes Container Escape](https://www.crowdstrike.com/blog/cve-2022-0185-kubernetes-container-escape-using-linux-kernel-exploit/))([Keyctl-unmask](https://www.antitree.com/2020/07/keyctl-unmask-going-florida-on-the-state-of-containerizing-linux-keyrings/))

Additionally, an adversary may be able to exploit a compromised container with a mounted container management socket, such as `docker.sock`, to break out of the container via a [[kb/mitre/techniques/T1609-container-administration-command|Container Administration Command]].([Container Escape](https://0xn3va.gitbook.io/cheat-sheets/container/escaping)) Adversaries may also escape via [[kb/mitre/techniques/T1068-exploitation-for-privilege-escalation|Exploitation for Privilege Escalation]], such as exploiting vulnerabilities in global symbolic links in order to access the root directory of a host machine.([Windows Server Containers Are Open](https://unit42.paloaltonetworks.com/windows-server-containers-vulnerabilities/))

In ESXi environments, an adversary may exploit a vulnerability in order to escape from a virtual machine into the hypervisor.([Broadcom VMSA-2025-004](https://github.com/vmware/vcf-security-and-compliance-guidelines/tree/main/security-advisories/vmsa-2025-0004))

Gaining access to the host may provide the adversary with the opportunity to achieve follow-on objectives, such as establishing persistence, moving laterally within the environment, accessing other containers or virtual machines running on the host, or setting up a command and control channel on the host.

**Tactics:** [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1611-escape-to-host|T1611 Escape to Host]]

- [[ws/mitre/techniques/T1611-escape-to-host-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]

## Detection

- [DET0219 Detection Strategy for Escape to Host](https://attack.mitre.org/detectionstrategies/DET0219)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0031-kernel-module-load|DC0031 Kernel Module Load]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0072-container-creation|DC0072 Container Creation]]
- [[kb/mitre/data-components/DC0092-volume-modification|DC0092 Volume Modification]]

## References

- [Container Escape](https://0xn3va.gitbook.io/cheat-sheets/container/escaping)
- [Broadcom VMSA-2025-004](https://github.com/vmware/vcf-security-and-compliance-guidelines/tree/main/security-advisories/vmsa-2025-0004)
- [Windows Server Containers Are Open](https://unit42.paloaltonetworks.com/windows-server-containers-vulnerabilities/)
- [Docker Overview](https://docs.docker.com/get-started/overview/)
- [Docker Bind Mounts](https://docs.docker.com/storage/bind-mounts/)
- [Trend Micro Privileged Container](https://www.trendmicro.com/en_us/research/19/l/why-running-a-privileged-container-in-docker-is-a-bad-idea.html)
- [Intezer Doki July 20](https://www.intezer.com/blog/cloud-security/watch-your-containers-doki-infecting-docker-servers-in-the-cloud/)
- [Crowdstrike Kubernetes Container Escape](https://www.crowdstrike.com/blog/cve-2022-0185-kubernetes-container-escape-using-linux-kernel-exploit/)
- [Keyctl-unmask](https://www.antitree.com/2020/07/keyctl-unmask-going-florida-on-the-state-of-containerizing-linux-keyrings/)
