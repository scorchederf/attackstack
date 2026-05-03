---
title: "Multi-Factor Authentication Interception"
mitre_id: "T1111"
type: "technique"
stix_id: "attack-pattern--dd43c543-bb85-4a6f-aa6e-160d90d06a49"
created: "2017-05-31T21:31:23.195Z"
modified: "2025-10-24T17:49:29.231Z"
version: "2.1"
domains:
  - "enterprise-attack"
contributors:
  - "John Lambert, Microsoft Threat Intelligence Center"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1111"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1111"
    url: "https://attack.mitre.org/techniques/T1111"
  - source_name: "GCN RSA June 2011"
    url: "https://www.route-fifty.com/cybersecurity/2011/06/rsa-confirms-its-tokens-used-in-lockheed-hack/282818/"
  - source_name: "Mandiant M Trends 2011"
    url: "https://dl.mandiant.com/EE/assets/PDF_MTrends_2011.pdf"
  - source_name: "Okta Scatter Swine 2022"
    url: "https://sec.okta.com/scatterswine"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0021"
  - "DC0032"
  - "DC0035"
  - "DC0063"
  - "DC0067"
  - "DC0079"
tools:
  - "S9003"
---

Adversaries may target multi-factor authentication (MFA) mechanisms, (i.e., smart cards, token generators, etc.) to gain access to credentials that can be used to access systems, services, and network resources. Use of MFA is recommended and provides a higher level of security than usernames and passwords alone, but organizations should be aware of techniques that could be used to intercept and bypass these security mechanisms. 

If a smart card is used for multi-factor authentication, then a keylogger will need to be used to obtain the password associated with a smart card during normal use. With both an inserted card and access to the smart card password, an adversary can connect to a network resource using the infected system to proxy the authentication with the inserted hardware token. ([Mandiant M Trends 2011](https://dl.mandiant.com/EE/assets/PDF_MTrends_2011.pdf))

Adversaries may also employ a keylogger to similarly target other hardware tokens, such as RSA SecurID. Capturing token input (including a user's personal identification code) may provide temporary access (i.e. replay the one-time passcode until the next value rollover) as well as possibly enabling adversaries to reliably predict future authentication values (given access to both the algorithm and any seed values used to generate appended temporary codes). ([GCN RSA June 2011](https://www.route-fifty.com/cybersecurity/2011/06/rsa-confirms-its-tokens-used-in-lockheed-hack/282818/))

Other methods of MFA may be intercepted and used by an adversary to authenticate. It is common for one-time codes to be sent via out-of-band communications (email, SMS). If the device and/or service is not secured, then it may be vulnerable to interception. Service providers can also be targeted: for example, an adversary may compromise an SMS messaging service in order to steal MFA codes sent to users’ phones.([Okta Scatter Swine 2022](https://sec.okta.com/scatterswine))

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1111-multi-factor-authentication-interception|T1111 Multi-Factor Authentication Interception]]

- [[ws/mitre/techniques/T1111-multi-factor-authentication-interception-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]

## Detection

- [DET0246 Detection Strategy for MFA Interception via Input Capture and Smart Card Proxying](https://attack.mitre.org/detectionstrategies/DET0246)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0035-process-access|DC0035 Process Access]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0067-logon-session-creation|DC0067 Logon Session Creation]]
- [[kb/mitre/data-components/DC0079-driver-load|DC0079 Driver Load]]

## References

- [GCN RSA June 2011](https://www.route-fifty.com/cybersecurity/2011/06/rsa-confirms-its-tokens-used-in-lockheed-hack/282818/)
- [Mandiant M Trends 2011](https://dl.mandiant.com/EE/assets/PDF_MTrends_2011.pdf)
- [Okta Scatter Swine 2022](https://sec.okta.com/scatterswine)
