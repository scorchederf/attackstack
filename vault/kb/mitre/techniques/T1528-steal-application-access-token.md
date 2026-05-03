---
title: "Steal Application Access Token"
mitre_id: "T1528"
type: "technique"
stix_id: "attack-pattern--890c9858-598c-401d-a4d5-c67ebcdd703a"
created: "2019-09-04T15:54:25.684Z"
modified: "2025-10-24T17:49:04.660Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Suzy Schapperle - Microsoft Azure Red Team"
  - "Shailesh Tiwary (Indian Army)"
  - "Mark Wee"
  - "Jeff Sakowicz, Microsoft Identity Developer Platform Services (IDPM Services)"
  - "Saisha Agrawal, Microsoft Threat Intelligent Center (MSTIC)"
  - "Ram Pliskin, Microsoft Azure Security Center"
  - "Jack Burns, HubSpot"
  - "Arun Seelagan, CISA"
  - "Eliraz Levi, Hunters Security"
  - "Alon Klayman, Hunters Security"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1528"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1528"
    url: "https://attack.mitre.org/techniques/T1528"
  - source_name: "Amnesty OAuth Phishing Attacks, August 2019"
    url: "https://www.amnesty.org/en/latest/research/2019/08/evolving-phishing-attacks-targeting-journalists-and-human-rights-defenders-from-the-middle-east-and-north-africa/"
  - source_name: "SpecterOps Managed Identity 2022"
    url: "https://posts.specterops.io/managed-identity-attack-paths-part-1-automation-accounts-82667d17187a?gi=6a9daedade1c"
  - source_name: "Auth0 Understanding Refresh Tokens"
    url: "https://auth0.com/learn/refresh-tokens"
  - source_name: "Auth0 - Why You Should Always Use Access Tokens to Secure APIs Sept 2019"
    url: "https://auth0.com/blog/why-should-use-accesstokens-to-secure-an-api/"
  - source_name: "Cider Security Top 10 CICD Security Risks"
    url: "https://web.archive.org/web/20220316130828/https://www.cidersecurity.io/top-10-cicd-security-risks/"
  - source_name: "Trend Micro Pawn Storm OAuth 2017"
    url: "https://blog.trendmicro.com/trendlabs-security-intelligence/pawn-storm-abuses-open-authentication-advanced-social-engineering-attacks"
  - source_name: "Kubernetes Service Accounts"
    url: "https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/"
  - source_name: "Entra Managed Identities 2025"
    url: "https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/how-to-use-vm-token"
  - source_name: "Microsoft - Azure AD Identity Tokens - Aug 2019"
    url: "https://docs.microsoft.com/en-us/azure/active-directory/develop/access-tokens"
  - source_name: "Microsoft - Azure AD App Registration - May 2019"
    url: "https://docs.microsoft.com/en-us/azure/active-directory/develop/quickstart-register-app"
  - source_name: "Microsoft - OAuth Code Authorization flow - June 2019"
    url: "https://docs.microsoft.com/en-us/azure/active-directory/develop/v2-oauth2-auth-code-flow"
  - source_name: "Microsoft Identity Platform Protocols May 2019"
    url: "https://docs.microsoft.com/en-us/azure/active-directory/develop/active-directory-v2-protocols"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/iaas"
  - "os/identity-provider"
  - "os/office-suite"
  - "os/saas"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
platforms:
  - "Containers"
  - "IaaS"
  - "Identity Provider"
  - "Office Suite"
  - "SaaS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0025"
  - "DC0038"
  - "DC0055"
  - "DC0069"
  - "DC0083"
tools:
  - "S0677"
  - "S0683"
  - "S9009"
---

Adversaries can steal application access tokens as a means of acquiring credentials to access remote systems and resources.

