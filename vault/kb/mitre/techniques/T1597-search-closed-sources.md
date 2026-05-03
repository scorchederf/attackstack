---
title: "Search Closed Sources"
mitre_id: "T1597"
type: "technique"
stix_id: "attack-pattern--a51eb150-93b1-484b-a503-e51453b127a4"
created: "2020-10-02T17:01:42.558Z"
modified: "2025-10-24T17:49:11.164Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "Barbara Louis-Sidney (OWN-CERT)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1597"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1597"
    url: "https://attack.mitre.org/techniques/T1597"
  - source_name: "ZDNET Selling Data"
    url: "https://www.zdnet.com/article/a-hacker-group-is-selling-more-than-73-million-user-records-on-the-dark-web/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/reconnaissance"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0043"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components: []
tools: []
---

Adversaries may search and gather information about victims from closed (e.g., paid, private, or otherwise not freely available) sources that can be used during targeting. Information about victims may be available for purchase from reputable private sources and databases, such as paid subscriptions to feeds of technical/threat intelligence data. Adversaries may also purchase information from less-reputable sources such as dark web or cybercrime blackmarkets.([ZDNET Selling Data](https://www.zdnet.com/article/a-hacker-group-is-selling-more-than-73-million-user-records-on-the-dark-web/))

Adversaries may search in different closed databases depending on what information they seek to gather. Information from these sources may reveal opportunities for other forms of reconnaissance (ex: [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]] or [[kb/mitre/techniques/T1593-search-open-websites-domains|Search Open Websites/Domains]]), establishing operational resources (ex: [[kb/mitre/techniques/T1587-develop-capabilities|Develop Capabilities]] or [[kb/mitre/techniques/T1588-obtain-capabilities|Obtain Capabilities]]), and/or initial access (ex: [[kb/mitre/techniques/T1133-external-remote-services|External Remote Services]] or [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]]).

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1597-search-closed-sources|T1597 Search Closed Sources]]

- [[ws/mitre/techniques/T1597-search-closed-sources-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0822 Detection of Search Closed Sources](https://attack.mitre.org/detectionstrategies/DET0822)



## References

- [ZDNET Selling Data](https://www.zdnet.com/article/a-hacker-group-is-selling-more-than-73-million-user-records-on-the-dark-web/)
