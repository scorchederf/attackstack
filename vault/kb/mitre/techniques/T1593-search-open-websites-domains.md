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
data_sources: []
data_components: []
tools: []
---

Adversaries may search freely available websites and/or domains for information about victims that can be used during targeting. Information about victims may be available in various online sites, such as social media, new sites, or those hosting information about business operations such as hiring or requested/rewarded contracts.(Citation: Cyware Social Media)(Citation: SecurityTrails Google Hacking)(Citation: ExploitDB GoogleHacking)

Adversaries may search in different online sites depending on what information they seek to gather. Information from these sources may reveal opportunities for other forms of reconnaissance (ex: [Phishing for Information](https://attack.mitre.org/techniques/T1598) or [Search Open Technical Databases](https://attack.mitre.org/techniques/T1596)), establishing operational resources (ex: [Establish Accounts](https://attack.mitre.org/techniques/T1585) or [Compromise Accounts](https://attack.mitre.org/techniques/T1586)), and/or initial access (ex: [External Remote Services](https://attack.mitre.org/techniques/T1133) or [Phishing](https://attack.mitre.org/techniques/T1566)).

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1593-search-open-websites-domains|T1593 Search Open Websites/Domains]]

- [[ws/mitre/techniques/T1593-search-open-websites-domains-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1593](https://attack.mitre.org/techniques/T1593)
- [SecurityTrails Google Hacking](https://www.recordedfuture.com/threat-intelligence-101/threat-analysis-techniques/google-dorks)
- [Cyware Social Media](https://cyware.com/news/how-hackers-exploit-social-media-to-break-into-your-company-88e8da8e)
- [ExploitDB GoogleHacking](https://www.exploit-db.com/google-hacking-database)
