---
title: "Serverless Execution"
mitre_id: "T1648"
type: "technique"
stix_id: "attack-pattern--e848506b-8484-4410-8017-3d235a52f5b3"
created: "2022-05-27T13:19:51.112Z"
modified: "2025-04-15T19:59:17.861Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Shailesh Tiwary (Indian Army)"
  - "Praetorian"
  - "Oleg Kolesnikov, Securonix"
  - "Cisco"
  - "Varonis Threat Labs"
  - "Alex Soler, AttackIQ"
  - "Vectra AI"
  - "OWN"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1648"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1648"
    url: "https://attack.mitre.org/techniques/T1648"
  - source_name: "Microsoft DART Case Report 001"
    url: "https://www.microsoft.com/security/blog/2020/03/09/real-life-cybercrime-stories-dart-microsoft-detection-and-response-team"
  - source_name: "Backdooring an AWS account"
    url: "https://medium.com/daniel-grzelak/backdooring-an-aws-account-da007d36f8f9"
  - source_name: "Varonis Power Automate Data Exfiltration"
    url: "https://www.varonis.com/blog/power-automate-data-exfiltration"
  - source_name: "Cloud Hack Tricks GWS Apps Script"
    url: "https://cloud.hacktricks.xyz/pentesting-cloud/workspace-security/gws-google-platforms-phishing/gws-app-scripts"
  - source_name: "OWN-CERT Google App Script 2024"
    url: "https://www.own.security/ressources/blog/google-workspace-malicious-app-script-analysis"
  - source_name: "Cado Security Denonia"
    url: "https://www.cadosecurity.com/cado-discovers-denonia-the-first-malware-specifically-targeting-lambda/"
  - source_name: "Rhino Security Labs AWS Privilege Escalation"
    url: "https://rhinosecuritylabs.com/aws/aws-privilege-escalation-methods-mitigation/"
  - source_name: "Rhingo Security Labs GCP Privilege Escalation"
    url: "https://rhinosecuritylabs.com/gcp/privilege-escalation-google-cloud-platform-part-1/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/office-suite"
  - "os/saas"
  - "tactic/execution"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0002"
platforms:
  - "SaaS"
  - "IaaS"
  - "Office Suite"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0038"
  - "DC0069"
tools:
  - "S1091"
---

Adversaries may abuse serverless computing, integration, and automation services to execute arbitrary code in cloud environments. Many cloud providers offer a variety of serverless resources, including compute engines, application integration services, and web servers. 

Adversaries may abuse these resources in various ways as a means of executing arbitrary commands. For example, adversaries may use serverless functions to execute malicious code, such as crypto-mining malware (i.e. [[kb/mitre/techniques/T1496-resource-hijacking|Resource Hijacking]]).([Cado Security Denonia](https://www.cadosecurity.com/cado-discovers-denonia-the-first-malware-specifically-targeting-lambda/)) Adversaries may also create functions that enable further compromise of the cloud environment. For example, an adversary may use the `IAM:PassRole` permission in AWS or the `iam.serviceAccounts.actAs` permission in Google Cloud to add [[kb/mitre/techniques/T1098.003-additional-cloud-roles|Additional Cloud Roles]] to a serverless cloud function, which may then be able to perform actions the original user cannot.([Rhino Security Labs AWS Privilege Escalation](https://rhinosecuritylabs.com/aws/aws-privilege-escalation-methods-mitigation/))([Rhingo Security Labs GCP Privilege Escalation](https://rhinosecuritylabs.com/gcp/privilege-escalation-google-cloud-platform-part-1/))

Serverless functions can also be invoked in response to cloud events (i.e. [[kb/mitre/techniques/T1546-event-triggered-execution|Event Triggered Execution]]), potentially enabling persistent execution over time. For example, in AWS environments, an adversary may create a Lambda function that automatically adds [[kb/mitre/techniques/T1098.001-additional-cloud-credentials|Additional Cloud Credentials]] to a user and a corresponding CloudWatch events rule that invokes that function whenever a new user is created.([Backdooring an AWS account](https://medium.com/daniel-grzelak/backdooring-an-aws-account-da007d36f8f9)) This is also possible in many cloud-based office application suites. For example, in Microsoft 365 environments, an adversary may create a Power Automate workflow that forwards all emails a user receives or creates anonymous sharing links whenever a user is granted access to a document in SharePoint.([Varonis Power Automate Data Exfiltration](https://www.varonis.com/blog/power-automate-data-exfiltration))([Microsoft DART Case Report 001](https://www.microsoft.com/security/blog/2020/03/09/real-life-cybercrime-stories-dart-microsoft-detection-and-response-team)) In Google Workspace environments, they may instead create an Apps Script that exfiltrates a user's data when they open a file.([Cloud Hack Tricks GWS Apps Script](https://cloud.hacktricks.xyz/pentesting-cloud/workspace-security/gws-google-platforms-phishing/gws-app-scripts))([OWN-CERT Google App Script 2024](https://www.own.security/ressources/blog/google-workspace-malicious-app-script-analysis))

**Tactics:** [[kb/mitre/tactics/TA0002-execution|TA0002 Execution]]  
**Technique:** [[kb/mitre/techniques/T1648-serverless-execution|T1648 Serverless Execution]]

- [[ws/mitre/techniques/T1648-serverless-execution-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]

## Detection

- [DET0374 Detection Strategy for Serverless Execution (T1648)](https://attack.mitre.org/detectionstrategies/DET0374)

## Data Components

- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0069-cloud-service-modification|DC0069 Cloud Service Modification]]

## References

- [Microsoft DART Case Report 001](https://www.microsoft.com/security/blog/2020/03/09/real-life-cybercrime-stories-dart-microsoft-detection-and-response-team)
- [Backdooring an AWS account](https://medium.com/daniel-grzelak/backdooring-an-aws-account-da007d36f8f9)
- [Varonis Power Automate Data Exfiltration](https://www.varonis.com/blog/power-automate-data-exfiltration)
- [Cloud Hack Tricks GWS Apps Script](https://cloud.hacktricks.xyz/pentesting-cloud/workspace-security/gws-google-platforms-phishing/gws-app-scripts)
- [OWN-CERT Google App Script 2024](https://www.own.security/ressources/blog/google-workspace-malicious-app-script-analysis)
- [Cado Security Denonia](https://www.cadosecurity.com/cado-discovers-denonia-the-first-malware-specifically-targeting-lambda/)
- [Rhino Security Labs AWS Privilege Escalation](https://rhinosecuritylabs.com/aws/aws-privilege-escalation-methods-mitigation/)
- [Rhingo Security Labs GCP Privilege Escalation](https://rhinosecuritylabs.com/gcp/privilege-escalation-google-cloud-platform-part-1/)
