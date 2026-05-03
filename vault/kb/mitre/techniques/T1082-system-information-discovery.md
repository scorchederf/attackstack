---
title: "System Information Discovery"
mitre_id: "T1082"
type: "technique"
stix_id: "attack-pattern--354a7f88-63fb-41b5-a801-ce3b377b36f1"
created: "2017-05-31T21:31:04.307Z"
modified: "2025-10-24T17:48:38.277Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Maril Vernon @shewhohacks"
  - "Praetorian"
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1082"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1082"
    url: "https://attack.mitre.org/techniques/T1082"
  - source_name: "Amazon Describe Instance"
    url: "https://docs.aws.amazon.com/cli/latest/reference/ssm/describe-instance-information.html"
  - source_name: "Google Instances Resource"
    url: "https://cloud.google.com/compute/docs/reference/rest/v1/instances"
  - source_name: "Varonis"
    url: "https://www.varonis.com/blog/vmware-esxi-in-the-line-of-ransomware-fire"
  - source_name: "Crowdstrike Hypervisor Jackpotting Pt 2 2021"
    url: "https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/"
  - source_name: "Microsoft Virutal Machine API"
    url: "https://docs.microsoft.com/en-us/rest/api/compute/virtualmachines/get"
  - source_name: "20 macOS Common Tools and Techniques"
    url: "https://labs.sentinelone.com/20-common-tools-techniques-used-by-macos-threat-actors-malware/"
  - source_name: "OSX.FairyTale"
    url: "https://www.sentinelone.com/blog/trail-osx-fairytale-adware-playing-malware/"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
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
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0063"
  - "DC0064"
  - "DC0075"
tools:
  - "S0106"
  - "S1155"
  - "S9002"
  - "S0105"
  - "S0363"
  - "S0250"
  - "S0378"
  - "S0192"
  - "S0262"
  - "S0332"
  - "S0445"
  - "S0692"
  - "S0096"
---

An adversary may attempt to get detailed information about the operating system and hardware, including version, patches, hotfixes, service packs, and architecture. Adversaries may use this information to shape follow-on behaviors, including whether or not the adversary fully infects the target and/or attempts specific actions. This behavior is distinct from [[kb/mitre/techniques/T1680-local-storage-discovery|Local Storage Discovery]] which is an adversary's discovery of local drive, disks and/or volumes.

Tools such as [[kb/mitre/tools/systeminfo_s0096|Systeminfo]] can be used to gather detailed system information. If running with privileged access, a breakdown of system data can be gathered through the `systemsetup` configuration tool on macOS. Adversaries may leverage a [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] on network devices to gather detailed system information (e.g. `show version`).([US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)) On ESXi servers, threat actors may gather system information from various esxcli utilities, such as `system hostname get` and `system version get`.([Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/))([Varonis](https://www.varonis.com/blog/vmware-esxi-in-the-line-of-ransomware-fire))

Infrastructure as a Service (IaaS) cloud providers such as AWS, GCP, and Azure allow access to instance and virtual machine information via APIs. Successful authenticated API calls can return data such as the operating system platform and status of a particular instance or the model view of a virtual machine.([Amazon Describe Instance](https://docs.aws.amazon.com/cli/latest/reference/ssm/describe-instance-information.html))([Google Instances Resource](https://cloud.google.com/compute/docs/reference/rest/v1/instances))([Microsoft Virutal Machine API](https://docs.microsoft.com/en-us/rest/api/compute/virtualmachines/get))

[[kb/mitre/techniques/T1082-system-information-discovery|System Information Discovery]] combined with information gathered from other forms of discovery and reconnaissance can drive payload development and concealment.([OSX.FairyTale](https://www.sentinelone.com/blog/trail-osx-fairytale-adware-playing-malware/))([20 macOS Common Tools and Techniques](https://labs.sentinelone.com/20-common-tools-techniques-used-by-macos-threat-actors-malware/)) 

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]

- [[ws/mitre/techniques/T1082-system-information-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/cmd_s0106|cmd (S0106)]]
- [[kb/mitre/tools/covenant_s1155|Covenant (S1155)]]
- [[kb/mitre/tools/diskpart_s9002|Diskpart (S9002)]]
- [[kb/mitre/tools/dsquery_s0105|dsquery (S0105)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/shimratreporter_s0445|ShimRatReporter (S0445)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/systeminfo_s0096|Systeminfo (S0096)]]

## Detection

- [DET0525 System Discovery via Native and Remote Utilities](https://attack.mitre.org/detectionstrategies/DET0525)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0075-instance-enumeration|DC0075 Instance Enumeration]]

## References

- [Amazon Describe Instance](https://docs.aws.amazon.com/cli/latest/reference/ssm/describe-instance-information.html)
- [Google Instances Resource](https://cloud.google.com/compute/docs/reference/rest/v1/instances)
- [Varonis](https://www.varonis.com/blog/vmware-esxi-in-the-line-of-ransomware-fire)
- [Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/)
- [Microsoft Virutal Machine API](https://docs.microsoft.com/en-us/rest/api/compute/virtualmachines/get)
- [20 macOS Common Tools and Techniques](https://labs.sentinelone.com/20-common-tools-techniques-used-by-macos-threat-actors-malware/)
- [OSX.FairyTale](https://www.sentinelone.com/blog/trail-osx-fairytale-adware-playing-malware/)
- [US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)
