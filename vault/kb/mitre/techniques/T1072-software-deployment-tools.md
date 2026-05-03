---
title: "Software Deployment Tools"
mitre_id: "T1072"
type: "technique"
stix_id: "attack-pattern--92a78814-b191-47ca-909c-1ccfe3777414"
created: "2017-05-31T21:30:57.201Z"
modified: "2025-10-24T17:49:06.595Z"
version: "3.2"
domains:
  - "enterprise-attack"
contributors:
  - "Shane Tully, @securitygypsy"
  - "Joe Gumke, U.S. Bank"
  - "Tamir Yehuda"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1072"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1072"
    url: "https://attack.mitre.org/techniques/T1072"
  - source_name: "Fortinet Zero-Day and Custom Malware Used by Suspected Chinese Actor in Espionage Operation"
    url: "https://www.mandiant.com/resources/blog/fortinet-malware-ecosystem"
  - source_name: "SpecterOps Lateral Movement from Azure to On-Prem AD 2020"
    url: "https://posts.specterops.io/death-from-above-lateral-movement-from-azure-to-on-prem-ad-d18cb3959d4d"
  - source_name: "Mitiga Security Advisory: SSM Agent as Remote Access Trojan"
    url: "https://www.mitiga.io/blog/mitiga-security-advisory-abusing-the-ssm-agent-as-a-remote-access-trojan"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/saas"
  - "os/windows"
  - "tactic/execution"
  - "tactic/lateral-movement"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
  - "TA0008"
platforms:
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0038"
  - "DC0064"
  - "DC0078"
tools: []
---

Adversaries may gain access to and use centralized software suites installed within an enterprise to execute commands and move laterally through the network. Configuration management and software deployment applications may be used in an enterprise network or cloud environment for routine administration purposes. These systems may also be integrated into CI/CD pipelines. Examples of such solutions include: SCCM, HBSS, Altiris, AWS Systems Manager, Microsoft Intune, Azure Arc, and GCP Deployment Manager.  

Access to network-wide or enterprise-wide endpoint management software may enable an adversary to achieve remote code execution on all connected systems. The access may be used to laterally move to other systems, gather information, or cause a specific effect, such as wiping the hard drives on all endpoints.

SaaS-based configuration management services may allow for broad [[kb/mitre/techniques/T1651-cloud-administration-command|Cloud Administration Command]] on cloud-hosted instances, as well as the execution of arbitrary commands on on-premises endpoints. For example, Microsoft Configuration Manager allows Global or Intune Administrators to run scripts as SYSTEM on on-premises devices joined to Entra ID.([SpecterOps Lateral Movement from Azure to On-Prem AD 2020](https://posts.specterops.io/death-from-above-lateral-movement-from-azure-to-on-prem-ad-d18cb3959d4d)) Such services may also utilize [[kb/mitre/techniques/T1071.001-web-protocols|Web Protocols]] to communicate back to adversary owned infrastructure.([Mitiga Security Advisory: SSM Agent as Remote Access Trojan](https://www.mitiga.io/blog/mitiga-security-advisory-abusing-the-ssm-agent-as-a-remote-access-trojan))

Network infrastructure devices may also have configuration management tools that can be similarly abused by adversaries.([Fortinet Zero-Day and Custom Malware Used by Suspected Chinese Actor in Espionage Operation](https://www.mandiant.com/resources/blog/fortinet-malware-ecosystem))

The permissions required for this action vary by system configuration; local credentials may be sufficient with direct access to the third-party system, or specific domain credentials may be required. However, the system may require an administrative account to log in or to access specific functionality.

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]], [[kb/mitre/tactics/TA0008-lateral-movement|TA0008 Lateral Movement]]  
**Technique:** [[kb/mitre/techniques/T1072-software-deployment-tools|T1072 Software Deployment Tools]]

- [[ws/mitre/techniques/T1072-software-deployment-tools-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0223 Detection of Adversary Abuse of Software Deployment Tools](https://attack.mitre.org/detectionstrategies/DET0223)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]

## References

- [Fortinet Zero-Day and Custom Malware Used by Suspected Chinese Actor in Espionage Operation](https://www.mandiant.com/resources/blog/fortinet-malware-ecosystem)
- [SpecterOps Lateral Movement from Azure to On-Prem AD 2020](https://posts.specterops.io/death-from-above-lateral-movement-from-azure-to-on-prem-ad-d18cb3959d4d)
- [Mitiga Security Advisory: SSM Agent as Remote Access Trojan](https://www.mitiga.io/blog/mitiga-security-advisory-abusing-the-ssm-agent-as-a-remote-access-trojan)
