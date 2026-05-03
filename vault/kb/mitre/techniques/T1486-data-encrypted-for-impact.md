---
title: "Data Encrypted for Impact"
mitre_id: "T1486"
type: "technique"
stix_id: "attack-pattern--b80d107d-fa0d-4b60-9684-b0433e8bdba0"
created: "2019-03-15T13:59:30.390Z"
modified: "2025-10-24T17:49:16.589Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Oleg Kolesnikov, Securonix"
  - "Mayuresh Dani, Qualys"
  - "Harshal Tupsamudre, Qualys"
  - "Travis Smith, Qualys"
  - "ExtraHop"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1486"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1486"
    url: "https://attack.mitre.org/techniques/T1486"
  - source_name: "CarbonBlack Conti July 2020"
    url: "https://www.carbonblack.com/blog/tau-threat-discovery-conti-ransomware/"
  - source_name: "FireEye WannaCry 2017"
    url: "https://www.fireeye.com/blog/threat-research/2017/05/wannacry-malware-profile.html"
  - source_name: "Rhino S3 Ransomware Part 1"
    url: "https://rhinosecuritylabs.com/aws/s3-ransomware-part-1-attack-vector/"
  - source_name: "Halcyon AWS Ransomware 2025"
    url: "https://www.halcyon.ai/blog/abusing-aws-native-services-ransomware-encrypting-s3-buckets-with-sse-c"
  - source_name: "Varonis"
    url: "https://www.varonis.com/blog/vmware-esxi-in-the-line-of-ransomware-fire"
  - source_name: "Crowdstrike Hypervisor Jackpotting Pt 2 2021"
    url: "https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/"
  - source_name: "NHS Digital Egregor Nov 2020"
    url: "https://digital.nhs.uk/cyber-alerts/2020/cc-3681#summary"
  - source_name: "US-CERT Ransomware 2016"
    url: "https://www.us-cert.gov/ncas/alerts/TA16-091A"
  - source_name: "US-CERT NotPetya 2017"
    url: "https://www.us-cert.gov/ncas/alerts/TA17-181A"
  - source_name: "US-CERT SamSam 2018"
    url: "https://www.us-cert.gov/ncas/alerts/AA18-337A"
generated_by: "attackstack build.py"
tags:
  - "cia/availablity"
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/impact"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0040"
platforms:
  - "ESXi"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type:
  - "Availability"
data_sources: []
data_components:
  - "DC0023"
  - "DC0032"
  - "DC0039"
  - "DC0061"
  - "DC0064"
tools: []
---

