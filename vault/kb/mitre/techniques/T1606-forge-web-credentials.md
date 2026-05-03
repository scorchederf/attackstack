---
title: "Forge Web Credentials"
mitre_id: "T1606"
type: "technique"
stix_id: "attack-pattern--94cb00a4-b295-4d06-aa2b-5653b9c1be9c"
created: "2020-12-17T02:13:46.247Z"
modified: "2025-10-24T17:49:07.201Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Dylan Silva, AWS Security"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1606"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1606"
    url: "https://attack.mitre.org/techniques/T1606"
  - source_name: "AWS Temporary Security Credentials"
    url: "https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html"
  - source_name: "Unit 42 Mac Crypto Cookies January 2019"
    url: "https://unit42.paloaltonetworks.com/mac-malware-steals-cryptocurrency-exchanges-cookies/"
  - source_name: "GitHub AWS-ADFS-Credential-Generator"
    url: "https://github.com/pvanbuijtene/aws-adfs-credential-generator"
  - source_name: "Microsoft SolarWinds Customer Guidance"
    url: "https://msrc-blog.microsoft.com/2020/12/13/customer-guidance-on-recent-nation-state-cyber-attacks/"
  - source_name: "Pass The Cookie"
    url: "https://wunderwuzzi23.github.io/blog/passthecookie.html"
  - source_name: "Zimbra Preauth"
    url: "https://wiki.zimbra.com/wiki/Preauth"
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
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
platforms:
  - "SaaS"
  - "Windows"
  - "macOS"
  - "Linux"
  - "IaaS"
  - "Office Suite"
  - "Identity Provider"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0006"
  - "DC0007"
  - "DC0035"
  - "DC0055"
  - "DC0067"
  - "DC0085"
tools:
  - "S0677"
---

Adversaries may forge credential materials that can be used to gain access to web applications or Internet services. Web applications and services (hosted in cloud SaaS environments or on-premise servers) often use session cookies, tokens, or other materials to authenticate and authorize user access.

Adversaries may generate these credential materials in order to gain access to web resources. This differs from [[kb/mitre/techniques/T1539-steal-web-session-cookie|Steal Web Session Cookie]], [[kb/mitre/techniques/T1528-steal-application-access-token|Steal Application Access Token]], and other similar behaviors in that the credentials are new and forged by the adversary, rather than stolen or intercepted from legitimate users.

The generation of web credentials often requires secret values, such as passwords, [[kb/mitre/techniques/T1552.004-private-keys|Private Keys]], or other cryptographic seed values.([GitHub AWS-ADFS-Credential-Generator](https://github.com/pvanbuijtene/aws-adfs-credential-generator)) Adversaries may also forge tokens by taking advantage of features such as the `AssumeRole` and `GetFederationToken` APIs in AWS, which allow users to request temporary security credentials (i.e., [[kb/mitre/techniques/T1548.005-temporary-elevated-cloud-access|Temporary Elevated Cloud Access]]), or the `zmprov gdpak` command in Zimbra, which generates a pre-authentication key that can be used to generate tokens for any user in the domain.([AWS Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html))([Zimbra Preauth](https://wiki.zimbra.com/wiki/Preauth))

Once forged, adversaries may use these web credentials to access resources (ex: [[kb/mitre/techniques/T1550-use-alternate-authentication-material|Use Alternate Authentication Material]]), which may bypass multi-factor and other authentication protection mechanisms.([Pass The Cookie](https://wunderwuzzi23.github.io/blog/passthecookie.html))([Unit 42 Mac Crypto Cookies January 2019](https://unit42.paloaltonetworks.com/mac-malware-steals-cryptocurrency-exchanges-cookies/))([Microsoft SolarWinds Customer Guidance](https://msrc-blog.microsoft.com/2020/12/13/customer-guidance-on-recent-nation-state-cyber-attacks/))  

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1606-forge-web-credentials|T1606 Forge Web Credentials]]

- [[ws/mitre/techniques/T1606-forge-web-credentials-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]

## Detection

- [DET0260 Detection Strategy for Forged Web Credentials](https://attack.mitre.org/detectionstrategies/DET0260)

## Data Components

- [[kb/mitre/data-components/DC0006-web-credential-creation|DC0006 Web Credential Creation]]
- [[kb/mitre/data-components/DC0007-web-credential-usage|DC0007 Web Credential Usage]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [AWS Temporary Security Credentials](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_request.html)
- [Unit 42 Mac Crypto Cookies January 2019](https://unit42.paloaltonetworks.com/mac-malware-steals-cryptocurrency-exchanges-cookies/)
- [GitHub AWS-ADFS-Credential-Generator](https://github.com/pvanbuijtene/aws-adfs-credential-generator)
- [Microsoft SolarWinds Customer Guidance](https://msrc-blog.microsoft.com/2020/12/13/customer-guidance-on-recent-nation-state-cyber-attacks/)
- [Pass The Cookie](https://wunderwuzzi23.github.io/blog/passthecookie.html)
- [Zimbra Preauth](https://wiki.zimbra.com/wiki/Preauth)
