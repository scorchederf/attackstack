---
title: "Cloud Service Dashboard"
mitre_id: "T1538"
type: "technique"
stix_id: "attack-pattern--e49920b0-6c54-40c1-9571-73723653205f"
created: "2019-08-30T18:11:24.582Z"
modified: "2025-10-24T17:49:32.022Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
  - "Obsidian Security"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1538"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1538"
    url: "https://attack.mitre.org/techniques/T1538"
  - source_name: "AWS Console Sign-in Events"
    url: "https://docs.aws.amazon.com/awscloudtrail/latest/userguide/cloudtrail-event-reference-aws-console-sign-in-events.html"
  - source_name: "Google Command Center Dashboard"
    url: "https://cloud.google.com/security-command-center/docs/quickstart-scc-dashboard"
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
  - "SaaS"
  - "Office Suite"
  - "Identity Provider"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0027"
  - "DC0038"
  - "DC0067"
tools: []
---

An adversary may use a cloud service dashboard GUI with stolen credentials to gain useful information from an operational cloud environment, such as specific services, resources, and features. For example, the GCP Command Center can be used to view all assets, review findings of potential security risks, and run additional queries, such as finding public IP addresses and open ports.([Google Command Center Dashboard](https://cloud.google.com/security-command-center/docs/quickstart-scc-dashboard))

Depending on the configuration of the environment, an adversary may be able to enumerate more information via the graphical dashboard than an API. This also allows the adversary to gain information without manually making any API requests.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1538-cloud-service-dashboard|T1538 Cloud Service Dashboard]]

- [[ws/mitre/techniques/T1538-cloud-service-dashboard-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0291 Detection of Cloud Service Dashboard Usage via GUI-Based Cloud Access](https://attack.mitre.org/detectionstrategies/DET0291)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0027-cloud-storage-metadata|DC0027 Cloud Storage Metadata]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]

## References

- [Google Command Center Dashboard](https://cloud.google.com/security-command-center/docs/quickstart-scc-dashboard)
