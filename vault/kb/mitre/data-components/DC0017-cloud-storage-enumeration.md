---
title: "Cloud Storage Enumeration"
mitre_id: "DC0017"
type: "data-component"
stix_id: "x-mitre-data-component--fcc4811f-9cc8-4db5-8097-4d8242a380de"
created: "2021-10-20T15:05:19.272Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0017"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0017"
    url: "https://attack.mitre.org/datacomponents/DC0017"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Cloud Storage Enumeration involves retrieving a list of available cloud storage infrastructure, such as buckets, containers, or objects, within a cloud environment. This activity may be performed for legitimate administrative purposes or malicious reconnaissance by adversaries seeking to identify accessible storage resources.Examples:

- AWS S3 Bucket Enumeration: An AWS user lists all buckets using the `ListBuckets` API call.
- Azure Blob Storage Container Enumeration: A user retrieves a list of all containers within a storage account using the Azure Storage SDK or API.
- Google Cloud Storage Bucket Enumeration: A Google Cloud user lists all buckets within a project using the `storage.buckets.list` API.
- OpenStack Swift Container Enumeration: A user retrieves a list of containers in OpenStack Swift using the `GET` method on the storage endpoint.

- [[ws/mitre/data-components/DC0017-cloud-storage-enumeration-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
