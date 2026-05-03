---
title: "Data from Information Repositories"
mitre_id: "T1213"
type: "technique"
stix_id: "attack-pattern--d28ef391-8ed4-45dc-bc4a-2f43abf54416"
created: "2018-04-18T17:59:24.739Z"
modified: "2025-10-24T17:49:26.262Z"
version: "3.4"
domains:
  - "enterprise-attack"
contributors:
  - "Regina Elwell"
  - "Praetorian"
  - "Milos Stojadinovic"
  - "Isif Ibrahima, Mandiant"
  - "Obsidian Security"
  - "Naveen Vijayaraghavan"
  - "Nilesh Dherange (Gurucul)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1213"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1213"
    url: "https://attack.mitre.org/techniques/T1213"
  - source_name: "Mitiga"
    url: "https://www.mitiga.io/blog/how-mitiga-found-pii-in-exposed-amazon-rds-snapshots"
  - source_name: "Atlassian Confluence Logging"
    url: "https://confluence.atlassian.com/confkb/how-to-enable-user-access-logging-182943.html"
  - source_name: "TrendMicro Exposed Redis 2020"
    url: "https://www.trendmicro.com/en_us/research/20/d/exposed-redis-instances-abused-for-remote-code-execution-cryptocurrency-mining.html"
  - source_name: "Microsoft SharePoint Logging"
    url: "https://support.office.com/en-us/article/configure-audit-settings-for-a-site-collection-a9920c97-38c0-44f2-8bcb-4cf1e2ae22d2"
  - source_name: "Sharepoint Sharing Events"
    url: "https://docs.microsoft.com/en-us/microsoft-365/compliance/use-sharing-auditing?view=o365-worldwide#sharepoint-sharing-events"
  - source_name: "Cybernews Reuters Leak 2022"
    url: "https://cybernews.com/security/thomson-reuters-leaked-terabytes-sensitive-data/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/collection"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0009"
platforms:
  - "Linux"
  - "Windows"
  - "macOS"
  - "SaaS"
  - "IaaS"
  - "Office Suite"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0025"
  - "DC0032"
  - "DC0038"
  - "DC0055"
  - "DC0064"
  - "DC0069"
  - "DC0082"
  - "DC0102"
tools:
  - "S0227"
  - "S9009"
---

Adversaries may leverage information repositories to mine valuable information. Information repositories are tools that allow for storage of information, typically to facilitate collaboration or information sharing between users, and can store a wide variety of data that may aid adversaries in further objectives, such as Credential Access, Lateral Movement, or Defense Evasion, or direct access to the target information. Adversaries may also abuse external sharing features to share sensitive documents with recipients outside of the organization (i.e., [[kb/mitre/techniques/T1537-transfer-data-to-cloud-account|Transfer Data to Cloud Account]]). 

The following is a brief list of example information that may hold potential value to an adversary and may also be found on an information repository:

* Policies, procedures, and standards
* Physical / logical network diagrams
* System architecture diagrams
* Technical system documentation
* Testing / development credentials (i.e., [[kb/mitre/techniques/T1552-unsecured-credentials|Unsecured Credentials]]) 
* Work / project schedules
* Source code snippets
* Links to network shares and other internal resources
* Contact or other sensitive information about business partners and customers, including personally identifiable information (PII) 

Information stored in a repository may vary based on the specific instance or environment. Specific common information repositories include the following:

* Storage services such as IaaS databases, enterprise databases, and more specialized platforms such as customer relationship management (CRM) databases 
* Collaboration platforms such as SharePoint, Confluence, and code repositories
* Messaging platforms such as Slack and Microsoft Teams 

In some cases, information repositories have been improperly secured, typically by unintentionally allowing for overly-broad access by all users or even public access to unauthenticated users. This is particularly common with cloud-native or cloud-hosted services, such as AWS Relational Database Service (RDS), Redis, or ElasticSearch.([Mitiga](https://www.mitiga.io/blog/how-mitiga-found-pii-in-exposed-amazon-rds-snapshots))([TrendMicro Exposed Redis 2020](https://www.trendmicro.com/en_us/research/20/d/exposed-redis-instances-abused-for-remote-code-execution-cryptocurrency-mining.html))([Cybernews Reuters Leak 2022](https://cybernews.com/security/thomson-reuters-leaked-terabytes-sensitive-data/))

**Tactics:** [[kb/mitre/tactics/TA0009-collection|TA0009 Collection]]  
**Technique:** [[kb/mitre/techniques/T1213-data-from-information-repositories|T1213 Data from Information Repositories]]

- [[ws/mitre/techniques/T1213-data-from-information-repositories-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/spwebmember_s0227|spwebmember (S0227)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0413 Abuse of Information Repositories for Data Collection](https://attack.mitre.org/detectionstrategies/DET0413)

## Data Components

- [[kb/mitre/data-components/DC0025-cloud-storage-access|DC0025 Cloud Storage Access]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0069-cloud-service-modification|DC0069 Cloud Service Modification]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0102-network-share-access|DC0102 Network Share Access]]

## References

- [Mitiga](https://www.mitiga.io/blog/how-mitiga-found-pii-in-exposed-amazon-rds-snapshots)
- [TrendMicro Exposed Redis 2020](https://www.trendmicro.com/en_us/research/20/d/exposed-redis-instances-abused-for-remote-code-execution-cryptocurrency-mining.html)
- [Cybernews Reuters Leak 2022](https://cybernews.com/security/thomson-reuters-leaked-terabytes-sensitive-data/)
