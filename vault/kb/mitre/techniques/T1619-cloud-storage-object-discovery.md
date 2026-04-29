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
data_sources: []
data_components: []
tools:
  - "S1091"
  - "S0683"
  - "S9009"
---

Adversaries may enumerate objects in cloud storage infrastructure. Adversaries may use this information during automated discovery to shape follow-on behaviors, including requesting all or specific objects from cloud storage.  Similar to [File and Directory Discovery](https://attack.mitre.org/techniques/T1083) on a local host, after identifying available storage services (i.e. [Cloud Infrastructure Discovery](https://attack.mitre.org/techniques/T1580)) adversaries may access the contents/objects stored in cloud infrastructure.

Cloud service providers offer APIs allowing users to enumerate objects stored within cloud storage. Examples include ListObjectsV2 in AWS (Citation: ListObjectsV2) and List Blobs in Azure(Citation: List Blobs) .

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1619-cloud-storage-object-discovery|T1619 Cloud Storage Object Discovery]]

- [[ws/mitre/techniques/T1619-cloud-storage-object-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1619](https://attack.mitre.org/techniques/T1619)
- [ListObjectsV2](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html)
- [List Blobs](https://docs.microsoft.com/en-us/rest/api/storageservices/list-blobs)
