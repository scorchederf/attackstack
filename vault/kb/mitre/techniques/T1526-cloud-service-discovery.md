---
title: "Cloud Service Discovery"
mitre_id: "T1526"
type: "technique"
stix_id: "attack-pattern--e24fcba8-2557-4442-a139-1ee2f2e784db"
created: "2019-08-30T13:01:10.120Z"
modified: "2026-04-17T14:17:35.798Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Suzy Schapperle - Microsoft Azure Red Team"
  - "Praetorian"
  - "Thanabodi Phrakhun, I-SECURE"
  - "Arun Seelagan, CISA"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1526"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1526"
    url: "https://attack.mitre.org/techniques/T1526"
  - source_name: "Azure AD Graph API"
    url: "https://docs.microsoft.com/en-us/previous-versions/azure/ad/graph/howto/azure-ad-graph-api-operations-overview"
  - source_name: "Azure - Resource Manager API"
    url: "https://docs.microsoft.com/en-us/rest/api/resources/"
  - source_name: "Azure - Stormspotter"
    url: "https://github.com/Azure/Stormspotter"
  - source_name: "GitHub Pacu"
    url: "https://github.com/RhinoSecurityLabs/pacu"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/identity-provider"
  - "os/office-suite"
  - "os/saas"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "IaaS"
  - "Identity Provider"
  - "Office Suite"
  - "SaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0013"
  - "DC0067"
  - "DC0083"
tools:
  - "S0677"
  - "S1091"
  - "S0684"
  - "S9009"
---

An adversary may attempt to enumerate the cloud services running on a system after gaining access. These methods can differ from platform-as-a-service (PaaS), to infrastructure-as-a-service (IaaS), or software-as-a-service (SaaS). Many services exist throughout the various cloud providers and can include Continuous Integration and Continuous Delivery (CI/CD), Lambda Functions, Entra ID, etc. They may also include security services, such as AWS GuardDuty and Microsoft Defender for Cloud, and logging services, such as AWS CloudTrail and Google Cloud Audit Logs.

Adversaries may attempt to discover information about the services enabled throughout the environment. Azure tools and APIs, such as the Microsoft Graph API and Azure Resource Manager API, can enumerate resources and services, including applications, management groups, resources and policy definitions, and their relationships that are accessible by an identity.([Azure - Resource Manager API](https://docs.microsoft.com/en-us/rest/api/resources/))([Azure AD Graph API](https://docs.microsoft.com/en-us/previous-versions/azure/ad/graph/howto/azure-ad-graph-api-operations-overview))

For example, Stormspotter is an open source tool for enumerating and constructing a graph for Azure resources and services, and Pacu is an open source AWS exploitation framework that supports several methods for discovering cloud services.([Azure - Stormspotter](https://github.com/Azure/Stormspotter))([GitHub Pacu](https://github.com/RhinoSecurityLabs/pacu))

Adversaries may use the information gained to shape follow-on behaviors, such as targeting data or credentials from enumerated services or evading identified defenses through [[kb/mitre/techniques/T1685-disable-or-modify-tools|Disable or Modify Tools]] or [[kb/mitre/techniques/T1685.002-disable-or-modify-cloud-log|Disable or Modify Cloud Log]].

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1526-cloud-service-discovery|T1526 Cloud Service Discovery]]

- [[ws/mitre/techniques/T1526-cloud-service-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/roadtools_s0684|ROADTools (S0684)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0402 Detection Strategy for Cloud Service Discovery](https://attack.mitre.org/detectionstrategies/DET0402)

## Data Components

- [[kb/mitre/data-components/DC0013-user-account-metadata|DC0013 User Account Metadata]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0083-cloud-service-enumeration|DC0083 Cloud Service Enumeration]]

## References

- [Azure AD Graph API](https://docs.microsoft.com/en-us/previous-versions/azure/ad/graph/howto/azure-ad-graph-api-operations-overview)
- [Azure - Resource Manager API](https://docs.microsoft.com/en-us/rest/api/resources/)
- [Azure - Stormspotter](https://github.com/Azure/Stormspotter)
- [GitHub Pacu](https://github.com/RhinoSecurityLabs/pacu)
