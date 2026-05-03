---
title: "Search Open Websites/Domains"
mitre_id: "T1593"
type: "technique"
stix_id: "attack-pattern--a0e6614a-7740-4b24-bd65-f1bde09fc365"
created: "2020-10-02T16:48:04.509Z"
modified: "2025-10-24T17:49:10.188Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1593"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1593"
    url: "https://attack.mitre.org/techniques/T1593"
  - source_name: "SecurityTrails Google Hacking"
    url: "https://www.recordedfuture.com/threat-intelligence-101/threat-analysis-techniques/google-dorks"
  - source_name: "Cyware Social Media"
    url: "https://cyware.com/news/how-hackers-exploit-social-media-to-break-into-your-company-88e8da8e"
  - source_name: "ExploitDB GoogleHacking"
    url: "https://www.exploit-db.com/google-hacking-database"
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

Adversaries may search freely available websites and/or domains for information about victims that can be used during targeting. Information about victims may be available in various online sites, such as social media, new sites, or those hosting information about business operations such as hiring or requested/rewarded contracts.([Cyware Social Media](https://cyware.com/news/how-hackers-exploit-social-media-to-break-into-your-company-88e8da8e))([SecurityTrails Google Hacking](https://www.recordedfuture.com/threat-intelligence-101/threat-analysis-techniques/google-dorks))([ExploitDB GoogleHacking](https://www.exploit-db.com/google-hacking-database))

Adversaries may search in different online sites depending on what information they seek to gather. Information from these sources may reveal opportunities for other forms of reconnaissance (ex: [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]] or [[kb/mitre/techniques/T1596-search-open-technical-databases|Search Open Technical Databases]]), establishing operational resources (ex: [[kb/mitre/techniques/T1585-establish-accounts|Establish Accounts]] or [[kb/mitre/techniques/T1586-compromise-accounts|Compromise Accounts]]), and/or initial access (ex: [[kb/mitre/techniques/T1133-external-remote-services|External Remote Services]] or [[kb/mitre/techniques/T1566-phishing|Phishing]]).

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1593-search-open-websites-domains|T1593 Search Open Websites/Domains]]

- [[ws/mitre/techniques/T1593-search-open-websites-domains-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0856 Detection of Search Open Websites/Domains](https://attack.mitre.org/detectionstrategies/DET0856)



## References

- [SecurityTrails Google Hacking](https://www.recordedfuture.com/threat-intelligence-101/threat-analysis-techniques/google-dorks)
- [Cyware Social Media](https://cyware.com/news/how-hackers-exploit-social-media-to-break-into-your-company-88e8da8e)
- [ExploitDB GoogleHacking](https://www.exploit-db.com/google-hacking-database)
