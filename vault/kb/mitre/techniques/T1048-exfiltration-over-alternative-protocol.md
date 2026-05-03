---
title: "Exfiltration Over Alternative Protocol"
mitre_id: "T1048"
type: "technique"
stix_id: "attack-pattern--a19e86f8-1c0a-4fea-8407-23b73d615776"
created: "2017-05-31T21:30:44.720Z"
modified: "2025-10-24T17:49:10.460Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors:
  - "William Cain"
  - "Alfredo Abarca"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1048"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1048"
    url: "https://attack.mitre.org/techniques/T1048"
  - source_name: "University of Birmingham C2"
    url: "https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf"
  - source_name: "Palo Alto OilRig Oct 2016"
    url: "http://researchcenter.paloaltonetworks.com/2016/10/unit42-oilrig-malware-campaign-updates-toolset-and-expands-targets/"
  - source_name: "20 macOS Common Tools and Techniques"
    url: "https://labs.sentinelone.com/20-common-tools-techniques-used-by-macos-threat-actors-malware/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/exfiltration"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0010"
platforms:
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0025"
  - "DC0032"
  - "DC0039"
  - "DC0055"
  - "DC0061"
  - "DC0064"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools:
  - "S0677"
  - "S0190"
  - "S0095"
  - "S1040"
---

Adversaries may steal data by exfiltrating it over a different protocol than that of the existing command and control channel. The data may also be sent to an alternate network location from the main command and control server.  

Alternate protocols include FTP, SMTP, HTTP/S, DNS, SMB, or any other network protocol not being used as the main command and control channel. Adversaries may also opt to encrypt and/or obfuscate these alternate channels. 

[[kb/mitre/techniques/T1048-exfiltration-over-alternative-protocol|Exfiltration Over Alternative Protocol]] can be done using various common operating system utilities such as [[kb/mitre/tools/net_s0039|Net]]/SMB or FTP.([Palo Alto OilRig Oct 2016](http://researchcenter.paloaltonetworks.com/2016/10/unit42-oilrig-malware-campaign-updates-toolset-and-expands-targets/)) On macOS and Linux `curl` may be used to invoke protocols such as HTTP/S or FTP/S to exfiltrate data from a system.([20 macOS Common Tools and Techniques](https://labs.sentinelone.com/20-common-tools-techniques-used-by-macos-threat-actors-malware/))

Many IaaS and SaaS platforms (such as Microsoft Exchange, Microsoft SharePoint, GitHub, and AWS S3) support the direct download of files, emails, source code, and other sensitive information via the web console or [[kb/mitre/techniques/T1059.009-cloud-api|Cloud API]].

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1048-exfiltration-over-alternative-protocol|T1048 Exfiltration Over Alternative Protocol]]

- [[ws/mitre/techniques/T1048-exfiltration-over-alternative-protocol-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/bitsadmin_s0190|BITSAdmin (S0190)]]
- [[kb/mitre/tools/ftp_s0095|ftp (S0095)]]
- [[kb/mitre/tools/rclone_s1040|Rclone (S1040)]]

## Detection

- [DET0131 Behavioral Detection Strategy for Exfiltration Over Alternative Protocol](https://attack.mitre.org/detectionstrategies/DET0131)

## Data Components

- [[kb/mitre/data-components/DC0025-cloud-storage-access|DC0025 Cloud Storage Access]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Palo Alto OilRig Oct 2016](http://researchcenter.paloaltonetworks.com/2016/10/unit42-oilrig-malware-campaign-updates-toolset-and-expands-targets/)
- [20 macOS Common Tools and Techniques](https://labs.sentinelone.com/20-common-tools-techniques-used-by-macos-threat-actors-malware/)
