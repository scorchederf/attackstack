---
title: "Local Storage Discovery"
mitre_id: "T1680"
type: "technique"
stix_id: "attack-pattern--f2514ae4-4e9b-4f26-a5ba-c4ae85fe93c3"
created: "2025-09-25T21:09:38.677Z"
modified: "2025-10-22T02:09:54.940Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Liran Ravich, CardinalOps"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1680"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1680"
    url: "https://attack.mitre.org/techniques/T1680"
  - source_name: "Volexity"
    url: "https://www.volexity.com/blog/2023/06/28/charming-kitten-updates-powerstar-with-an-interplanetary-twist/"
  - source_name: "AWS docs describe volumes"
    url: "https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-volumes.html"
  - source_name: "azure az disk"
    url: "https://learn.microsoft.com/en-us/cli/azure/disk?view=azure-cli-latest"
  - source_name: "GCP gcloud compute disks list"
    url: "https://cloud.google.com/sdk/gcloud/reference/compute/disks/list"
  - source_name: "TrendMicro ESXI Ransomware"
    url: "https://www.trendmicro.com/en_us/research/22/a/analysis-and-Impact-of-lockbit-ransomwares-first-linux-and-vmware-esxi-variant.html"
  - source_name: "Trend Micro MUSTANG PANDA PUBLOAD HIUPAN SEPTEMBER 2024"
    url: "https://www.trendmicro.com/en_us/research/24/i/earth-preta-new-malware-and-strategies.html"
  - source_name: "TrendMicro"
    url: "https://www.trendmicro.com/en_us/research/21/e/darkside-linux-vms-targeted.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0032"
  - "DC0064"
tools:
  - "S1087"
  - "S0488"
  - "S0692"
---

Adversaries may enumerate local drives, disks, and/or volumes and their attributes like total or free space and volume serial number. This can be done to prepare for ransomware-related encryption, to perform [Lateral Movement](https://attack.mitre.org/tactics/TA0109), or as a precursor to [[kb/mitre/techniques/T1006-direct-volume-access|Direct Volume Access]]. 

On ESXi systems, adversaries may use [[kb/mitre/techniques/T1059.012-hypervisor-cli|Hypervisor CLI]] commands such as `esxcli` to list storage connected to the host as well as `.vmdk` files.([TrendMicro](https://www.trendmicro.com/en_us/research/21/e/darkside-linux-vms-targeted.html))([TrendMicro ESXI Ransomware](https://www.trendmicro.com/en_us/research/22/a/analysis-and-Impact-of-lockbit-ransomwares-first-linux-and-vmware-esxi-variant.html))

On Windows systems, adversaries can use `wmic logicaldisk get` to find information about local network drives. They can also use `Get-PSDrive` in PowerShell to retrieve drives and may additionally use Windows API functions such as `GetDriveType`.([Trend Micro MUSTANG PANDA PUBLOAD HIUPAN SEPTEMBER 2024](https://www.trendmicro.com/en_us/research/24/i/earth-preta-new-malware-and-strategies.html))([Volexity](https://www.volexity.com/blog/2023/06/28/charming-kitten-updates-powerstar-with-an-interplanetary-twist/))

Linux has commands such as `parted`, `lsblk`, `fdisk`, `lshw`, and `df` that can list information about disk partitions such as size, type, file system types, and free space. The command `diskutil` on MacOS can be used to list disks while `system_profiler SPStorageDataType` can additionally show information such as a volume’s mount path, file system, and the type of drive in the system. 

Infrastructure as a Service (IaaS) cloud providers also have commands for storage discovery such as `describe volume` in AWS, `gcloud compute disks list` in GCP, and `az disk list` in Azure.([AWS docs describe volumes](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-volumes.html))([GCP gcloud compute disks list](https://cloud.google.com/sdk/gcloud/reference/compute/disks/list))([azure az disk](https://learn.microsoft.com/en-us/cli/azure/disk?view=azure-cli-latest))

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1680-local-storage-discovery|T1680 Local Storage Discovery]]

- [[ws/mitre/techniques/T1680-local-storage-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/asyncrat_s1087|AsyncRAT (S1087)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0188 Local Storage Discovery via Drive Enumeration and Filesystem Probing](https://attack.mitre.org/detectionstrategies/DET0188)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Volexity](https://www.volexity.com/blog/2023/06/28/charming-kitten-updates-powerstar-with-an-interplanetary-twist/)
- [AWS docs describe volumes](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-volumes.html)
- [azure az disk](https://learn.microsoft.com/en-us/cli/azure/disk?view=azure-cli-latest)
- [GCP gcloud compute disks list](https://cloud.google.com/sdk/gcloud/reference/compute/disks/list)
- [TrendMicro ESXI Ransomware](https://www.trendmicro.com/en_us/research/22/a/analysis-and-Impact-of-lockbit-ransomwares-first-linux-and-vmware-esxi-variant.html)
- [Trend Micro MUSTANG PANDA PUBLOAD HIUPAN SEPTEMBER 2024](https://www.trendmicro.com/en_us/research/24/i/earth-preta-new-malware-and-strategies.html)
- [TrendMicro](https://www.trendmicro.com/en_us/research/21/e/darkside-linux-vms-targeted.html)
