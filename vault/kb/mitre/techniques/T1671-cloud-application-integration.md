---
title: "Cloud Application Integration"
mitre_id: "T1671"
type: "technique"
stix_id: "attack-pattern--c31aebd6-c9b5-420f-ba2a-5853bbf897fa"
created: "2025-03-20T22:21:59.326Z"
modified: "2025-04-15T19:59:05.283Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1671"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1671"
    url: "https://attack.mitre.org/techniques/T1671"
  - source_name: "Wiz Midnight Blizzard 2024"
    url: "https://www.wiz.io/blog/midnight-blizzard-microsoft-breach-analysis-and-best-practices"
  - source_name: "Push Security SaaS Persistence 2022"
    url: "https://pushsecurity.com/blog/maintaining-persistent-access-in-a-saas-first-world/"
  - source_name: "Push Security Slack Persistence 2023"
    url: "https://pushsecurity.com/blog/phishing-slack-persistence/"
  - source_name: "Microsoft Malicious OAuth Applications 2022"
    url: "https://www.microsoft.com/en-us/security/blog/2022/09/22/malicious-OAuth-applications-used-to-compromise-email-servers-and-spread-spam/"
  - source_name: "Microsoft Entra ID Service Principals"
    url: "https://learn.microsoft.com/en-us/entra/identity-platform/app-objects-and-service-principals?tabs=browser"
  - source_name: "SaaS Attacks GitHub Evil Twin Integrations"
    url: "https://github.com/pushsecurity/saas-attacks/blob/main/techniques/evil_twin_integrations/description.md"
  - source_name: "Huntress Persistence Microsoft 365 Compromise 2024"
    url: "https://www.huntress.com/blog/legitimate-apps-as-traitorware-for-persistent-microsoft-365-compromise"
  - source_name: "Synes Cyber Corner Malicious Azure Application 2023"
    url: "https://cybercorner.tech/malicious-azure-application-perfectdata-software-and-office365-business-email-compromise/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/office-suite"
  - "os/saas"
  - "tactic/persistence"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
platforms:
  - "Office Suite"
  - "SaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0038"
  - "DC0066"
  - "DC0069"
tools: []
---

Adversaries may achieve persistence by leveraging OAuth application integrations in a software-as-a-service environment. Adversaries may create a custom application, add a legitimate application into the environment, or even co-opt an existing integration to achieve malicious ends.([Push Security SaaS Persistence 2022](https://pushsecurity.com/blog/maintaining-persistent-access-in-a-saas-first-world/))([SaaS Attacks GitHub Evil Twin Integrations](https://github.com/pushsecurity/saas-attacks/blob/main/techniques/evil_twin_integrations/description.md))

OAuth is an open standard that allows users to authorize applications to access their information on their behalf. In a SaaS environment such as Microsoft 365 or Google Workspace, users may integrate applications to improve their workflow and achieve tasks.  

Leveraging application integrations may allow adversaries to persist in an environment – for example, by granting consent to an application from a high-privileged adversary-controlled account in order to maintain access to its data, even in the event of losing access to the account.([Wiz Midnight Blizzard 2024](https://www.wiz.io/blog/midnight-blizzard-microsoft-breach-analysis-and-best-practices))([Microsoft Malicious OAuth Applications 2022](https://www.microsoft.com/en-us/security/blog/2022/09/22/malicious-OAuth-applications-used-to-compromise-email-servers-and-spread-spam/))([Huntress Persistence Microsoft 365 Compromise 2024](https://www.huntress.com/blog/legitimate-apps-as-traitorware-for-persistent-microsoft-365-compromise)) In some cases, integrations may remain valid even after the original consenting user account is disabled.([Push Security Slack Persistence 2023](https://pushsecurity.com/blog/phishing-slack-persistence/)) Application integrations may also allow adversaries to bypass multi-factor authentication requirements through the use of [[kb/mitre/techniques/T1550.001-application-access-token|Application Access Token]]s. Finally, they may enable persistent [[kb/mitre/techniques/T1020-automated-exfiltration|Automated Exfiltration]] over time.([Synes Cyber Corner Malicious Azure Application 2023](https://cybercorner.tech/malicious-azure-application-perfectdata-software-and-office365-business-email-compromise/))

Creating or adding a new application may require the adversary to create a dedicated [[kb/mitre/techniques/T1136.003-cloud-account|Cloud Account]] for the application and assign it [[kb/mitre/techniques/T1098.003-additional-cloud-roles|Additional Cloud Roles]] – for example, in Microsoft 365 environments, an application can only access resources via an associated service principal.([Microsoft Entra ID Service Principals](https://learn.microsoft.com/en-us/entra/identity-platform/app-objects-and-service-principals?tabs=browser))  

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]]  
**Technique:** [[kb/mitre/techniques/T1671-cloud-application-integration|T1671 Cloud Application Integration]]

- [[ws/mitre/techniques/T1671-cloud-application-integration-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0539 Detection Strategy for Cloud Application Integration](https://attack.mitre.org/detectionstrategies/DET0539)

## Data Components

- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0066-active-directory-object-modification|DC0066 Active Directory Object Modification]]
- [[kb/mitre/data-components/DC0069-cloud-service-modification|DC0069 Cloud Service Modification]]

## References

- [Wiz Midnight Blizzard 2024](https://www.wiz.io/blog/midnight-blizzard-microsoft-breach-analysis-and-best-practices)
- [Push Security SaaS Persistence 2022](https://pushsecurity.com/blog/maintaining-persistent-access-in-a-saas-first-world/)
- [Push Security Slack Persistence 2023](https://pushsecurity.com/blog/phishing-slack-persistence/)
- [Microsoft Malicious OAuth Applications 2022](https://www.microsoft.com/en-us/security/blog/2022/09/22/malicious-OAuth-applications-used-to-compromise-email-servers-and-spread-spam/)
- [Microsoft Entra ID Service Principals](https://learn.microsoft.com/en-us/entra/identity-platform/app-objects-and-service-principals?tabs=browser)
- [SaaS Attacks GitHub Evil Twin Integrations](https://github.com/pushsecurity/saas-attacks/blob/main/techniques/evil_twin_integrations/description.md)
- [Huntress Persistence Microsoft 365 Compromise 2024](https://www.huntress.com/blog/legitimate-apps-as-traitorware-for-persistent-microsoft-365-compromise)
- [Synes Cyber Corner Malicious Azure Application 2023](https://cybercorner.tech/malicious-azure-application-perfectdata-software-and-office365-business-email-compromise/)
