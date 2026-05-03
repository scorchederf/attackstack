---
title: "ESXi Administration Command"
mitre_id: "T1675"
type: "technique"
stix_id: "attack-pattern--31e5011f-090e-45be-9bb6-17a1c5e8219b"
created: "2025-03-28T14:01:52.810Z"
modified: "2025-04-16T14:57:47.078Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1675"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1675"
    url: "https://attack.mitre.org/techniques/T1675"
  - source_name: "Google Cloud Threat Intelligence VMWare ESXi Zero-Day 2023"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/vmware-esxi-zero-day-bypass/"
  - source_name: "Broadcom Running Guest OS Operations"
    url: "https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/8-0/web-services-sdk-programming-guide/virtual-machine-guest-operations/running-guest-os-operations.html"
  - source_name: "Broadcom VMware Tools Services"
    url: "https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/tools/12-4-0/vmware-tools-administration-12-4-0/introduction-to-vmware-tools/vmware-tools-service.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "ESXi"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0038"
tools: []
---

Adversaries may abuse ESXi administration services to execute commands on guest machines hosted within an ESXi virtual environment. Persistent background services on ESXi-hosted VMs, such as the VMware Tools Daemon Service, allow for remote management from the ESXi server. The tools daemon service runs as `vmtoolsd.exe` on Windows guest operating systems, `vmware-tools-daemon` on macOS, and `vmtoolsd ` on Linux.([Broadcom VMware Tools Services](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/tools/12-4-0/vmware-tools-administration-12-4-0/introduction-to-vmware-tools/vmware-tools-service.html)) 

Adversaries may leverage a variety of tools to execute commands on ESXi-hosted VMs – for example, by using the vSphere Web Services SDK to programmatically execute commands and scripts via APIs such as `StartProgramInGuest`, `ListProcessesInGuest`,  `ListFileInGuest`, and `InitiateFileTransferFromGuest`.([Google Cloud Threat Intelligence VMWare ESXi Zero-Day 2023](https://cloud.google.com/blog/topics/threat-intelligence/vmware-esxi-zero-day-bypass/))([Broadcom Running Guest OS Operations](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/8-0/web-services-sdk-programming-guide/virtual-machine-guest-operations/running-guest-os-operations.html)) This may enable follow-on behaviors on the guest VMs, such as [[kb/mitre/techniques/T1083-file-and-directory-discovery|File and Directory Discovery]], [[kb/mitre/techniques/T1005-data-from-local-system|Data from Local System]], or [[kb/mitre/techniques/T1003-os-credential-dumping|OS Credential Dumping]]. 

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1675-esxi-administration-command|T1675 ESXi Administration Command]]

- [[ws/mitre/techniques/T1675-esxi-administration-command-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0232 Detection Strategy for ESXi Administration Command](https://attack.mitre.org/detectionstrategies/DET0232)

## Data Components

- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]

## References

- [Google Cloud Threat Intelligence VMWare ESXi Zero-Day 2023](https://cloud.google.com/blog/topics/threat-intelligence/vmware-esxi-zero-day-bypass/)
- [Broadcom Running Guest OS Operations](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-sdks-tools/8-0/web-services-sdk-programming-guide/virtual-machine-guest-operations/running-guest-os-operations.html)
- [Broadcom VMware Tools Services](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/tools/12-4-0/vmware-tools-administration-12-4-0/introduction-to-vmware-tools/vmware-tools-service.html)
