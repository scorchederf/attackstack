---
title: "TruffleHog"
mitre_id: "S9009"
type: "tool"
stix_id: "tool--76f8a686-3157-481f-9af6-e8558883a8d6"
created: "2026-04-09T19:12:38.917Z"
modified: "2026-04-23T02:27:35.330Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S9009"
external_references:
  - source_name: "mitre-attack"
    external_id: "S9009"
    url: "https://attack.mitre.org/software/S9009"
  - source_name: "Black Hills Information Security TruffleHog January 2024"
    url: "https://www.blackhillsinfosec.com/rooting-for-secrets-with-trufflehog/"
  - source_name: "Netskope Shai-Hulud November 2025"
    url: "https://www.netskope.com/blog/shai-hulud-2-0-aggressive-automated-one-of-fastest-spreading-npm-supply-chain-attacks-ever-observed"
  - source_name: "Github TruffleSecurity Trufflehog April 2025"
    url: "https://github.com/trufflesecurity/trufflehog"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/iaas"
  - "os/linux"
  - "os/saas"
  - "os/windows"
aliases:
  - "TruffleHog"
  - "Trufflehog"
platforms:
  - "IaaS"
  - "Linux"
  - "SaaS"
  - "Windows"
techniques:
  - "T1005"
  - "T1059.009"
  - "T1078.004"
  - "T1083"
  - "T1213.001"
  - "T1213.002"
  - "T1213.003"
  - "T1213.005"
  - "T1526"
  - "T1528"
  - "T1530"
  - "T1552.001"
  - "T1552.005"
  - "T1555.006"
  - "T1580"
  - "T1619"
---

[[kb/mitre/tools/trufflehog_s9009|TruffleHog]] is an open-source secrets-discovery tool that is used to search for credentials, API keys, and encryption keys across a variety of data sources and environments.([Black Hills Information Security TruffleHog January 2024](https://www.blackhillsinfosec.com/rooting-for-secrets-with-trufflehog/))([Github TruffleSecurity Trufflehog April 2025](https://github.com/trufflesecurity/trufflehog)) [[kb/mitre/tools/trufflehog_s9009|TruffleHog]] has the ability to discover credentials and secrets stored in code repositories, git history, CI/CD pipelines, among other common storage locations to include filesystems and cloud storage buckets.([Black Hills Information Security TruffleHog January 2024](https://www.blackhillsinfosec.com/rooting-for-secrets-with-trufflehog/))([Netskope Shai-Hulud November 2025](https://www.netskope.com/blog/shai-hulud-2-0-aggressive-automated-one-of-fastest-spreading-npm-supply-chain-attacks-ever-observed))([Github TruffleSecurity Trufflehog April 2025](https://github.com/trufflesecurity/trufflehog)) [[kb/mitre/tools/trufflehog_s9009|TruffleHog]] was first released by its author in 2016.([Github TruffleSecurity Trufflehog April 2025](https://github.com/trufflesecurity/trufflehog))

- [[ws/mitre/tools/trufflehog_s9009-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1059.009-cloud-api|T1059.009 Cloud API]]
- [[kb/mitre/techniques/T1078.004-cloud-accounts|T1078.004 Cloud Accounts]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1213.001-confluence|T1213.001 Confluence]]
- [[kb/mitre/techniques/T1213.002-sharepoint|T1213.002 Sharepoint]]
- [[kb/mitre/techniques/T1213.003-code-repositories|T1213.003 Code Repositories]]
- [[kb/mitre/techniques/T1213.005-messaging-applications|T1213.005 Messaging Applications]]
- [[kb/mitre/techniques/T1526-cloud-service-discovery|T1526 Cloud Service Discovery]]
- [[kb/mitre/techniques/T1528-steal-application-access-token|T1528 Steal Application Access Token]]
- [[kb/mitre/techniques/T1530-data-from-cloud-storage|T1530 Data from Cloud Storage]]
- [[kb/mitre/techniques/T1552.001-credentials-in-files|T1552.001 Credentials In Files]]
- [[kb/mitre/techniques/T1552.005-cloud-instance-metadata-api|T1552.005 Cloud Instance Metadata API]]
- [[kb/mitre/techniques/T1555.006-cloud-secrets-management-stores|T1555.006 Cloud Secrets Management Stores]]
- [[kb/mitre/techniques/T1580-cloud-infrastructure-discovery|T1580 Cloud Infrastructure Discovery]]
- [[kb/mitre/techniques/T1619-cloud-storage-object-discovery|T1619 Cloud Storage Object Discovery]]

## References

- [Black Hills Information Security TruffleHog January 2024](https://www.blackhillsinfosec.com/rooting-for-secrets-with-trufflehog/)
- [Netskope Shai-Hulud November 2025](https://www.netskope.com/blog/shai-hulud-2-0-aggressive-automated-one-of-fastest-spreading-npm-supply-chain-attacks-ever-observed)
- [Github TruffleSecurity Trufflehog April 2025](https://github.com/trufflesecurity/trufflehog)