Adversaries may encrypt data on target systems or on large numbers of systems in a network to interrupt availability to system and network resources. They can attempt to render stored data inaccessible by encrypting files or data on local and remote drives and withholding access to a decryption key. This may be done in order to extract monetary compensation from a victim in exchange for decryption or a decryption key (ransomware) or to render data permanently inaccessible in cases where the key is not saved or transmitted.([US-CERT Ransomware 2016](https://www.us-cert.gov/ncas/alerts/TA16-091A))([FireEye WannaCry 2017](https://www.fireeye.com/blog/threat-research/2017/05/wannacry-malware-profile.html))([US-CERT NotPetya 2017](https://www.us-cert.gov/ncas/alerts/TA17-181A))([US-CERT SamSam 2018](https://www.us-cert.gov/ncas/alerts/AA18-337A))

In the case of ransomware, it is typical that common user files like Office documents, PDFs, images, videos, audio, text, and source code files will be encrypted (and often renamed and/or tagged with specific file markers). Adversaries may need to first employ other behaviors, such as [[kb/mitre/techniques/T1222-file-and-directory-permissions-modification|File and Directory Permissions Modification]] or [[kb/mitre/techniques/T1529-system-shutdown-reboot|System Shutdown/Reboot]], in order to unlock and/or gain access to manipulate these files.([CarbonBlack Conti July 2020](https://www.carbonblack.com/blog/tau-threat-discovery-conti-ransomware/)) In some cases, adversaries may encrypt critical system files, disk partitions, and the MBR.([US-CERT NotPetya 2017](https://www.us-cert.gov/ncas/alerts/TA17-181A)) Adversaries may also encrypt virtual machines hosted on ESXi or other hypervisors.([Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/)) 

To maximize impact on the target organization, malware designed for encrypting data may have worm-like features to propagate across a network by leveraging other attack techniques like [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]], [[kb/mitre/techniques/T1003-os-credential-dumping|OS Credential Dumping]], and [[kb/mitre/techniques/T1021.002-smb-windows-admin-shares|SMB/Windows Admin Shares]].([FireEye WannaCry 2017](https://www.fireeye.com/blog/threat-research/2017/05/wannacry-malware-profile.html))([US-CERT NotPetya 2017](https://www.us-cert.gov/ncas/alerts/TA17-181A)) Encryption malware may also leverage [[kb/mitre/techniques/T1491.001-internal-defacement|Internal Defacement]], such as changing victim wallpapers or ESXi server login messages, or otherwise intimidate victims by sending ransom notes or other messages to connected printers (known as "print bombing").([NHS Digital Egregor Nov 2020](https://digital.nhs.uk/cyber-alerts/2020/cc-3681#summary))([Varonis](https://www.varonis.com/blog/vmware-esxi-in-the-line-of-ransomware-fire))

In cloud environments, storage objects within compromised accounts may also be encrypted.([Rhino S3 Ransomware Part 1](https://rhinosecuritylabs.com/aws/s3-ransomware-part-1-attack-vector/)) For example, in AWS environments, adversaries may leverage services such as AWS’s Server-Side Encryption with Customer Provided Keys (SSE-C) to encrypt data.([Halcyon AWS Ransomware 2025](https://www.halcyon.ai/blog/abusing-aws-native-services-ransomware-encrypting-s3-buckets-with-sse-c))

**Tactics:** [[kb/mitre/tactics/TA0040-impact|TA0040 Impact]]  
**Technique:** [[kb/mitre/techniques/T1486-data-encrypted-for-impact|T1486 Data Encrypted for Impact]]

- [[ws/mitre/techniques/T1486-data-encrypted-for-impact-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0215 Detection of Multi-Platform File Encryption for Impact](https://attack.mitre.org/detectionstrategies/DET0215)

## Data Components

- [[kb/mitre/data-components/DC0023-cloud-storage-modification|DC0023 Cloud Storage Modification]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [CarbonBlack Conti July 2020](https://www.carbonblack.com/blog/tau-threat-discovery-conti-ransomware/)
- [FireEye WannaCry 2017](https://www.fireeye.com/blog/threat-research/2017/05/wannacry-malware-profile.html)
- [Rhino S3 Ransomware Part 1](https://rhinosecuritylabs.com/aws/s3-ransomware-part-1-attack-vector/)
- [Halcyon AWS Ransomware 2025](https://www.halcyon.ai/blog/abusing-aws-native-services-ransomware-encrypting-s3-buckets-with-sse-c)
- [Varonis](https://www.varonis.com/blog/vmware-esxi-in-the-line-of-ransomware-fire)
- [Crowdstrike Hypervisor Jackpotting Pt 2 2021](https://www.crowdstrike.com/en-us/blog/hypervisor-jackpotting-ecrime-actors-increase-targeting-of-esxi-servers/)
- [NHS Digital Egregor Nov 2020](https://digital.nhs.uk/cyber-alerts/2020/cc-3681#summary)
- [US-CERT Ransomware 2016](https://www.us-cert.gov/ncas/alerts/TA16-091A)
- [US-CERT NotPetya 2017](https://www.us-cert.gov/ncas/alerts/TA17-181A)
- [US-CERT SamSam 2018](https://www.us-cert.gov/ncas/alerts/AA18-337A)
