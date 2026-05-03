---
title: "Compromise Accounts"
mitre_id: "T1586"
type: "technique"
stix_id: "attack-pattern--81033c3b-16a4-46e4-8fed-9b030dd03c4a"
created: "2020-10-01T01:17:15.965Z"
modified: "2025-10-24T17:49:02.015Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1586"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1586"
    url: "https://attack.mitre.org/techniques/T1586"
  - source_name: "AnonHBGary"
    url: "https://arstechnica.com/tech-policy/2011/02/anonymous-speaks-the-inside-story-of-the-hbgary-hack/"
  - source_name: "Microsoft DEV-0537"
    url: "https://www.microsoft.com/security/blog/2022/03/22/dev-0537-criminal-actor-targeting-organizations-for-data-exfiltration-and-destruction/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/resource-development"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0042"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0052"
  - "DC0085"
tools: []
---

Adversaries may compromise accounts with services that can be used during targeting. For operations incorporating social engineering, the utilization of an online persona may be important. Rather than creating and cultivating accounts (i.e. [[kb/mitre/techniques/T1585-establish-accounts|Establish Accounts]]), adversaries may compromise existing accounts. Utilizing an existing persona may engender a level of trust in a potential victim if they have a relationship, or knowledge of, the compromised persona. 

A variety of methods exist for compromising accounts, such as gathering credentials via [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]], purchasing credentials from third-party sites, brute forcing credentials (ex: password reuse from breach credential dumps), or paying employees, suppliers or business partners for access to credentials.([AnonHBGary](https://arstechnica.com/tech-policy/2011/02/anonymous-speaks-the-inside-story-of-the-hbgary-hack/))([Microsoft DEV-0537](https://www.microsoft.com/security/blog/2022/03/22/dev-0537-criminal-actor-targeting-organizations-for-data-exfiltration-and-destruction/)) Prior to compromising accounts, adversaries may conduct Reconnaissance to inform decisions about which accounts to compromise to further their operation.

Personas may exist on a single site or across multiple sites (ex: Facebook, LinkedIn, Twitter, Google, etc.). Compromised accounts may require additional development, this could include filling out or modifying profile information, further developing social networks, or incorporating photos.

Adversaries may directly leverage compromised email accounts for [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]] or [[kb/mitre/techniques/T1566-phishing|Phishing]].

**Tactics:** [[kb/mitre/tactics/TA0042-resource-development|TA0042 Resource Development]]  
**Technique:** [[kb/mitre/techniques/T1586-compromise-accounts|T1586 Compromise Accounts]]

- [[ws/mitre/techniques/T1586-compromise-accounts-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0876 Detection of Compromise Accounts](https://attack.mitre.org/detectionstrategies/DET0876)

## Data Components

- [[kb/mitre/data-components/DC0052-social-media|DC0052 Social Media]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [AnonHBGary](https://arstechnica.com/tech-policy/2011/02/anonymous-speaks-the-inside-story-of-the-hbgary-hack/)
- [Microsoft DEV-0537](https://www.microsoft.com/security/blog/2022/03/22/dev-0537-criminal-actor-targeting-organizations-for-data-exfiltration-and-destruction/)
