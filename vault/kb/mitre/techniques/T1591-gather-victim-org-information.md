---
title: "Gather Victim Org Information"
mitre_id: "T1591"
type: "technique"
stix_id: "attack-pattern--937e4772-8441-4e4a-8bf0-8d447d667e23"
created: "2020-10-02T16:27:02.339Z"
modified: "2025-10-24T17:49:06.846Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1591"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1591"
    url: "https://attack.mitre.org/techniques/T1591"
  - source_name: "ThreatPost Broadvoice Leak"
    url: "https://threatpost.com/broadvoice-leaks-350m-records-voicemail-transcripts/160158/"
  - source_name: "SEC EDGAR Search"
    url: "https://www.sec.gov/edgar/search/"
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

Adversaries may gather information about the victim's organization that can be used during targeting. Information about an organization may include a variety of details, including the names of divisions/departments, specifics of business operations, as well as the roles and responsibilities of key employees.

Adversaries may gather this information in various ways, such as direct elicitation via [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]]. Information about an organization may also be exposed to adversaries via online or other accessible data sets (ex: [[kb/mitre/techniques/T1593.001-social-media|Social Media]] or [[kb/mitre/techniques/T1594-search-victim-owned-websites|Search Victim-Owned Websites]]).([ThreatPost Broadvoice Leak](https://threatpost.com/broadvoice-leaks-350m-records-voicemail-transcripts/160158/))([SEC EDGAR Search](https://www.sec.gov/edgar/search/)) Gathering this information may reveal opportunities for other forms of reconnaissance (ex: [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]] or [[kb/mitre/techniques/T1593-search-open-websites-domains|Search Open Websites/Domains]]), establishing operational resources (ex: [[kb/mitre/techniques/T1585-establish-accounts|Establish Accounts]] or [[kb/mitre/techniques/T1586-compromise-accounts|Compromise Accounts]]), and/or initial access (ex: [[kb/mitre/techniques/T1566-phishing|Phishing]] or [[kb/mitre/techniques/T1199-trusted-relationship|Trusted Relationship]]).

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1591-gather-victim-org-information|T1591 Gather Victim Org Information]]

- [[ws/mitre/techniques/T1591-gather-victim-org-information-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0890 Detection of Gather Victim Org Information](https://attack.mitre.org/detectionstrategies/DET0890)



## References

- [ThreatPost Broadvoice Leak](https://threatpost.com/broadvoice-leaks-350m-records-voicemail-transcripts/160158/)
- [SEC EDGAR Search](https://www.sec.gov/edgar/search/)
