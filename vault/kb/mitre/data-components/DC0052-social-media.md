---
title: "Social Media"
mitre_id: "DC0052"
type: "data-component"
stix_id: "x-mitre-data-component--8fb2f315-1aca-4cef-ae0d-8105e1f95985"
created: "2021-10-20T15:05:19.273Z"
modified: "2025-10-21T15:10:28.402Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/datacomponents/DC0052"
external_references:
  - source_name: "mitre-attack"
    external_id: "DC0052"
    url: "https://attack.mitre.org/datacomponents/DC0052"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/data-component"
data_source: ""
detects: []
---

Established, compromised, or otherwise acquired by adversaries to conduct reconnaissance, influence operations, social engineering, or other cyber threats.

*Data Collection Measures:*

- API Monitoring	
    - Social media APIs (e.g., Twitter API, Facebook Graph API) can extract behavioral patterns of accounts.
- Web Scraping
    - Extracts public profile data, friend lists, or interactions to identify impersonation attempts.
- Threat Intelligence Feeds	
    - External feeds track malicious personas linked to disinformation campaigns or phishing.
- OSINT Tools
    - Maltego, SpiderFoot, and OpenCTI can map social media persona relationships.
- Endpoint Detection	
    - EDR logs user behavior and alerts on suspicious social media interactions.
- SIEM Logging
    - Detects access to known phishing pages or social media abuse via proxy logs.
- Dark Web Monitoring	
    - Identifies compromised social media credentials being sold.

- [[ws/mitre/data-components/DC0052-social-media-note|Note does not exist, click to create]]

## Data Source

None.

## Detects Techniques

None.

## References

None.
