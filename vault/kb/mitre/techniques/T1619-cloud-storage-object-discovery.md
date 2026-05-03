---
title: "Cloud Storage Object Discovery"
mitre_id: "T1619"
type: "technique"
stix_id: "attack-pattern--8565825b-21c8-4518-b75e-cbc4c717a156"
created: "2021-10-01T17:58:26.445Z"
modified: "2025-10-24T17:49:03.853Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Regina Elwell"
  - "Isif Ibrahima, Mandiant"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1619"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1619"
    url: "https://attack.mitre.org/techniques/T1619"
  - source_name: "ListObjectsV2"
    url: "https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html"
  - source_name: "List Blobs"
    url: "https://docs.microsoft.com/en-us/rest/api/storageservices/list-blobs"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "IaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0017"
  - "DC0025"
tools:
  - "S1091"
  - "S0683"
  - "S9009"
---

Adversaries may enumerate objects in cloud storage infrastructure. Adversaries may use this information during automated discovery to shape follow-on behaviors, including requesting all or specific objects from cloud storage.  Similar to [[kb/mitre/techniques/T1083-file-and-directory-discovery|File and Directory Discovery]] on a local host, after identifying available storage services (i.e. [[kb/mitre/techniques/T1580-cloud-infrastructure-discovery|Cloud Infrastructure Discovery]]) adversaries may access the contents/objects stored in cloud infrastructure.

Cloud service providers offer APIs allowing users to enumerate objects stored within cloud storage. Examples include ListObjectsV2 in AWS ([ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html)) and List Blobs in Azure([List Blobs](https://docs.microsoft.com/en-us/rest/api/storageservices/list-blobs)) .

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1619-cloud-storage-object-discovery|T1619 Cloud Storage Object Discovery]]

- [[ws/mitre/techniques/T1619-cloud-storage-object-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0578 Detection Strategy for Cloud Storage Object Discovery](https://attack.mitre.org/detectionstrategies/DET0578)

## Data Components

- [[kb/mitre/data-components/DC0017-cloud-storage-enumeration|DC0017 Cloud Storage Enumeration]]
- [[kb/mitre/data-components/DC0025-cloud-storage-access|DC0025 Cloud Storage Access]]

## References

- [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html)
- [List Blobs](https://docs.microsoft.com/en-us/rest/api/storageservices/list-blobs)
