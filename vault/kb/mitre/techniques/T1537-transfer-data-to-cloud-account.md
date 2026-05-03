---
title: "Transfer Data to Cloud Account"
mitre_id: "T1537"
type: "technique"
stix_id: "attack-pattern--d4bdbdea-eaec-4071-b4f9-5105e12ea4b6"
created: "2019-08-30T13:03:04.038Z"
modified: "2025-10-24T17:49:27.409Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
  - "Darin Smith, Cisco"
  - "ExtraHop"
  - "Gabriel Currie"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1537"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1537"
    url: "https://attack.mitre.org/techniques/T1537"
  - source_name: "AWS EBS Snapshot Sharing"
    url: "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-modifying-snapshot-permissions.html"
  - source_name: "TLDRSec AWS Attacks"
    url: "https://tldrsec.com/p/blog-lesser-known-aws-attacks"
  - source_name: "Azure Shared Access Signature"
    url: "https://docs.microsoft.com/en-us/rest/api/storageservices/delegate-access-with-shared-access-signature"
  - source_name: "Azure Blob Snapshots"
    url: "https://docs.microsoft.com/en-us/azure/storage/blobs/snapshots-overview"
  - source_name: "Microsoft Azure Storage Shared Access Signature"
    url: "https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview"
  - source_name: "DOJ GRU Indictment Jul 2018"
    url: "https://cdn.cnn.com/cnn/2018/images/07/13/gru.indictment.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/office-suite"
  - "os/saas"
  - "tactic/exfiltration"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0010"
platforms:
  - "IaaS"
  - "Office Suite"
  - "SaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0023"
  - "DC0027"
  - "DC0038"
  - "DC0057"
  - "DC0058"
  - "DC0062"
  - "DC0085"
tools: []
---

Adversaries may exfiltrate data by transferring the data, including through sharing/syncing and creating backups of cloud environments, to another cloud account they control on the same service.

A defender who is monitoring for large transfers to outside the cloud environment through normal file transfers or over command and control channels may not be watching for data transfers to another account within the same cloud provider. Such transfers may utilize existing cloud provider APIs and the internal address space of the cloud provider to blend into normal traffic or avoid data transfers over external network interfaces.([TLDRSec AWS Attacks](https://tldrsec.com/p/blog-lesser-known-aws-attacks))

Adversaries may also use cloud-native mechanisms to share victim data with adversary-controlled cloud accounts, such as creating anonymous file sharing links or, in Azure, a shared access signature (SAS) URI.([Microsoft Azure Storage Shared Access Signature](https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview))

Incidents have been observed where adversaries have created backups of cloud instances and transferred them to separate accounts.([DOJ GRU Indictment Jul 2018](https://cdn.cnn.com/cnn/2018/images/07/13/gru.indictment.pdf)) 

**Tactics:** [[kb/mitre/tactics/TA0010-exfiltration|TA0010 Exfiltration]]  
**Technique:** [[kb/mitre/techniques/T1537-transfer-data-to-cloud-account|T1537 Transfer Data to Cloud Account]]

- [[ws/mitre/techniques/T1537-transfer-data-to-cloud-account-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0573 Cross-Platform Detection of Data Transfer to Cloud Account](https://attack.mitre.org/detectionstrategies/DET0573)

## Data Components

- [[kb/mitre/data-components/DC0023-cloud-storage-modification|DC0023 Cloud Storage Modification]]
- [[kb/mitre/data-components/DC0027-cloud-storage-metadata|DC0027 Cloud Storage Metadata]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0057-snapshot-creation|DC0057 Snapshot Creation]]
- [[kb/mitre/data-components/DC0058-snapshot-modification|DC0058 Snapshot Modification]]
- [[kb/mitre/data-components/DC0062-snapshot-metadata|DC0062 Snapshot Metadata]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [TLDRSec AWS Attacks](https://tldrsec.com/p/blog-lesser-known-aws-attacks)
- [Microsoft Azure Storage Shared Access Signature](https://learn.microsoft.com/en-us/azure/storage/common/storage-sas-overview)
- [DOJ GRU Indictment Jul 2018](https://cdn.cnn.com/cnn/2018/images/07/13/gru.indictment.pdf)
