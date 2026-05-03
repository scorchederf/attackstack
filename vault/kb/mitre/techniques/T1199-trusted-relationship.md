---
title: "Trusted Relationship"
mitre_id: "T1199"
type: "technique"
stix_id: "attack-pattern--9fa07bef-9c81-421e-a8e5-ad4366c5a925"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-11-12T15:42:52.705Z"
version: "2.4"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
  - "ExtraHop"
  - "Jannie Li, Microsoft Threat Intelligence\u202fCenter\u202f(MSTIC)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1199"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1199"
    url: "https://attack.mitre.org/techniques/T1199"
  - source_name: "CISA IT Service Providers"
    url: "https://us-cert.cisa.gov/APTs-Targeting-IT-Service-Provider-Customers"
  - source_name: "Office 365 Delegated Administration"
    url: "https://support.microsoft.com/en-us/topic/partners-offer-delegated-administration-26530dc0-ebba-415b-86b1-b55bc06b073e?ui=en-us&rs=en-us&ad=us"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/initial-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0001"
platforms:
  - "IaaS"
  - "Identity Provider"
  - "Linux"
  - "macOS"
  - "Office Suite"
  - "SaaS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0038"
  - "DC0067"
  - "DC0082"
  - "DC0085"
  - "DC0088"
tools: []
---

Adversaries may breach or otherwise leverage organizations who have access to intended victims. Access through trusted third party relationship abuses an existing connection that may not be protected or receives less scrutiny than standard mechanisms of gaining access to a network.

Organizations often grant elevated access to second or third-party external providers in order to allow them to manage internal systems as well as cloud-based environments. Some examples of these relationships include IT services contractors, managed security providers, infrastructure contractors (e.g. HVAC, elevators, physical security). The third-party provider's access may be intended to be limited to the infrastructure being maintained, but may exist on the same network as the rest of the enterprise. As such, [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]] used by the other party for access to internal network systems may be compromised and used.([CISA IT Service Providers](https://us-cert.cisa.gov/APTs-Targeting-IT-Service-Provider-Customers))

In Office 365 environments, organizations may grant Microsoft partners or resellers delegated administrator permissions. By compromising a partner or reseller account, an adversary may be able to leverage existing delegated administrator relationships or send new delegated administrator offers to clients in order to gain administrative control over the victim tenant.([Office 365 Delegated Administration](https://support.microsoft.com/en-us/topic/partners-offer-delegated-administration-26530dc0-ebba-415b-86b1-b55bc06b073e?ui=en-us&rs=en-us&ad=us))

**Tactics:** [[kb/mitre/tactics/TA0001-initial-access|TA0001 Initial Access]]  
**Technique:** [[kb/mitre/techniques/T1199-trusted-relationship|T1199 Trusted Relationship]]

- [[ws/mitre/techniques/T1199-trusted-relationship-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0488 Detect abuse of Trusted Relationships (third-party and delegated admin access)](https://attack.mitre.org/detectionstrategies/DET0488)

## Data Components

- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [CISA IT Service Providers](https://us-cert.cisa.gov/APTs-Targeting-IT-Service-Provider-Customers)
- [Office 365 Delegated Administration](https://support.microsoft.com/en-us/topic/partners-offer-delegated-administration-26530dc0-ebba-415b-86b1-b55bc06b073e?ui=en-us&rs=en-us&ad=us)