Application access tokens are used to make authorized API requests on behalf of a user or service and are commonly used as a way to access resources in cloud and container-based applications and software-as-a-service (SaaS).([Auth0 - Why You Should Always Use Access Tokens to Secure APIs Sept 2019](https://auth0.com/blog/why-should-use-accesstokens-to-secure-an-api/))  Adversaries who steal account API tokens in cloud and containerized environments may be able to access data and perform actions with the permissions of these accounts, which can lead to privilege escalation and further compromise of the environment.

For example, in Kubernetes environments, processes running inside a container may communicate with the Kubernetes API server using service account tokens. If a container is compromised, an adversary may be able to steal the container’s token and thereby gain access to Kubernetes API commands.([Kubernetes Service Accounts](https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/))  

Similarly, instances within continuous-development / continuous-integration (CI/CD) pipelines will often use API tokens to authenticate to other services for testing and deployment.([Cider Security Top 10 CICD Security Risks](https://web.archive.org/web/20220316130828/https://www.cidersecurity.io/top-10-cicd-security-risks/)) If these pipelines are compromised, adversaries may be able to steal these tokens and leverage their privileges. 

In Azure, an adversary who compromises a resource with an attached Managed Identity, such as an Azure VM, can request short-lived tokens through the Azure Instance Metadata Service (IMDS). These tokens can then facilitate unauthorized actions or further access to other Azure services, bypassing typical credential-based authentication.([Entra Managed Identities 2025](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/how-to-use-vm-token))([SpecterOps Managed Identity 2022](https://posts.specterops.io/managed-identity-attack-paths-part-1-automation-accounts-82667d17187a?gi=6a9daedade1c))

Token theft can also occur through social engineering, in which case user action may be required to grant access. OAuth is one commonly implemented framework that issues tokens to users for access to systems. An application desiring access to cloud-based services or protected APIs can gain entry using OAuth 2.0 through a variety of authorization protocols. An example commonly-used sequence is Microsoft's Authorization Code Grant flow.([Microsoft Identity Platform Protocols May 2019](https://docs.microsoft.com/en-us/azure/active-directory/develop/active-directory-v2-protocols))([Microsoft - OAuth Code Authorization flow - June 2019](https://docs.microsoft.com/en-us/azure/active-directory/develop/v2-oauth2-auth-code-flow)) An OAuth access token enables a third-party application to interact with resources containing user data in the ways requested by the application without obtaining user credentials. 
 
Adversaries can leverage OAuth authorization by constructing a malicious application designed to be granted access to resources with the target user's OAuth token.([Amnesty OAuth Phishing Attacks, August 2019](https://www.amnesty.org/en/latest/research/2019/08/evolving-phishing-attacks-targeting-journalists-and-human-rights-defenders-from-the-middle-east-and-north-africa/))([Trend Micro Pawn Storm OAuth 2017](https://blog.trendmicro.com/trendlabs-security-intelligence/pawn-storm-abuses-open-authentication-advanced-social-engineering-attacks)) The adversary will need to complete registration of their application with the authorization server, for example Microsoft Identity Platform using Azure Portal, the Visual Studio IDE, the command-line interface, PowerShell, or REST API calls.([Microsoft - Azure AD App Registration - May 2019](https://docs.microsoft.com/en-us/azure/active-directory/develop/quickstart-register-app)) Then, they can send a [[kb/mitre/techniques/T1566.002-spearphishing-link|Spearphishing Link]] to the target user to entice them to grant access to the application. Once the OAuth access token is granted, the application can gain potentially long-term access to features of the user account through [[kb/mitre/techniques/T1550.001-application-access-token|Application Access Token]].([Microsoft - Azure AD Identity Tokens - Aug 2019](https://docs.microsoft.com/en-us/azure/active-directory/develop/access-tokens))

Application access tokens may function within a limited lifetime, limiting how long an adversary can utilize the stolen token. However, in some cases, adversaries can also steal application refresh tokens([Auth0 Understanding Refresh Tokens](https://auth0.com/learn/refresh-tokens)), allowing them to obtain new access tokens without prompting the user.  

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1528-steal-application-access-token|T1528 Steal Application Access Token]]

- [[ws/mitre/techniques/T1528-steal-application-access-token-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0515 Detection Strategy for T1528 - Steal Application Access Token](https://attack.mitre.org/detectionstrategies/DET0515)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0025-cloud-storage-access|DC0025 Cloud Storage Access]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0069-cloud-service-modification|DC0069 Cloud Service Modification]]
- [[kb/mitre/data-components/DC0083-cloud-service-enumeration|DC0083 Cloud Service Enumeration]]

## References

- [Amnesty OAuth Phishing Attacks, August 2019](https://www.amnesty.org/en/latest/research/2019/08/evolving-phishing-attacks-targeting-journalists-and-human-rights-defenders-from-the-middle-east-and-north-africa/)
- [SpecterOps Managed Identity 2022](https://posts.specterops.io/managed-identity-attack-paths-part-1-automation-accounts-82667d17187a?gi=6a9daedade1c)
- [Auth0 Understanding Refresh Tokens](https://auth0.com/learn/refresh-tokens)
- [Auth0 - Why You Should Always Use Access Tokens to Secure APIs Sept 2019](https://auth0.com/blog/why-should-use-accesstokens-to-secure-an-api/)
- [Cider Security Top 10 CICD Security Risks](https://web.archive.org/web/20220316130828/https://www.cidersecurity.io/top-10-cicd-security-risks/)
- [Trend Micro Pawn Storm OAuth 2017](https://blog.trendmicro.com/trendlabs-security-intelligence/pawn-storm-abuses-open-authentication-advanced-social-engineering-attacks)
- [Kubernetes Service Accounts](https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/)
- [Entra Managed Identities 2025](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/how-to-use-vm-token)
- [Microsoft - Azure AD Identity Tokens - Aug 2019](https://docs.microsoft.com/en-us/azure/active-directory/develop/access-tokens)
- [Microsoft - Azure AD App Registration - May 2019](https://docs.microsoft.com/en-us/azure/active-directory/develop/quickstart-register-app)
- [Microsoft - OAuth Code Authorization flow - June 2019](https://docs.microsoft.com/en-us/azure/active-directory/develop/v2-oauth2-auth-code-flow)
- [Microsoft Identity Platform Protocols May 2019](https://docs.microsoft.com/en-us/azure/active-directory/develop/active-directory-v2-protocols)
