---
title: "Gather Victim Network Information"
mitre_id: "T1590"
type: "technique"
stix_id: "attack-pattern--9d48cab2-7929-4812-ad22-f536665f0109"
created: "2020-10-02T15:45:17.628Z"
modified: "2025-10-24T17:49:08.938Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1590"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1590"
    url: "https://attack.mitre.org/techniques/T1590"
  - source_name: "Circl Passive DNS"
    url: "https://www.circl.lu/services/passive-dns/"
  - source_name: "DNS Dumpster"
    url: "https://dnsdumpster.com/"
  - source_name: "WHOIS"
    url: "https://who.is/"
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
tools:
  - "S0677"
---

Adversaries may gather information about the victim's networks that can be used during targeting. Information about networks may include a variety of details, including administrative data (ex: IP ranges, domain names, etc.) as well as specifics regarding its topology and operations.

Adversaries may gather this information in various ways, such as direct collection actions via [[kb/mitre/techniques/T1595-active-scanning|Active Scanning]] or [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]]. Information about networks may also be exposed to adversaries via online or other accessible data sets (ex: [[kb/mitre/techniques/T1596-search-open-technical-databases|Search Open Technical Databases]]).([WHOIS](https://who.is/))([DNS Dumpster](https://dnsdumpster.com/))([Circl Passive DNS](https://www.circl.lu/services/passive-dns/)) Gathering this information may reveal opportunities for other forms of reconnaissance (ex: [[kb/mitre/techniques/T1595-active-scanning|Active Scanning]] or [[kb/mitre/techniques/T1593-search-open-websites-domains|Search Open Websites/Domains]]), establishing operational resources (ex: [[kb/mitre/techniques/T1583-acquire-infrastructure|Acquire Infrastructure]] or [[kb/mitre/techniques/T1584-compromise-infrastructure|Compromise Infrastructure]]), and/or initial access (ex: [[kb/mitre/techniques/T1199-trusted-relationship|Trusted Relationship]]).

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1590-gather-victim-network-information|T1590 Gather Victim Network Information]]

- [[ws/mitre/techniques/T1590-gather-victim-network-information-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]

## Detection

- [DET0869 Detection of Gather Victim Network Information](https://attack.mitre.org/detectionstrategies/DET0869)



## References

- [Circl Passive DNS](https://www.circl.lu/services/passive-dns/)
- [DNS Dumpster](https://dnsdumpster.com/)
- [WHOIS](https://who.is/)
