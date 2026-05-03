---
title: "Response Content"
mitre_id: "DC0104"
type: "data-component"
stix_id: "x-mitre-data-component--0dcbbf4f-929c-489a-b66b-9b820d3f7f0e"
created: "2021-10-20T15:05:19.275Z"
modified: "2025-11-12T22:03:39.105Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0104"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0104"
    url: "https://attack.mitre.org/datacomponents/DC0104"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Captured network traffic that provides details about responses received during an internet scan. This data includes both protocol header values (e.g., HTTP status codes, IP headers, or DNS response codes) and response body content (e.g., HTML, JSON, or raw data). Examples:

- HTTP Scan: A web server responds to a probe with an HTTP 200 status code and an HTML body indicating the default page is accessible.
- DNS Scan: A DNS server replies to a query with a resolved IP address for a domain, along with details like Time-To-Live (TTL) and authoritative information.
- TCP Banner Grab: A service listening on a port (e.g., SSH or FTP) responds with a banner containing service name, version, or other metadata.

- [[ws/mitre/data-components/DC0104-response-content-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
