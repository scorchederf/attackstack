---
title: "Resource Development"
mitre_id: "TA0042"
type: "tactic"
stix_id: "x-mitre-tactic--d679bca2-e57d-4935-8650-8031c87a4400"
created: "2020-09-30T16:11:59.650Z"
modified: "2025-04-25T14:45:35.841Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0042"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0042"
    url: "https://attack.mitre.org/tactics/TA0042"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/resource-development"
shortname: "resource-development"
technique_count: 50
techniques:
  - "T1583"
  - "T1583.001"
  - "T1583.002"
  - "T1583.003"
  - "T1583.004"
  - "T1583.005"
  - "T1583.006"
  - "T1583.007"
  - "T1583.008"
  - "T1584"
  - "T1584.001"
  - "T1584.002"
  - "T1584.003"
  - "T1584.004"
  - "T1584.005"
  - "T1584.006"
  - "T1584.007"
  - "T1584.008"
  - "T1585"
  - "T1585.001"
  - "T1585.002"
  - "T1585.003"
  - "T1586"
  - "T1586.001"
  - "T1586.002"
  - "T1586.003"
  - "T1587"
  - "T1587.001"
  - "T1587.002"
  - "T1587.003"
  - "T1587.004"
  - "T1588"
  - "T1588.001"
  - "T1588.002"
  - "T1588.003"
  - "T1588.004"
  - "T1588.005"
  - "T1588.006"
  - "T1588.007"
  - "T1608"
  - "T1608.001"
  - "T1608.002"
  - "T1608.003"
  - "T1608.004"
  - "T1608.005"
  - "T1608.006"
  - "T1650"
  - "T1683"
  - "T1683.001"
  - "T1683.002"
---

The adversary is trying to establish resources they can use to support operations.

Resource Development consists of techniques that involve adversaries creating, purchasing, or compromising/stealing resources that can be used to support targeting. Such resources include infrastructure, accounts, or capabilities. These resources can be leveraged by the adversary to aid in other phases of the adversary lifecycle, such as using purchased domains to support Command and Control, email accounts for phishing as a part of Initial Access, or stealing code signing certificates to help with Defense Evasion.

- [[ws/mitre/tactics/TA0042-resource-development-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1583-acquire-infrastructure|T1583 Acquire Infrastructure]]
  - [[kb/mitre/techniques/T1583.001-domains|T1583.001 Domains]]
  - [[kb/mitre/techniques/T1583.002-dns-server|T1583.002 DNS Server]]
  - [[kb/mitre/techniques/T1583.003-virtual-private-server|T1583.003 Virtual Private Server]]
  - [[kb/mitre/techniques/T1583.004-server|T1583.004 Server]]
  - [[kb/mitre/techniques/T1583.005-botnet|T1583.005 Botnet]]
  - [[kb/mitre/techniques/T1583.006-web-services|T1583.006 Web Services]]
  - [[kb/mitre/techniques/T1583.007-serverless|T1583.007 Serverless]]
  - [[kb/mitre/techniques/T1583.008-malvertising|T1583.008 Malvertising]]
- [[kb/mitre/techniques/T1584-compromise-infrastructure|T1584 Compromise Infrastructure]]
  - [[kb/mitre/techniques/T1584.001-domains|T1584.001 Domains]]
  - [[kb/mitre/techniques/T1584.002-dns-server|T1584.002 DNS Server]]
  - [[kb/mitre/techniques/T1584.003-virtual-private-server|T1584.003 Virtual Private Server]]
  - [[kb/mitre/techniques/T1584.004-server|T1584.004 Server]]
  - [[kb/mitre/techniques/T1584.005-botnet|T1584.005 Botnet]]
  - [[kb/mitre/techniques/T1584.006-web-services|T1584.006 Web Services]]
  - [[kb/mitre/techniques/T1584.007-serverless|T1584.007 Serverless]]
  - [[kb/mitre/techniques/T1584.008-network-devices|T1584.008 Network Devices]]
- [[kb/mitre/techniques/T1585-establish-accounts|T1585 Establish Accounts]]
  - [[kb/mitre/techniques/T1585.001-social-media-accounts|T1585.001 Social Media Accounts]]
  - [[kb/mitre/techniques/T1585.002-email-accounts|T1585.002 Email Accounts]]
  - [[kb/mitre/techniques/T1585.003-cloud-accounts|T1585.003 Cloud Accounts]]
- [[kb/mitre/techniques/T1586-compromise-accounts|T1586 Compromise Accounts]]
  - [[kb/mitre/techniques/T1586.001-social-media-accounts|T1586.001 Social Media Accounts]]
  - [[kb/mitre/techniques/T1586.002-email-accounts|T1586.002 Email Accounts]]
  - [[kb/mitre/techniques/T1586.003-cloud-accounts|T1586.003 Cloud Accounts]]
- [[kb/mitre/techniques/T1587-develop-capabilities|T1587 Develop Capabilities]]
  - [[kb/mitre/techniques/T1587.001-malware|T1587.001 Malware]]
  - [[kb/mitre/techniques/T1587.002-code-signing-certificates|T1587.002 Code Signing Certificates]]
  - [[kb/mitre/techniques/T1587.003-digital-certificates|T1587.003 Digital Certificates]]
  - [[kb/mitre/techniques/T1587.004-exploits|T1587.004 Exploits]]
- [[kb/mitre/techniques/T1588-obtain-capabilities|T1588 Obtain Capabilities]]
  - [[kb/mitre/techniques/T1588.001-malware|T1588.001 Malware]]
  - [[kb/mitre/techniques/T1588.002-tool|T1588.002 Tool]]
  - [[kb/mitre/techniques/T1588.003-code-signing-certificates|T1588.003 Code Signing Certificates]]
  - [[kb/mitre/techniques/T1588.004-digital-certificates|T1588.004 Digital Certificates]]
  - [[kb/mitre/techniques/T1588.005-exploits|T1588.005 Exploits]]
  - [[kb/mitre/techniques/T1588.006-vulnerabilities|T1588.006 Vulnerabilities]]
  - [[kb/mitre/techniques/T1588.007-artificial-intelligence|T1588.007 Artificial Intelligence]]
- [[kb/mitre/techniques/T1608-stage-capabilities|T1608 Stage Capabilities]]
  - [[kb/mitre/techniques/T1608.001-upload-malware|T1608.001 Upload Malware]]
  - [[kb/mitre/techniques/T1608.002-upload-tool|T1608.002 Upload Tool]]
  - [[kb/mitre/techniques/T1608.003-install-digital-certificate|T1608.003 Install Digital Certificate]]
  - [[kb/mitre/techniques/T1608.004-drive-by-target|T1608.004 Drive-by Target]]
  - [[kb/mitre/techniques/T1608.005-link-target|T1608.005 Link Target]]
  - [[kb/mitre/techniques/T1608.006-seo-poisoning|T1608.006 SEO Poisoning]]
- [[kb/mitre/techniques/T1650-acquire-access|T1650 Acquire Access]]
- [[kb/mitre/techniques/T1683-generate-content|T1683 Generate Content]]
  - [[kb/mitre/techniques/T1683.001-written-content|T1683.001 Written Content]]
  - [[kb/mitre/techniques/T1683.002-audio-visual-content|T1683.002 Audio-Visual Content]]

## References

None.
