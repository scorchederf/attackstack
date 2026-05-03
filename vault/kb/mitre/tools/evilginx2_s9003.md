---
title: "evilginx2"
mitre_id: "S9003"
type: "tool"
stix_id: "tool--1eb9627d-a661-4db6-bf53-41b7dcc63087"
created: "2026-01-30T20:15:05.674Z"
modified: "2026-04-23T02:18:02.821Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S9003"
external_references:
  - source_name: "mitre-attack"
    external_id: "S9003"
    url: "https://attack.mitre.org/software/S9003"
  - source_name: "Sophos Evilginx MAR 2025"
    url: "https://www.sophos.com/en-us/blog/stealing-user-credentials-with-evilginx"
  - source_name: "Breakdev Evilginx 2.1 SEP 2018"
    url: "https://breakdev.org/evilginx-2-1-the-first-post-release-update/"
  - source_name: "Evilginx 2 July 2018"
    url: "https://breakdev.org/evilginx-2-next-generation-of-phishing-2fa-tokens/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/iaas"
  - "os/identity-provider"
  - "os/office-suite"
  - "os/saas"
aliases:
  - "evilginx2"
platforms:
  - "IaaS"
  - "Identity Provider"
  - "Office Suite"
  - "SaaS"
techniques:
  - "T1001"
  - "T1016"
  - "T1059.007"
  - "T1071.001"
  - "T1090.002"
  - "T1111"
  - "T1132"
  - "T1185"
  - "T1480"
  - "T1497.003"
  - "T1539"
  - "T1553.004"
  - "T1557"
  - "T1598.003"
---

[[kb/mitre/tools/evilginx2_s9003|evilginx2]] is an open-source adversary-in-the-middle (AiTM) attack framework based on the open-source nginx web server. [[kb/mitre/tools/evilginx2_s9003|evilginx2]] can be used as a reverse proxy between victims and legitimate web services to intercept and capture credentials, authentication tokens, and session cookies.([Evilginx 2 July 2018](https://breakdev.org/evilginx-2-next-generation-of-phishing-2fa-tokens/))([Breakdev Evilginx 2.1 SEP 2018](https://breakdev.org/evilginx-2-1-the-first-post-release-update/))([Sophos Evilginx MAR 2025](https://www.sophos.com/en-us/blog/stealing-user-credentials-with-evilginx))
 

- [[ws/mitre/tools/evilginx2_s9003-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1001-data-obfuscation|T1001 Data Obfuscation]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1059.007-javascript|T1059.007 JavaScript]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1090.002-external-proxy|T1090.002 External Proxy]]
- [[kb/mitre/techniques/T1111-multi-factor-authentication-interception|T1111 Multi-Factor Authentication Interception]]
- [[kb/mitre/techniques/T1132-data-encoding|T1132 Data Encoding]]
- [[kb/mitre/techniques/T1185-browser-session-hijacking|T1185 Browser Session Hijacking]]
- [[kb/mitre/techniques/T1480-execution-guardrails|T1480 Execution Guardrails]]
- [[kb/mitre/techniques/T1497.003-time-based-checks|T1497.003 Time Based Checks]]
- [[kb/mitre/techniques/T1539-steal-web-session-cookie|T1539 Steal Web Session Cookie]]
- [[kb/mitre/techniques/T1553.004-install-root-certificate|T1553.004 Install Root Certificate]]
- [[kb/mitre/techniques/T1557-adversary-in-the-middle|T1557 Adversary-in-the-Middle]]
- [[kb/mitre/techniques/T1598.003-spearphishing-link|T1598.003 Spearphishing Link]]

## References

- [Sophos Evilginx MAR 2025](https://www.sophos.com/en-us/blog/stealing-user-credentials-with-evilginx)
- [Breakdev Evilginx 2.1 SEP 2018](https://breakdev.org/evilginx-2-1-the-first-post-release-update/)
- [Evilginx 2 July 2018](https://breakdev.org/evilginx-2-next-generation-of-phishing-2fa-tokens/)
