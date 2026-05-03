---
title: "Rogue Domain Controller"
mitre_id: "T1207"
type: "technique"
stix_id: "attack-pattern--564998d8-ab3e-4123-93fb-eccaa6b9714a"
created: "2018-04-18T17:59:24.739Z"
modified: "2026-04-16T20:07:52.911Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Vincent Le Toux"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1207"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1207"
    url: "https://attack.mitre.org/techniques/T1207"
  - source_name: "DCShadow Blog"
    url: "https://www.dcshadow.com/"
  - source_name: "Adsecurity Mimikatz Guide"
    url: "https://adsecurity.org/?page_id=1821"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/windows"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0066"
  - "DC0071"
  - "DC0084"
  - "DC0085"
  - "DC0087"
tools:
  - "S0002"
---

Adversaries may register a rogue Domain Controller to enable manipulation of Active Directory data. DCShadow may be used to create a rogue Domain Controller (DC). DCShadow is a method of manipulating Active Directory (AD) data, including objects and schemas, by registering (or reusing an inactive registration) and simulating the behavior of a DC. ([DCShadow Blog](https://www.dcshadow.com/)) Once registered, a rogue DC may be able to inject and replicate changes into AD infrastructure for any domain object, including credentials and keys.

Registering a rogue DC involves creating a new server and nTDSDSA objects in the Configuration partition of the AD schema, which requires Administrator privileges (either Domain or local to the DC) or the KRBTGT hash. ([Adsecurity Mimikatz Guide](https://adsecurity.org/?page_id=1821))

This technique may bypass system logging and security monitors such as security information and event management (SIEM) products (since actions taken on a rogue DC may not be reported to these sensors). ([DCShadow Blog](https://www.dcshadow.com/)) The technique may also be used to alter and delete replication and other associated metadata to obstruct forensic analysis. Adversaries may also utilize this technique to perform [[kb/mitre/techniques/T1134.005-sid-history-injection|SID-History Injection]] and/or manipulate AD objects (such as accounts, access control lists, schemas) to establish backdoors for Persistence. ([DCShadow Blog](https://www.dcshadow.com/))

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1207-rogue-domain-controller|T1207 Rogue Domain Controller]]

- [[ws/mitre/techniques/T1207-rogue-domain-controller-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/mimikatz_s0002|Mimikatz (S0002)]]

## Detection

- [DET0276 Detection Strategy for Rogue Domain Controller (DCShadow) Registration and Replication Abuse](https://attack.mitre.org/detectionstrategies/DET0276)

## Data Components

- [[kb/mitre/data-components/DC0066-active-directory-object-modification|DC0066 Active Directory Object Modification]]
- [[kb/mitre/data-components/DC0071-active-directory-object-access|DC0071 Active Directory Object Access]]
- [[kb/mitre/data-components/DC0084-active-directory-credential-request|DC0084 Active Directory Credential Request]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]
- [[kb/mitre/data-components/DC0087-active-directory-object-creation|DC0087 Active Directory Object Creation]]

## References

- [DCShadow Blog](https://www.dcshadow.com/)
- [Adsecurity Mimikatz Guide](https://adsecurity.org/?page_id=1821)
