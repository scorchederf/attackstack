---
title: "Search Victim-Owned Websites"
mitre_id: "T1594"
type: "technique"
stix_id: "attack-pattern--16cdd21f-da65-4e4f-bc04-dd7d198c7b26"
created: "2020-10-02T16:51:50.306Z"
modified: "2025-10-24T17:48:26.799Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors:
  - "James P Callahan, Professional Paranoid"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1594"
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

Adversaries may search websites owned by the victim for information that can be used during targeting. Victim-owned websites may contain a variety of details, including names of departments/divisions, physical locations, and data about key employees such as names, roles, and contact info (ex: [Email Addresses](https://attack.mitre.org/techniques/T1589/002)). These sites may also have details highlighting business operations and relationships.(Citation: Comparitech Leak)

Adversaries may search victim-owned websites to gather actionable information. Information from these sources may reveal opportunities for other forms of reconnaissance (ex: [Phishing for Information](https://attack.mitre.org/techniques/T1598) or [Search Open Technical Databases](https://attack.mitre.org/techniques/T1596)), establishing operational resources (ex: [Establish Accounts](https://attack.mitre.org/techniques/T1585) or [Compromise Accounts](https://attack.mitre.org/techniques/T1586)), and/or initial access (ex: [Trusted Relationship](https://attack.mitre.org/techniques/T1199) or [Phishing](https://attack.mitre.org/techniques/T1566)).

In addition to manually browsing the website, adversaries may attempt to identify hidden directories or files that could contain additional sensitive information or vulnerable functionality. They may do this through automated activities such as [Wordlist Scanning](https://attack.mitre.org/techniques/T1595/003), as well as by leveraging files such as sitemap.xml and robots.txt.(Citation: Perez Sitemap XML 2023)(Citation: Register Robots TXT 2015) 

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1594-search-victim-owned-websites|T1594 Search Victim-Owned Websites]]

- [[ws/mitre/techniques/T1594-search-victim-owned-websites-note|Note does not exist, click to create]]

## Tools

None.

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1594](https://attack.mitre.org/techniques/T1594)
- [Perez Sitemap XML 2023](https://medium.com/@adimenia/how-attackers-can-misuse-sitemaps-to-enumerate-users-and-discover-sensitive-information-361a5065857a)
- [Comparitech Leak](https://www.comparitech.com/blog/vpn-privacy/350-million-customer-records-exposed-online/)
- [Register Robots TXT 2015](https://www.theregister.com/2015/05/19/robotstxt/)
