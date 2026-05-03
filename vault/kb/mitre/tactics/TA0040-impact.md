---
title: "Impact"
mitre_id: "TA0040"
type: "tactic"
stix_id: "x-mitre-tactic--5569339b-94c2-49ee-afb3-2222936582c8"
created: "2019-03-14T18:44:44.639Z"
modified: "2025-04-25T14:45:33.130Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0040"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0040"
    url: "https://attack.mitre.org/tactics/TA0040"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/impact"
shortname: "impact"
technique_count: 33
techniques:
  - "T1485"
  - "T1485.001"
  - "T1486"
  - "T1489"
  - "T1490"
  - "T1491"
  - "T1491.001"
  - "T1491.002"
  - "T1495"
  - "T1496"
  - "T1496.001"
  - "T1496.002"
  - "T1496.003"
  - "T1496.004"
  - "T1498"
  - "T1498.001"
  - "T1498.002"
  - "T1499"
  - "T1499.001"
  - "T1499.002"
  - "T1499.003"
  - "T1499.004"
  - "T1529"
  - "T1531"
  - "T1561"
  - "T1561.001"
  - "T1561.002"
  - "T1565"
  - "T1565.001"
  - "T1565.002"
  - "T1565.003"
  - "T1657"
  - "T1667"
---

The adversary is trying to manipulate, interrupt, or destroy your systems and data.
 
Impact consists of techniques that adversaries use to disrupt availability or compromise integrity by manipulating business and operational processes. Techniques used for impact can include destroying or tampering with data. In some cases, business processes can look fine, but may have been altered to benefit the adversaries’ goals. These techniques might be used by adversaries to follow through on their end goal or to provide cover for a confidentiality breach.

- [[ws/mitre/tactics/TA0040-impact-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1485-data-destruction|T1485 Data Destruction]]
  - [[kb/mitre/techniques/T1485.001-lifecycle-triggered-deletion|T1485.001 Lifecycle-Triggered Deletion]]
- [[kb/mitre/techniques/T1486-data-encrypted-for-impact|T1486 Data Encrypted for Impact]]
- [[kb/mitre/techniques/T1489-service-stop|T1489 Service Stop]]
- [[kb/mitre/techniques/T1490-inhibit-system-recovery|T1490 Inhibit System Recovery]]
- [[kb/mitre/techniques/T1491-defacement|T1491 Defacement]]
  - [[kb/mitre/techniques/T1491.001-internal-defacement|T1491.001 Internal Defacement]]
  - [[kb/mitre/techniques/T1491.002-external-defacement|T1491.002 External Defacement]]
- [[kb/mitre/techniques/T1495-firmware-corruption|T1495 Firmware Corruption]]
- [[kb/mitre/techniques/T1496-resource-hijacking|T1496 Resource Hijacking]]
  - [[kb/mitre/techniques/T1496.001-compute-hijacking|T1496.001 Compute Hijacking]]
  - [[kb/mitre/techniques/T1496.002-bandwidth-hijacking|T1496.002 Bandwidth Hijacking]]
  - [[kb/mitre/techniques/T1496.003-sms-pumping|T1496.003 SMS Pumping]]
  - [[kb/mitre/techniques/T1496.004-cloud-service-hijacking|T1496.004 Cloud Service Hijacking]]
- [[kb/mitre/techniques/T1498-network-denial-of-service|T1498 Network Denial of Service]]
  - [[kb/mitre/techniques/T1498.001-direct-network-flood|T1498.001 Direct Network Flood]]
  - [[kb/mitre/techniques/T1498.002-reflection-amplification|T1498.002 Reflection Amplification]]
- [[kb/mitre/techniques/T1499-endpoint-denial-of-service|T1499 Endpoint Denial of Service]]
  - [[kb/mitre/techniques/T1499.001-os-exhaustion-flood|T1499.001 OS Exhaustion Flood]]
  - [[kb/mitre/techniques/T1499.002-service-exhaustion-flood|T1499.002 Service Exhaustion Flood]]
  - [[kb/mitre/techniques/T1499.003-application-exhaustion-flood|T1499.003 Application Exhaustion Flood]]
  - [[kb/mitre/techniques/T1499.004-application-or-system-exploitation|T1499.004 Application or System Exploitation]]
- [[kb/mitre/techniques/T1529-system-shutdown-reboot|T1529 System Shutdown/Reboot]]
- [[kb/mitre/techniques/T1531-account-access-removal|T1531 Account Access Removal]]
- [[kb/mitre/techniques/T1561-disk-wipe|T1561 Disk Wipe]]
  - [[kb/mitre/techniques/T1561.001-disk-content-wipe|T1561.001 Disk Content Wipe]]
  - [[kb/mitre/techniques/T1561.002-disk-structure-wipe|T1561.002 Disk Structure Wipe]]
- [[kb/mitre/techniques/T1565-data-manipulation|T1565 Data Manipulation]]
  - [[kb/mitre/techniques/T1565.001-stored-data-manipulation|T1565.001 Stored Data Manipulation]]
  - [[kb/mitre/techniques/T1565.002-transmitted-data-manipulation|T1565.002 Transmitted Data Manipulation]]
  - [[kb/mitre/techniques/T1565.003-runtime-data-manipulation|T1565.003 Runtime Data Manipulation]]
- [[kb/mitre/techniques/T1657-financial-theft|T1657 Financial Theft]]
- [[kb/mitre/techniques/T1667-email-bombing|T1667 Email Bombing]]

## References

None.
