---
title: "AADInternals"
mitre_id: "S0677"
type: "tool"
stix_id: "tool--2c5281dd-b5fd-4531-8aea-c1bf8a0f8756"
created: "2022-02-01T15:08:45.007Z"
modified: "2025-04-16T20:38:50.579Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0677"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0677"
    url: "https://attack.mitre.org/software/S0677"
  - source_name: "AADInternals"
    url: "https://o365blog.com/aadinternals/"
  - source_name: "AADInternals Documentation"
    url: "https://o365blog.com/aadinternals"
  - source_name: "AADInternals Github"
    url: "https://github.com/Gerenios/AADInternals"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/identity-provider"
  - "os/office-suite"
  - "os/windows"
aliases:
  - "AADInternals"
platforms:
  - "Windows"
  - "Office Suite"
  - "Identity Provider"
techniques:
  - "T1003.004"
  - "T1048"
  - "T1059.001"
  - "T1069.003"
  - "T1087.004"
  - "T1098.005"
  - "T1112"
  - "T1136.003"
  - "T1484.002"
  - "T1526"
  - "T1528"
  - "T1530"
  - "T1552.001"
  - "T1552.004"
  - "T1556.006"
  - "T1556.007"
  - "T1558.002"
  - "T1566.002"
  - "T1589.002"
  - "T1590.001"
  - "T1598.003"
  - "T1606.002"
  - "T1649"
  - "T1651"
---

[[kb/mitre/tools/aadinternals_s0677|AADInternals]] is a PowerShell-based framework for administering, enumerating, and exploiting Azure Active Directory. The tool is publicly available on GitHub.([AADInternals Github](https://github.com/Gerenios/AADInternals))([AADInternals Documentation](https://o365blog.com/aadinternals))

- [[ws/mitre/tools/aadinternals_s0677-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1003.004-lsa-secrets|T1003.004 LSA Secrets]]
- [[kb/mitre/techniques/T1048-exfiltration-over-alternative-protocol|T1048 Exfiltration Over Alternative Protocol]]
- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1069.003-cloud-groups|T1069.003 Cloud Groups]]
- [[kb/mitre/techniques/T1087.004-cloud-account|T1087.004 Cloud Account]]
- [[kb/mitre/techniques/T1098.005-device-registration|T1098.005 Device Registration]]
- [[kb/mitre/techniques/T1112-modify-registry|T1112 Modify Registry]]
- [[kb/mitre/techniques/T1136.003-cloud-account|T1136.003 Cloud Account]]
- [[kb/mitre/techniques/T1484.002-trust-modification|T1484.002 Trust Modification]]
- [[kb/mitre/techniques/T1526-cloud-service-discovery|T1526 Cloud Service Discovery]]
- [[kb/mitre/techniques/T1528-steal-application-access-token|T1528 Steal Application Access Token]]
- [[kb/mitre/techniques/T1530-data-from-cloud-storage|T1530 Data from Cloud Storage]]
- [[kb/mitre/techniques/T1552.001-credentials-in-files|T1552.001 Credentials In Files]]
- [[kb/mitre/techniques/T1552.004-private-keys|T1552.004 Private Keys]]
- [[kb/mitre/techniques/T1556.006-multi-factor-authentication|T1556.006 Multi-Factor Authentication]]
- [[kb/mitre/techniques/T1556.007-hybrid-identity|T1556.007 Hybrid Identity]]
- [[kb/mitre/techniques/T1558.002-silver-ticket|T1558.002 Silver Ticket]]
- [[kb/mitre/techniques/T1566.002-spearphishing-link|T1566.002 Spearphishing Link]]
- [[kb/mitre/techniques/T1589.002-email-addresses|T1589.002 Email Addresses]]
- [[kb/mitre/techniques/T1590.001-domain-properties|T1590.001 Domain Properties]]
- [[kb/mitre/techniques/T1598.003-spearphishing-link|T1598.003 Spearphishing Link]]
- [[kb/mitre/techniques/T1606.002-saml-tokens|T1606.002 SAML Tokens]]
- [[kb/mitre/techniques/T1649-steal-or-forge-authentication-certificates|T1649 Steal or Forge Authentication Certificates]]
- [[kb/mitre/techniques/T1651-cloud-administration-command|T1651 Cloud Administration Command]]

## References

- [AADInternals Documentation](https://o365blog.com/aadinternals)
- [AADInternals Github](https://github.com/Gerenios/AADInternals)
