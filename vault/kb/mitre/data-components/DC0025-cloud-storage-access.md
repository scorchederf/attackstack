---
title: "Cloud Storage Access"
mitre_id: "DC0025"
type: "data-component"
stix_id: "x-mitre-data-component--58ef998c-f3bf-4985-b487-b1005f5c05d1"
created: "2021-10-20T15:05:19.272Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0025"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0025"
    url: "https://attack.mitre.org/datacomponents/DC0025"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Cloud storage access refers to the retrieval or interaction with data stored in cloud infrastructure. This data component includes activities such as reading, downloading, or accessing files and objects within cloud storage systems. Common examples include API calls like GetObject in AWS S3, which retrieves objects from cloud buckets. Examples: 

- AWS S3 Access: An adversary uses the `GetObject` API to retrieve sensitive data from an AWS S3 bucket.
- Azure Blob Storage Access: A user accesses a blob in Azure Storage using `Get Blob` or `Get Blob Properties`.
- Google Cloud Storage Access: An adversary uses `storage.objects.get` to download objects from - OpenStack Swift Storage Access: A user retrieves an object from OpenStack Swift using the `GET` method.

- [[ws/mitre/data-components/DC0025-cloud-storage-access-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
