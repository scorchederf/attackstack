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
data_sources: []
data_components: []
tools:
  - "S0683"
---

Adversaries may break out of a container or virtualized environment to gain access to the underlying host. This can allow an adversary access to other containerized or virtualized resources from the host level or to the host itself. In principle, containerized / virtualized resources should provide a clear separation of application functionality and be isolated from the host environment.(Citation: Docker Overview)

There are multiple ways an adversary may escape from a container to a host environment. Examples include creating a container configured to mount the host’s filesystem using the bind parameter, which allows the adversary to drop payloads and execute control utilities such as cron on the host; utilizing a privileged container to run commands or load a malicious kernel module on the underlying host; or abusing system calls such as `unshare` and `keyctl` to escalate privileges and steal secrets.(Citation: Docker Bind Mounts)(Citation: Trend Micro Privileged Container)(Citation: Intezer Doki July 20)(Citation: Container Escape)(Citation: Crowdstrike Kubernetes Container Escape)(Citation: Keyctl-unmask)

Additionally, an adversary may be able to exploit a compromised container with a mounted container management socket, such as `docker.sock`, to break out of the container via a [Container Administration Command](https://attack.mitre.org/techniques/T1609).(Citation: Container Escape) Adversaries may also escape via [Exploitation for Privilege Escalation](https://attack.mitre.org/techniques/T1068), such as exploiting vulnerabilities in global symbolic links in order to access the root directory of a host machine.(Citation: Windows Server Containers Are Open)

In ESXi environments, an adversary may exploit a vulnerability in order to escape from a virtual machine into the hypervisor.(Citation: Broadcom VMSA-2025-004)

Gaining access to the host may provide the adversary with the opportunity to achieve follow-on objectives, such as establishing persistence, moving laterally within the environment, accessing other containers or virtual machines running on the host, or setting up a command and control channel on the host.

**Tactics:** [[kb/mitre/tactics/TA0004-privilege-escalation|TA0004 Privilege Escalation]]  
**Technique:** [[kb/mitre/techniques/T1611-escape-to-host|T1611 Escape to Host]]

- [[ws/mitre/techniques/T1611-escape-to-host-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1611](https://attack.mitre.org/techniques/T1611)
- [Container Escape](https://0xn3va.gitbook.io/cheat-sheets/container/escaping)
- [Broadcom VMSA-2025-004](https://github.com/vmware/vcf-security-and-compliance-guidelines/tree/main/security-advisories/vmsa-2025-0004)
- [Windows Server Containers Are Open](https://unit42.paloaltonetworks.com/windows-server-containers-vulnerabilities/)
- [Docker Overview](https://docs.docker.com/get-started/overview/)
- [Docker Bind Mounts](https://docs.docker.com/storage/bind-mounts/)
- [Trend Micro Privileged Container](https://www.trendmicro.com/en_us/research/19/l/why-running-a-privileged-container-in-docker-is-a-bad-idea.html)
- [Intezer Doki July 20](https://www.intezer.com/blog/cloud-security/watch-your-containers-doki-infecting-docker-servers-in-the-cloud/)
- [Crowdstrike Kubernetes Container Escape](https://www.crowdstrike.com/blog/cve-2022-0185-kubernetes-container-escape-using-linux-kernel-exploit/)
- [Keyctl-unmask](https://www.antitree.com/2020/07/keyctl-unmask-going-florida-on-the-state-of-containerizing-linux-keyrings/)
