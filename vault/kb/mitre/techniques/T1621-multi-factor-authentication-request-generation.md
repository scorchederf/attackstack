---
title: "Multi-Factor Authentication Request Generation"
mitre_id: "T1621"
type: "technique"
stix_id: "attack-pattern--954a1639-f2d6-407d-aef3-4917622ca493"
created: "2022-04-01T02:15:49.754Z"
modified: "2025-10-24T17:49:07.399Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Jon Sternstein, Stern Security"
  - "Pawel Partyka, Microsoft 365 Defender"
  - "Shanief Webb"
  - "Obsidian Security"
  - "Arun Seelagan, CISA"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1621"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1621"
    url: "https://attack.mitre.org/techniques/T1621"
  - source_name: "Russian 2FA Push Annoyance - Cimpanu"
    url: "https://therecord.media/russian-hackers-bypass-2fa-by-annoying-victims-with-repeated-push-notifications/"
  - source_name: "MFA Fatigue Attacks - PortSwigger"
    url: "https://portswigger.net/daily-swig/mfa-fatigue-attacks-users-tricked-into-allowing-device-access-due-to-overload-of-push-notifications"
  - source_name: "Suspected Russian Activity Targeting Government and Business Entities Around the Globe"
    url: "https://www.mandiant.com/resources/russian-targeting-gov-business"
  - source_name: "Obsidian SSPR Abuse 2023"
    url: "https://www.obsidiansecurity.com/blog/behind-the-breach-self-service-password-reset-azure-ad/"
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
  - "Windows"
  - "Linux"
  - "macOS"
  - "IaaS"
  - "SaaS"
  - "Office Suite"
  - "Identity Provider"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0038"
  - "DC0088"
tools: []
---

Adversaries may attempt to bypass multi-factor authentication (MFA) mechanisms and gain access to accounts by generating MFA requests sent to users.

Adversaries in possession of credentials to [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]] may be unable to complete the login process if they lack access to the 2FA or MFA mechanisms required as an additional credential and security control. To circumvent this, adversaries may abuse the automatic generation of push notifications to MFA services such as Duo Push, Microsoft Authenticator, Okta, or similar services to have the user grant access to their account. If adversaries lack credentials to victim accounts, they may also abuse automatic push notification generation when this option is configured for self-service password reset (SSPR).([Obsidian SSPR Abuse 2023](https://www.obsidiansecurity.com/blog/behind-the-breach-self-service-password-reset-azure-ad/))

In some cases, adversaries may continuously repeat login attempts in order to bombard users with MFA push notifications, SMS messages, and phone calls, potentially resulting in the user finally accepting the authentication request in response to “MFA fatigue.”([Russian 2FA Push Annoyance - Cimpanu](https://therecord.media/russian-hackers-bypass-2fa-by-annoying-victims-with-repeated-push-notifications/))([MFA Fatigue Attacks - PortSwigger](https://portswigger.net/daily-swig/mfa-fatigue-attacks-users-tricked-into-allowing-device-access-due-to-overload-of-push-notifications))([Suspected Russian Activity Targeting Government and Business Entities Around the Globe](https://www.mandiant.com/resources/russian-targeting-gov-business))

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1621-multi-factor-authentication-request-generation|T1621 Multi-Factor Authentication Request Generation]]

- [[ws/mitre/techniques/T1621-multi-factor-authentication-request-generation-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0160 Detection Strategy for Multi-Factor Authentication Request Generation (T1621)](https://attack.mitre.org/detectionstrategies/DET0160)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0088-logon-session-metadata|DC0088 Logon Session Metadata]]

## References

- [Russian 2FA Push Annoyance - Cimpanu](https://therecord.media/russian-hackers-bypass-2fa-by-annoying-victims-with-repeated-push-notifications/)
- [MFA Fatigue Attacks - PortSwigger](https://portswigger.net/daily-swig/mfa-fatigue-attacks-users-tricked-into-allowing-device-access-due-to-overload-of-push-notifications)
- [Suspected Russian Activity Targeting Government and Business Entities Around the Globe](https://www.mandiant.com/resources/russian-targeting-gov-business)
- [Obsidian SSPR Abuse 2023](https://www.obsidiansecurity.com/blog/behind-the-breach-self-service-password-reset-azure-ad/)
