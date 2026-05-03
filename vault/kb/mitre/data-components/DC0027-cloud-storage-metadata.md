---
title: "Cloud Storage Metadata"
mitre_id: "DC0027"
type: "data-component"
stix_id: "x-mitre-data-component--e214eb6d-de8f-4154-9015-6d47915fbed1"
created: "2021-10-20T15:05:19.272Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0027"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0027"
    url: "https://attack.mitre.org/datacomponents/DC0027"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Cloud Storage Metadata provides contextual information about cloud storage infrastructure and its associated activity. This data may include attributes such as storage name, size, owner, permissions, creation date, region, and activity metadata. It is essential for monitoring, auditing, and identifying anomalies in cloud storage environments. Examples: 

- AWS S3 Bucket Metadata: Metadata about an S3 bucket includes the bucket name, region, creation date, owner, storage class, and permissions.
- Azure Blob Storage Metadata: Metadata for an Azure Blob container includes container name, access level (e.g., private or public), size, and tags.
- Google Cloud Storage Metadata: Metadata includes bucket name, storage class, location, labels, lifecycle policies, and versioning status.
- OpenStack Swift Metadata: Metadata for a Swift container includes name, access level, quota, and custom attributes.

- [[ws/mitre/data-components/DC0027-cloud-storage-metadata-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
