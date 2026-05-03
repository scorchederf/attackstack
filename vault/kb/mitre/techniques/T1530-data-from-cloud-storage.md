---
title: "Data from Cloud Storage"
mitre_id: "T1530"
type: "technique"
stix_id: "attack-pattern--3298ce88-1628-43b1-87d9-0b5336b193d7"
created: "2019-08-30T18:07:27.741Z"
modified: "2025-10-24T17:48:37.187Z"
version: "2.2"
domains:
  - "enterprise-attack"
contributors:
  - "Netskope"
  - "Praetorian"
  - "AppOmni"
  - "Arun Seelagan, CISA"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1530"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1530"
    url: "https://attack.mitre.org/techniques/T1530"
  - source_name: "Amazon S3 Security, 2019"
    url: "https://aws.amazon.com/premiumsupport/knowledge-center/secure-s3-resources/"
  - source_name: "Microsoft Azure Storage Security, 2019"
    url: "https://docs.microsoft.com/en-us/azure/storage/common/storage-security-guide"
  - source_name: "Wired Magecart S3 Buckets, 2019"
    url: "https://www.wired.com/story/magecart-amazon-cloud-hacks/"
  - source_name: "Google Cloud Storage Best Practices, 2019"
    url: "https://cloud.google.com/storage/docs/best-practices"
  - source_name: "HIPAA Journal S3 Breach, 2017"
    url: "https://www.hipaajournal.com/47gb-medical-records-unsecured-amazon-s3-bucket/"
  - source_name: "Rclone-mega-extortion_05_2021"
    url: "https://redcanary.com/blog/rclone-mega-extortion/"
  - source_name: "Trend Micro S3 Exposed PII, 2017"
    url: "https://www.trendmicro.com/vinfo/us/security/news/virtualization-and-cloud/a-misconfigured-amazon-s3-exposed-almost-50-thousand-pii-in-australia"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/office-suite"
  - "os/saas"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "IaaS"
  - "Office Suite"
  - "SaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0013"
  - "DC0025"
  - "DC0085"
tools:
  - "S0677"
  - "S1091"
  - "S0683"
  - "S9009"
---

Adversaries may access data from cloud storage.

Many IaaS providers offer solutions for online data object storage such as Amazon S3, Azure Storage, and Google Cloud Storage. Similarly, SaaS enterprise platforms such as Office 365 and Google Workspace provide cloud-based document storage to users through services such as OneDrive and Google Drive, while SaaS application providers such as Slack, Confluence, Salesforce, and Dropbox may provide cloud storage solutions as a peripheral or primary use case of their platform. 

In some cases, as with IaaS-based cloud storage, there exists no overarching application (such as SQL or Elasticsearch) with which to interact with the stored objects: instead, data from these solutions is retrieved directly though the [[kb/mitre/techniques/T1059.009-cloud-api|Cloud API]]. In SaaS applications, adversaries may be able to collect this data directly from APIs or backend cloud storage objects, rather than through their front-end application or interface (i.e., [[kb/mitre/techniques/T1213-data-from-information-repositories|Data from Information Repositories]]). 

Adversaries may collect sensitive data from these cloud storage solutions. Providers typically offer security guides to help end users configure systems, though misconfigurations are a common problem.([Amazon S3 Security, 2019](https://aws.amazon.com/premiumsupport/knowledge-center/secure-s3-resources/))([Microsoft Azure Storage Security, 2019](https://docs.microsoft.com/en-us/azure/storage/common/storage-security-guide))([Google Cloud Storage Best Practices, 2019](https://cloud.google.com/storage/docs/best-practices)) There have been numerous incidents where cloud storage has been improperly secured, typically by unintentionally allowing public access to unauthenticated users, overly-broad access by all users, or even access for any anonymous person outside the control of the Identity Access Management system without even needing basic user permissions.

This open access may expose various types of sensitive data, such as credit cards, personally identifiable information, or medical records.([Trend Micro S3 Exposed PII, 2017](https://www.trendmicro.com/vinfo/us/security/news/virtualization-and-cloud/a-misconfigured-amazon-s3-exposed-almost-50-thousand-pii-in-australia))([Wired Magecart S3 Buckets, 2019](https://www.wired.com/story/magecart-amazon-cloud-hacks/))([HIPAA Journal S3 Breach, 2017](https://www.hipaajournal.com/47gb-medical-records-unsecured-amazon-s3-bucket/))([Rclone-mega-extortion_05_2021](https://redcanary.com/blog/rclone-mega-extortion/))

Adversaries may also obtain then abuse leaked credentials from source repositories, logs, or other means as a way to gain access to cloud storage objects.

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1530-data-from-cloud-storage|T1530 Data from Cloud Storage]]

- [[ws/mitre/techniques/T1530-data-from-cloud-storage-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0484 Multi-Platform Cloud Storage Exfiltration Behavior Chain](https://attack.mitre.org/detectionstrategies/DET0484)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0013-user-account-metadata|DC0013 User Account Metadata]]
- [[kb/mitre/data-components/DC0025-cloud-storage-access|DC0025 Cloud Storage Access]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Amazon S3 Security, 2019](https://aws.amazon.com/premiumsupport/knowledge-center/secure-s3-resources/)
- [Microsoft Azure Storage Security, 2019](https://docs.microsoft.com/en-us/azure/storage/common/storage-security-guide)
- [Wired Magecart S3 Buckets, 2019](https://www.wired.com/story/magecart-amazon-cloud-hacks/)
- [Google Cloud Storage Best Practices, 2019](https://cloud.google.com/storage/docs/best-practices)
- [HIPAA Journal S3 Breach, 2017](https://www.hipaajournal.com/47gb-medical-records-unsecured-amazon-s3-bucket/)
- [Rclone-mega-extortion_05_2021](https://redcanary.com/blog/rclone-mega-extortion/)
- [Trend Micro S3 Exposed PII, 2017](https://www.trendmicro.com/vinfo/us/security/news/virtualization-and-cloud/a-misconfigured-amazon-s3-exposed-almost-50-thousand-pii-in-australia)
