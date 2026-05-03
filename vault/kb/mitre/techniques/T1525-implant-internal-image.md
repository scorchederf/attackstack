---
title: "Implant Internal Image"
mitre_id: "T1525"
type: "technique"
stix_id: "attack-pattern--4fd8a28b-4b3a-4cd6-a8cf-85ba5f824a7f"
created: "2019-09-04T12:04:03.552Z"
modified: "2025-10-24T17:48:45.786Z"
version: "2.2"
domains:
  - "enterprise-attack"
contributors:
  - "Yossi Weizman, Azure Defender Research Team"
  - "Vishwas Manral, McAfee"
  - "Praetorian"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1525"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1525"
    url: "https://attack.mitre.org/techniques/T1525"
  - source_name: "Rhino Labs Cloud Image Backdoor Technique Sept 2019"
    url: "https://rhinosecuritylabs.com/aws/cloud-container-attack-tool/"
  - source_name: "Rhino Labs Cloud Backdoor September 2019"
    url: "https://github.com/RhinoSecurityLabs/ccat"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/iaas"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
platforms:
  - "IaaS"
  - "Containers"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0015"
  - "DC0036"
  - "DC0080"
tools: []
---

Adversaries may implant cloud or container images with malicious code to establish persistence after gaining access to an environment. Amazon Web Services (AWS) Amazon Machine Images (AMIs), Google Cloud Platform (GCP) Images, and Azure Images as well as popular container runtimes such as Docker can be implanted or backdoored. Unlike [[kb/mitre/techniques/T1608.001-upload-malware|Upload Malware]], this technique focuses on adversaries implanting an image in a registry within a victim’s environment. Depending on how the infrastructure is provisioned, this could provide persistent access if the infrastructure provisioning tool is instructed to always use the latest image.([Rhino Labs Cloud Image Backdoor Technique Sept 2019](https://rhinosecuritylabs.com/aws/cloud-container-attack-tool/))

A tool has been developed to facilitate planting backdoors in cloud container images.([Rhino Labs Cloud Backdoor September 2019](https://github.com/RhinoSecurityLabs/ccat)) If an adversary has access to a compromised AWS instance, and permissions to list the available container images, they may implant a backdoor such as a [[kb/mitre/techniques/T1505.003-web-shell|Web Shell]].([Rhino Labs Cloud Image Backdoor Technique Sept 2019](https://rhinosecuritylabs.com/aws/cloud-container-attack-tool/))

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1525-implant-internal-image|T1525 Implant Internal Image]]

- [[ws/mitre/techniques/T1525-implant-internal-image-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0334 Detection Strategy for T1525 – Implant Internal Image](https://attack.mitre.org/detectionstrategies/DET0334)

## Data Components

- [[kb/mitre/data-components/DC0015-image-creation|DC0015 Image Creation]]
- [[kb/mitre/data-components/DC0036-image-modification|DC0036 Image Modification]]
- [[kb/mitre/data-components/DC0080-instance-start|DC0080 Instance Start]]

## References

- [Rhino Labs Cloud Image Backdoor Technique Sept 2019](https://rhinosecuritylabs.com/aws/cloud-container-attack-tool/)
- [Rhino Labs Cloud Backdoor September 2019](https://github.com/RhinoSecurityLabs/ccat)
