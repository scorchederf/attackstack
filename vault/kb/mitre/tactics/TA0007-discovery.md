---
title: "Discovery"
mitre_id: "TA0007"
type: "tactic"
stix_id: "x-mitre-tactic--c17c5845-175e-4421-9713-829d0573dbc9"
created: "2018-10-17T00:14:20.652Z"
modified: "2025-04-25T14:45:35.302Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0007"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0007"
    url: "https://attack.mitre.org/tactics/TA0007"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/discovery"
shortname: "discovery"
technique_count: 49
techniques:
  - "T1007"
  - "T1010"
  - "T1012"
  - "T1016"
  - "T1016.001"
  - "T1016.002"
  - "T1018"
  - "T1033"
  - "T1040"
  - "T1046"
  - "T1049"
  - "T1057"
  - "T1069"
  - "T1069.001"
  - "T1069.002"
  - "T1069.003"
  - "T1082"
  - "T1083"
  - "T1087"
  - "T1087.001"
  - "T1087.002"
  - "T1087.003"
  - "T1087.004"
  - "T1120"
  - "T1124"
  - "T1135"
  - "T1201"
  - "T1217"
  - "T1482"
  - "T1497"
  - "T1497.001"
  - "T1497.002"
  - "T1497.003"
  - "T1518"
  - "T1518.001"
  - "T1518.002"
  - "T1526"
  - "T1538"
  - "T1580"
  - "T1613"
  - "T1614"
  - "T1614.001"
  - "T1615"
  - "T1619"
  - "T1622"
  - "T1652"
  - "T1654"
  - "T1673"
  - "T1680"
---

The adversary is trying to figure out your environment.

Discovery consists of techniques an adversary may use to gain knowledge about the system and internal network. These techniques help adversaries observe the environment and orient themselves before deciding how to act. They also allow adversaries to explore what they can control and what’s around their entry point in order to discover how it could benefit their current objective. Native operating system tools are often used toward this post-compromise information-gathering objective. 

- [[ws/mitre/tactics/TA0007-discovery-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1007-system-service-discovery|T1007 System Service Discovery]]
- [[kb/mitre/techniques/T1010-application-window-discovery|T1010 Application Window Discovery]]
- [[kb/mitre/techniques/T1012-query-registry|T1012 Query Registry]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
  - [[kb/mitre/techniques/T1016.001-internet-connection-discovery|T1016.001 Internet Connection Discovery]]
  - [[kb/mitre/techniques/T1016.002-wi-fi-discovery|T1016.002 Wi-Fi Discovery]]
- [[kb/mitre/techniques/T1018-remote-system-discovery|T1018 Remote System Discovery]]
- [[kb/mitre/techniques/T1033-system-owner-user-discovery|T1033 System Owner/User Discovery]]
- [[kb/mitre/techniques/T1040-network-sniffing|T1040 Network Sniffing]]
- [[kb/mitre/techniques/T1046-network-service-discovery|T1046 Network Service Discovery]]
- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]
- [[kb/mitre/techniques/T1057-process-discovery|T1057 Process Discovery]]
- [[kb/mitre/techniques/T1069-permission-groups-discovery|T1069 Permission Groups Discovery]]
  - [[kb/mitre/techniques/T1069.001-local-groups|T1069.001 Local Groups]]
  - [[kb/mitre/techniques/T1069.002-domain-groups|T1069.002 Domain Groups]]
  - [[kb/mitre/techniques/T1069.003-cloud-groups|T1069.003 Cloud Groups]]
- [[kb/mitre/techniques/T1082-system-information-discovery|T1082 System Information Discovery]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1087-account-discovery|T1087 Account Discovery]]
  - [[kb/mitre/techniques/T1087.001-local-account|T1087.001 Local Account]]
  - [[kb/mitre/techniques/T1087.002-domain-account|T1087.002 Domain Account]]
  - [[kb/mitre/techniques/T1087.003-email-account|T1087.003 Email Account]]
  - [[kb/mitre/techniques/T1087.004-cloud-account|T1087.004 Cloud Account]]
- [[kb/mitre/techniques/T1120-peripheral-device-discovery|T1120 Peripheral Device Discovery]]
- [[kb/mitre/techniques/T1124-system-time-discovery|T1124 System Time Discovery]]
- [[kb/mitre/techniques/T1135-network-share-discovery|T1135 Network Share Discovery]]
- [[kb/mitre/techniques/T1201-password-policy-discovery|T1201 Password Policy Discovery]]
- [[kb/mitre/techniques/T1217-browser-information-discovery|T1217 Browser Information Discovery]]
- [[kb/mitre/techniques/T1482-domain-trust-discovery|T1482 Domain Trust Discovery]]
- [[kb/mitre/techniques/T1497-virtualization-sandbox-evasion|T1497 Virtualization/Sandbox Evasion]]
  - [[kb/mitre/techniques/T1497.001-system-checks|T1497.001 System Checks]]
  - [[kb/mitre/techniques/T1497.002-user-activity-based-checks|T1497.002 User Activity Based Checks]]
  - [[kb/mitre/techniques/T1497.003-time-based-checks|T1497.003 Time Based Checks]]
- [[kb/mitre/techniques/T1518-software-discovery|T1518 Software Discovery]]
  - [[kb/mitre/techniques/T1518.001-security-software-discovery|T1518.001 Security Software Discovery]]
  - [[kb/mitre/techniques/T1518.002-backup-software-discovery|T1518.002 Backup Software Discovery]]
- [[kb/mitre/techniques/T1526-cloud-service-discovery|T1526 Cloud Service Discovery]]
- [[kb/mitre/techniques/T1538-cloud-service-dashboard|T1538 Cloud Service Dashboard]]
- [[kb/mitre/techniques/T1580-cloud-infrastructure-discovery|T1580 Cloud Infrastructure Discovery]]
- [[kb/mitre/techniques/T1613-container-and-resource-discovery|T1613 Container and Resource Discovery]]
- [[kb/mitre/techniques/T1614-system-location-discovery|T1614 System Location Discovery]]
  - [[kb/mitre/techniques/T1614.001-system-language-discovery|T1614.001 System Language Discovery]]
- [[kb/mitre/techniques/T1615-group-policy-discovery|T1615 Group Policy Discovery]]
- [[kb/mitre/techniques/T1619-cloud-storage-object-discovery|T1619 Cloud Storage Object Discovery]]
- [[kb/mitre/techniques/T1622-debugger-evasion|T1622 Debugger Evasion]]
- [[kb/mitre/techniques/T1652-device-driver-discovery|T1652 Device Driver Discovery]]
- [[kb/mitre/techniques/T1654-log-enumeration|T1654 Log Enumeration]]
- [[kb/mitre/techniques/T1673-virtual-machine-discovery|T1673 Virtual Machine Discovery]]
- [[kb/mitre/techniques/T1680-local-storage-discovery|T1680 Local Storage Discovery]]

## References

None.
