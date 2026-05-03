---
title: "Collection"
mitre_id: "TA0009"
type: "tactic"
stix_id: "x-mitre-tactic--d108ce10-2419-4cf9-a774-46161d6c6cfe"
created: "2018-10-17T00:14:20.652Z"
modified: "2024-09-05T18:27:09.070Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0009"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0009"
    url: "https://attack.mitre.org/tactics/TA0009"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/collection"
shortname: "collection"
technique_count: 41
techniques:
  - "T1005"
  - "T1025"
  - "T1039"
  - "T1056"
  - "T1056.001"
  - "T1056.002"
  - "T1056.003"
  - "T1056.004"
  - "T1074"
  - "T1074.001"
  - "T1074.002"
  - "T1113"
  - "T1114"
  - "T1114.001"
  - "T1114.002"
  - "T1114.003"
  - "T1115"
  - "T1119"
  - "T1123"
  - "T1125"
  - "T1185"
  - "T1213"
  - "T1213.001"
  - "T1213.002"
  - "T1213.003"
  - "T1213.004"
  - "T1213.005"
  - "T1213.006"
  - "T1530"
  - "T1557"
  - "T1557.001"
  - "T1557.002"
  - "T1557.003"
  - "T1557.004"
  - "T1560"
  - "T1560.001"
  - "T1560.002"
  - "T1560.003"
  - "T1602"
  - "T1602.001"
  - "T1602.002"
---

The adversary is trying to gather data of interest to their goal.

Collection consists of techniques adversaries may use to gather information and the sources information is collected from that are relevant to following through on the adversary's objectives. Frequently, the next goal after collecting data is to either steal (exfiltrate) the data or to use the data to gain more information about the target environment. Common target sources include various drive types, browsers, audio, video, and email. Common collection methods include capturing screenshots and keyboard input.

- [[ws/mitre/tactics/TA0009-collection-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1005-data-from-local-system|T1005 Data from Local System]]
- [[kb/mitre/techniques/T1025-data-from-removable-media|T1025 Data from Removable Media]]
- [[kb/mitre/techniques/T1039-data-from-network-shared-drive|T1039 Data from Network Shared Drive]]
- [[kb/mitre/techniques/T1056-input-capture|T1056 Input Capture]]
  - [[kb/mitre/techniques/T1056.001-keylogging|T1056.001 Keylogging]]
  - [[kb/mitre/techniques/T1056.002-gui-input-capture|T1056.002 GUI Input Capture]]
  - [[kb/mitre/techniques/T1056.003-web-portal-capture|T1056.003 Web Portal Capture]]
  - [[kb/mitre/techniques/T1056.004-credential-api-hooking|T1056.004 Credential API Hooking]]
- [[kb/mitre/techniques/T1074-data-staged|T1074 Data Staged]]
  - [[kb/mitre/techniques/T1074.001-local-data-staging|T1074.001 Local Data Staging]]
  - [[kb/mitre/techniques/T1074.002-remote-data-staging|T1074.002 Remote Data Staging]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1114-email-collection|T1114 Email Collection]]
  - [[kb/mitre/techniques/T1114.001-local-email-collection|T1114.001 Local Email Collection]]
  - [[kb/mitre/techniques/T1114.002-remote-email-collection|T1114.002 Remote Email Collection]]
  - [[kb/mitre/techniques/T1114.003-email-forwarding-rule|T1114.003 Email Forwarding Rule]]
- [[kb/mitre/techniques/T1115-clipboard-data|T1115 Clipboard Data]]
- [[kb/mitre/techniques/T1119-automated-collection|T1119 Automated Collection]]
- [[kb/mitre/techniques/T1123-audio-capture|T1123 Audio Capture]]
- [[kb/mitre/techniques/T1125-video-capture|T1125 Video Capture]]
- [[kb/mitre/techniques/T1185-browser-session-hijacking|T1185 Browser Session Hijacking]]
- [[kb/mitre/techniques/T1213-data-from-information-repositories|T1213 Data from Information Repositories]]
  - [[kb/mitre/techniques/T1213.001-confluence|T1213.001 Confluence]]
  - [[kb/mitre/techniques/T1213.002-sharepoint|T1213.002 Sharepoint]]
  - [[kb/mitre/techniques/T1213.003-code-repositories|T1213.003 Code Repositories]]
  - [[kb/mitre/techniques/T1213.004-customer-relationship-management-software|T1213.004 Customer Relationship Management Software]]
  - [[kb/mitre/techniques/T1213.005-messaging-applications|T1213.005 Messaging Applications]]
  - [[kb/mitre/techniques/T1213.006-databases|T1213.006 Databases]]
- [[kb/mitre/techniques/T1530-data-from-cloud-storage|T1530 Data from Cloud Storage]]
- [[kb/mitre/techniques/T1557-adversary-in-the-middle|T1557 Adversary-in-the-Middle]]
  - [[kb/mitre/techniques/T1557.001-name-resolution-poisoning-and-smb-relay|T1557.001 Name Resolution Poisoning and SMB Relay]]
  - [[kb/mitre/techniques/T1557.002-arp-cache-poisoning|T1557.002 ARP Cache Poisoning]]
  - [[kb/mitre/techniques/T1557.003-dhcp-spoofing|T1557.003 DHCP Spoofing]]
  - [[kb/mitre/techniques/T1557.004-evil-twin|T1557.004 Evil Twin]]
- [[kb/mitre/techniques/T1560-archive-collected-data|T1560 Archive Collected Data]]
  - [[kb/mitre/techniques/T1560.001-archive-via-utility|T1560.001 Archive via Utility]]
  - [[kb/mitre/techniques/T1560.002-archive-via-library|T1560.002 Archive via Library]]
  - [[kb/mitre/techniques/T1560.003-archive-via-custom-method|T1560.003 Archive via Custom Method]]
- [[kb/mitre/techniques/T1602-data-from-configuration-repository|T1602 Data from Configuration Repository]]
  - [[kb/mitre/techniques/T1602.001-snmp-mib-dump|T1602.001 SNMP (MIB Dump)]]
  - [[kb/mitre/techniques/T1602.002-network-device-configuration-dump|T1602.002 Network Device Configuration Dump]]

## References

None.
