---
title: "Steal or Forge Authentication Certificates"
mitre_id: "T1649"
type: "technique"
stix_id: "attack-pattern--7de1f7ac-5d0c-4c9c-8873-627202205331"
created: "2022-08-03T03:20:58.955Z"
modified: "2025-04-15T23:12:50.646Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Tristan Bennett, Seamless Intelligence"
  - "Lee Christensen, SpecterOps"
  - "Thirumalai Natarajan, Mandiant"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1649"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1649"
    url: "https://attack.mitre.org/techniques/T1649"
  - source_name: "GitHub GhostPack Certificates"
    url: "https://github.com/GhostPack/SharpDPAPI#certificates"
  - source_name: "Microsoft AD CS Overview"
    url: "https://docs.microsoft.com/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh831740(v=ws.11)"
  - source_name: "Medium Certified Pre Owned"
    url: "https://posts.specterops.io/certified-pre-owned-d95910965cd2"
  - source_name: "SpecterOps Certified Pre Owned"
    url: "https://web.archive.org/web/20220818094600/https://specterops.io/assets/resources/Certified_Pre-Owned.pdf"
  - source_name: "O365 Blog Azure AD Device IDs"
    url: "https://o365blog.com/post/deviceidentity/"
  - source_name: "GitHub CertStealer"
    url: "https://github.com/TheWover/CertStealer"
  - source_name: "APT29 Deep Look at Credential Roaming"
    url: "https://www.mandiant.com/resources/blog/apt29-windows-credential-roaming"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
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
  - "Identity Provider"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0038"
  - "DC0050"
  - "DC0055"
  - "DC0064"
  - "DC0066"
  - "DC0084"
tools:
  - "S0677"
  - "S0002"
---

Adversaries may steal or forge certificates used for authentication to access remote systems or resources. Digital certificates are often used to sign and encrypt messages and/or files. Certificates are also used as authentication material. For example, Entra ID device certificates and Active Directory Certificate Services (AD CS) certificates bind to an identity and can be used as credentials for domain accounts.([O365 Blog Azure AD Device IDs](https://o365blog.com/post/deviceidentity/))([Microsoft AD CS Overview](https://docs.microsoft.com/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh831740(v=ws.11)))

Authentication certificates can be both stolen and forged. For example, AD CS certificates can be stolen from encrypted storage (in the Registry or files)([APT29 Deep Look at Credential Roaming](https://www.mandiant.com/resources/blog/apt29-windows-credential-roaming)), misplaced certificate files (i.e. [[kb/mitre/techniques/T1552-unsecured-credentials|Unsecured Credentials]]), or directly from the Windows certificate store via various crypto APIs.([SpecterOps Certified Pre Owned](https://web.archive.org/web/20220818094600/https://specterops.io/assets/resources/Certified_Pre-Owned.pdf))([GitHub CertStealer](https://github.com/TheWover/CertStealer))([GitHub GhostPack Certificates](https://github.com/GhostPack/SharpDPAPI#certificates)) With appropriate enrollment rights, users and/or machines within a domain can also request and/or manually renew certificates from enterprise certificate authorities (CA). This enrollment process defines various settings and permissions associated with the certificate. Of note, the certificate’s extended key usage (EKU) values define signing, encryption, and authentication use cases, while the certificate’s subject alternative name (SAN) values define the certificate owner’s alternate names.([Medium Certified Pre Owned](https://posts.specterops.io/certified-pre-owned-d95910965cd2))

Abusing certificates for authentication credentials may enable other behaviors such as [[kb/mitre/tactics/TA0008-lateral-movement|Lateral Movement]]. Certificate-related misconfigurations may also enable opportunities for [[kb/mitre/tactics/TA0004-privilege-escalation|Privilege Escalation]], by way of allowing users to impersonate or assume privileged accounts or permissions via the identities (SANs) associated with a certificate. These abuses may also enable [[kb/mitre/tactics/TA0003-persistence|Persistence]] via stealing or forging certificates that can be used as [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]] for the duration of the certificate's validity, despite user password resets. Authentication certificates can also be stolen and forged for machine accounts.

Adversaries who have access to root (or subordinate) CA certificate private keys (or mechanisms protecting/managing these keys) may also establish [[kb/mitre/tactics/TA0003-persistence|Persistence]] by forging arbitrary authentication certificates for the victim domain (known as “golden” certificates).([Medium Certified Pre Owned](https://posts.specterops.io/certified-pre-owned-d95910965cd2)) Adversaries may also target certificates and related services in order to access other forms of credentials, such as [[kb/mitre/techniques/T1558.001-golden-ticket|Golden Ticket]] ticket-granting tickets (TGT) or NTLM plaintext.([Medium Certified Pre Owned](https://posts.specterops.io/certified-pre-owned-d95910965cd2))

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1649-steal-or-forge-authentication-certificates|T1649 Steal or Forge Authentication Certificates]]

- [[ws/mitre/techniques/T1649-steal-or-forge-authentication-certificates-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/mimikatz_s0002|Mimikatz (S0002)]]

## Detection

- [DET0240 Detection Strategy for Steal or Forge Authentication Certificates](https://attack.mitre.org/detectionstrategies/DET0240)

## Data Components

- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0050-windows-registry-key-access|DC0050 Windows Registry Key Access]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0066-active-directory-object-modification|DC0066 Active Directory Object Modification]]
- [[kb/mitre/data-components/DC0084-active-directory-credential-request|DC0084 Active Directory Credential Request]]

## References

- [GitHub GhostPack Certificates](https://github.com/GhostPack/SharpDPAPI#certificates)
- [Microsoft AD CS Overview](https://docs.microsoft.com/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/hh831740(v=ws.11))
- [Medium Certified Pre Owned](https://posts.specterops.io/certified-pre-owned-d95910965cd2)
- [SpecterOps Certified Pre Owned](https://web.archive.org/web/20220818094600/https://specterops.io/assets/resources/Certified_Pre-Owned.pdf)
- [O365 Blog Azure AD Device IDs](https://o365blog.com/post/deviceidentity/)
- [GitHub CertStealer](https://github.com/TheWover/CertStealer)
- [APT29 Deep Look at Credential Roaming](https://www.mandiant.com/resources/blog/apt29-windows-credential-roaming)
