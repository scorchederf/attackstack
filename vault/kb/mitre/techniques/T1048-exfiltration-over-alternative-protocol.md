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
data_sources: []
data_components: []
tools:
  - "S0677"
---

Adversaries may steal data by exfiltrating it over a different protocol than that of the existing command and control channel. The data may also be sent to an alternate network location from the main command and control server.  

Alternate protocols include FTP, SMTP, HTTP/S, DNS, SMB, or any other network protocol not being used as the main command and control channel. Adversaries may also opt to encrypt and/or obfuscate these alternate channels. 

[Exfiltration Over Alternative Protocol](https://attack.mitre.org/techniques/T1048) can be done using various common operating system utilities such as [Net](https://attack.mitre.org/software/S0039)/SMB or FTP.(Citation: Palo Alto OilRig Oct 2016) On macOS and Linux <code>curl</code> may be used to invoke protocols such as HTTP/S or FTP/S to exfiltrate data from a system.(Citation: 20 macOS Common Tools and Techniques)

Many IaaS and SaaS platforms (such as Microsoft Exchange, Microsoft SharePoint, GitHub, and AWS S3) support the direct download of files, emails, source code, and other sensitive information via the web console or [Cloud API](https://attack.mitre.org/techniques/T1059/009).

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1048-exfiltration-over-alternative-protocol|T1048 Exfiltration Over Alternative Protocol]]

- [[ws/mitre/techniques/T1048-exfiltration-over-alternative-protocol-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1048](https://attack.mitre.org/techniques/T1048)
- [University of Birmingham C2](https://arxiv.org/ftp/arxiv/papers/1408/1408.1136.pdf)
- [Palo Alto OilRig Oct 2016](http://researchcenter.paloaltonetworks.com/2016/10/unit42-oilrig-malware-campaign-updates-toolset-and-expands-targets/)
- [20 macOS Common Tools and Techniques](https://labs.sentinelone.com/20-common-tools-techniques-used-by-macos-threat-actors-malware/)
