---
title: "Command and Control"
mitre_id: "TA0011"
type: "tactic"
stix_id: "x-mitre-tactic--f72804c5-f15a-449e-a5da-2eecd181f813"
created: "2018-10-17T00:14:20.652Z"
modified: "2025-04-25T14:45:36.561Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/tactics/TA0011"
external_references:
  - source_name: "mitre-attack"
    external_id: "TA0011"
    url: "https://attack.mitre.org/tactics/TA0011"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tactic"
  - "tactic/command-and-control"
shortname: "command-and-control"
technique_count: 45
techniques:
  - "T1001"
  - "T1001.001"
  - "T1001.002"
  - "T1001.003"
  - "T1008"
  - "T1071"
  - "T1071.001"
  - "T1071.002"
  - "T1071.003"
  - "T1071.004"
  - "T1071.005"
  - "T1090"
  - "T1090.001"
  - "T1090.002"
  - "T1090.003"
  - "T1090.004"
  - "T1092"
  - "T1095"
  - "T1102"
  - "T1102.001"
  - "T1102.002"
  - "T1102.003"
  - "T1104"
  - "T1105"
  - "T1132"
  - "T1132.001"
  - "T1132.002"
  - "T1205"
  - "T1205.001"
  - "T1205.002"
  - "T1219"
  - "T1219.001"
  - "T1219.002"
  - "T1219.003"
  - "T1568"
  - "T1568.001"
  - "T1568.002"
  - "T1568.003"
  - "T1571"
  - "T1572"
  - "T1573"
  - "T1573.001"
  - "T1573.002"
  - "T1659"
  - "T1665"
---

The adversary is trying to communicate with compromised systems to control them.

Command and Control consists of techniques that adversaries may use to communicate with systems under their control within a victim network. Adversaries commonly attempt to mimic normal, expected traffic to avoid detection. There are many ways an adversary can establish command and control with various levels of stealth depending on the victim’s network structure and defenses.

- [[ws/mitre/tactics/TA0011-command-and-control-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1001-data-obfuscation|T1001 Data Obfuscation]]
  - [[kb/mitre/techniques/T1001.001-junk-data|T1001.001 Junk Data]]
  - [[kb/mitre/techniques/T1001.002-steganography|T1001.002 Steganography]]
  - [[kb/mitre/techniques/T1001.003-protocol-or-service-impersonation|T1001.003 Protocol or Service Impersonation]]
- [[kb/mitre/techniques/T1008-fallback-channels|T1008 Fallback Channels]]
- [[kb/mitre/techniques/T1071-application-layer-protocol|T1071 Application Layer Protocol]]
  - [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
  - [[kb/mitre/techniques/T1071.002-file-transfer-protocols|T1071.002 File Transfer Protocols]]
  - [[kb/mitre/techniques/T1071.003-mail-protocols|T1071.003 Mail Protocols]]
  - [[kb/mitre/techniques/T1071.004-dns|T1071.004 DNS]]
  - [[kb/mitre/techniques/T1071.005-publish-subscribe-protocols|T1071.005 Publish/Subscribe Protocols]]
- [[kb/mitre/techniques/T1090-proxy|T1090 Proxy]]
  - [[kb/mitre/techniques/T1090.001-internal-proxy|T1090.001 Internal Proxy]]
  - [[kb/mitre/techniques/T1090.002-external-proxy|T1090.002 External Proxy]]
  - [[kb/mitre/techniques/T1090.003-multi-hop-proxy|T1090.003 Multi-hop Proxy]]
  - [[kb/mitre/techniques/T1090.004-domain-fronting|T1090.004 Domain Fronting]]
- [[kb/mitre/techniques/T1092-communication-through-removable-media|T1092 Communication Through Removable Media]]
- [[kb/mitre/techniques/T1095-non-application-layer-protocol|T1095 Non-Application Layer Protocol]]
- [[kb/mitre/techniques/T1102-web-service|T1102 Web Service]]
  - [[kb/mitre/techniques/T1102.001-dead-drop-resolver|T1102.001 Dead Drop Resolver]]
  - [[kb/mitre/techniques/T1102.002-bidirectional-communication|T1102.002 Bidirectional Communication]]
  - [[kb/mitre/techniques/T1102.003-one-way-communication|T1102.003 One-Way Communication]]
- [[kb/mitre/techniques/T1104-multi-stage-channels|T1104 Multi-Stage Channels]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1132-data-encoding|T1132 Data Encoding]]
  - [[kb/mitre/techniques/T1132.001-standard-encoding|T1132.001 Standard Encoding]]
  - [[kb/mitre/techniques/T1132.002-non-standard-encoding|T1132.002 Non-Standard Encoding]]
- [[kb/mitre/techniques/T1205-traffic-signaling|T1205 Traffic Signaling]]
  - [[kb/mitre/techniques/T1205.001-port-knocking|T1205.001 Port Knocking]]
  - [[kb/mitre/techniques/T1205.002-socket-filters|T1205.002 Socket Filters]]
- [[kb/mitre/techniques/T1219-remote-access-tools|T1219 Remote Access Tools]]
  - [[kb/mitre/techniques/T1219.001-ide-tunneling|T1219.001 IDE Tunneling]]
  - [[kb/mitre/techniques/T1219.002-remote-desktop-software|T1219.002 Remote Desktop Software]]
  - [[kb/mitre/techniques/T1219.003-remote-access-hardware|T1219.003 Remote Access Hardware]]
- [[kb/mitre/techniques/T1568-dynamic-resolution|T1568 Dynamic Resolution]]
  - [[kb/mitre/techniques/T1568.001-fast-flux-dns|T1568.001 Fast Flux DNS]]
  - [[kb/mitre/techniques/T1568.002-domain-generation-algorithms|T1568.002 Domain Generation Algorithms]]
  - [[kb/mitre/techniques/T1568.003-dns-calculation|T1568.003 DNS Calculation]]
- [[kb/mitre/techniques/T1571-non-standard-port|T1571 Non-Standard Port]]
- [[kb/mitre/techniques/T1572-protocol-tunneling|T1572 Protocol Tunneling]]
- [[kb/mitre/techniques/T1573-encrypted-channel|T1573 Encrypted Channel]]
  - [[kb/mitre/techniques/T1573.001-symmetric-cryptography|T1573.001 Symmetric Cryptography]]
  - [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|T1573.002 Asymmetric Cryptography]]
- [[kb/mitre/techniques/T1659-content-injection|T1659 Content Injection]]
- [[kb/mitre/techniques/T1665-hide-infrastructure|T1665 Hide Infrastructure]]

## References

None.
