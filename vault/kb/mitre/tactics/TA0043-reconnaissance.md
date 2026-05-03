---
title: "Reconnaissance"
mitre_id: "TA0043"
type: "tactic"
stix_id: "x-mitre-tactic--daa4cbb1-b4f4-4723-a824-7f1efd6e0592"
created: "2020-10-02T14:48:41.809Z"
modified: "2025-04-25T14:45:36.201Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0043"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0043"
    url: "https://attack.mitre.org/tactics/TA0043"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/reconnaissance"
shortname: "reconnaissance"
technique_count: 46
techniques:
  - "T1589"
  - "T1589.001"
  - "T1589.002"
  - "T1589.003"
  - "T1590"
  - "T1590.001"
  - "T1590.002"
  - "T1590.003"
  - "T1590.004"
  - "T1590.005"
  - "T1590.006"
  - "T1591"
  - "T1591.001"
  - "T1591.002"
  - "T1591.003"
  - "T1591.004"
  - "T1592"
  - "T1592.001"
  - "T1592.002"
  - "T1592.003"
  - "T1592.004"
  - "T1593"
  - "T1593.001"
  - "T1593.002"
  - "T1593.003"
  - "T1594"
  - "T1595"
  - "T1595.001"
  - "T1595.002"
  - "T1595.003"
  - "T1596"
  - "T1596.001"
  - "T1596.002"
  - "T1596.003"
  - "T1596.004"
  - "T1596.005"
  - "T1597"
  - "T1597.001"
  - "T1597.002"
  - "T1598"
  - "T1598.001"
  - "T1598.002"
  - "T1598.003"
  - "T1598.004"
  - "T1681"
  - "T1682"
---

The adversary is trying to gather information they can use to plan future operations.

Reconnaissance consists of techniques that involve adversaries actively or passively gathering information that can be used to support targeting. Such information may include details of the victim organization, infrastructure, or staff/personnel. This information can be leveraged by the adversary to aid in other phases of the adversary lifecycle, such as using gathered information to plan and execute Initial Access, to scope and prioritize post-compromise objectives, or to drive and lead further Reconnaissance efforts.

- [[ws/mitre/tactics/TA0043-reconnaissance-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1589-gather-victim-identity-information|T1589 Gather Victim Identity Information]]
  - [[kb/mitre/techniques/T1589.001-credentials|T1589.001 Credentials]]
  - [[kb/mitre/techniques/T1589.002-email-addresses|T1589.002 Email Addresses]]
  - [[kb/mitre/techniques/T1589.003-employee-names|T1589.003 Employee Names]]
- [[kb/mitre/techniques/T1590-gather-victim-network-information|T1590 Gather Victim Network Information]]
  - [[kb/mitre/techniques/T1590.001-domain-properties|T1590.001 Domain Properties]]
  - [[kb/mitre/techniques/T1590.002-dns|T1590.002 DNS]]
  - [[kb/mitre/techniques/T1590.003-network-trust-dependencies|T1590.003 Network Trust Dependencies]]
  - [[kb/mitre/techniques/T1590.004-network-topology|T1590.004 Network Topology]]
  - [[kb/mitre/techniques/T1590.005-ip-addresses|T1590.005 IP Addresses]]
  - [[kb/mitre/techniques/T1590.006-network-security-appliances|T1590.006 Network Security Appliances]]
- [[kb/mitre/techniques/T1591-gather-victim-org-information|T1591 Gather Victim Org Information]]
  - [[kb/mitre/techniques/T1591.001-determine-physical-locations|T1591.001 Determine Physical Locations]]
  - [[kb/mitre/techniques/T1591.002-business-relationships|T1591.002 Business Relationships]]
  - [[kb/mitre/techniques/T1591.003-identify-business-tempo|T1591.003 Identify Business Tempo]]
  - [[kb/mitre/techniques/T1591.004-identify-roles|T1591.004 Identify Roles]]
- [[kb/mitre/techniques/T1592-gather-victim-host-information|T1592 Gather Victim Host Information]]
  - [[kb/mitre/techniques/T1592.001-hardware|T1592.001 Hardware]]
  - [[kb/mitre/techniques/T1592.002-software|T1592.002 Software]]
  - [[kb/mitre/techniques/T1592.003-firmware|T1592.003 Firmware]]
  - [[kb/mitre/techniques/T1592.004-client-configurations|T1592.004 Client Configurations]]
- [[kb/mitre/techniques/T1593-search-open-websites-domains|T1593 Search Open Websites/Domains]]
  - [[kb/mitre/techniques/T1593.001-social-media|T1593.001 Social Media]]
  - [[kb/mitre/techniques/T1593.002-search-engines|T1593.002 Search Engines]]
  - [[kb/mitre/techniques/T1593.003-code-repositories|T1593.003 Code Repositories]]
- [[kb/mitre/techniques/T1594-search-victim-owned-websites|T1594 Search Victim-Owned Websites]]
- [[kb/mitre/techniques/T1595-active-scanning|T1595 Active Scanning]]
  - [[kb/mitre/techniques/T1595.001-scanning-ip-blocks|T1595.001 Scanning IP Blocks]]
  - [[kb/mitre/techniques/T1595.002-vulnerability-scanning|T1595.002 Vulnerability Scanning]]
  - [[kb/mitre/techniques/T1595.003-wordlist-scanning|T1595.003 Wordlist Scanning]]
- [[kb/mitre/techniques/T1596-search-open-technical-databases|T1596 Search Open Technical Databases]]
  - [[kb/mitre/techniques/T1596.001-dns-passive-dns|T1596.001 DNS/Passive DNS]]
  - [[kb/mitre/techniques/T1596.002-whois|T1596.002 WHOIS]]
  - [[kb/mitre/techniques/T1596.003-digital-certificates|T1596.003 Digital Certificates]]
  - [[kb/mitre/techniques/T1596.004-cdns|T1596.004 CDNs]]
  - [[kb/mitre/techniques/T1596.005-scan-databases|T1596.005 Scan Databases]]
- [[kb/mitre/techniques/T1597-search-closed-sources|T1597 Search Closed Sources]]
  - [[kb/mitre/techniques/T1597.001-threat-intel-vendors|T1597.001 Threat Intel Vendors]]
  - [[kb/mitre/techniques/T1597.002-purchase-technical-data|T1597.002 Purchase Technical Data]]
- [[kb/mitre/techniques/T1598-phishing-for-information|T1598 Phishing for Information]]
  - [[kb/mitre/techniques/T1598.001-spearphishing-service|T1598.001 Spearphishing Service]]
  - [[kb/mitre/techniques/T1598.002-spearphishing-attachment|T1598.002 Spearphishing Attachment]]
  - [[kb/mitre/techniques/T1598.003-spearphishing-link|T1598.003 Spearphishing Link]]
  - [[kb/mitre/techniques/T1598.004-spearphishing-voice|T1598.004 Spearphishing Voice]]
- [[kb/mitre/techniques/T1681-search-threat-vendor-data|T1681 Search Threat Vendor Data]]
- [[kb/mitre/techniques/T1682-query-public-ai-services|T1682 Query Public AI Services]]

## References

None.
