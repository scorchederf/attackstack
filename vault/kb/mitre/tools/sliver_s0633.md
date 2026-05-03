---
title: "Sliver"
mitre_id: "S0633"
type: "tool"
stix_id: "tool--11f8d7eb-1927-4806-9267-3a11d4d4d6be"
created: "2021-07-30T15:43:17.770Z"
modified: "2025-03-24T16:00:41.005Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors:
  - "Achute Sharma, Keysight"
  - "Ayan Saha, Keysight"
  - "Kyaw Pyiyt Htet, @KyawPyiytHtet"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0633"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0633"
    url: "https://attack.mitre.org/software/S0633"
  - source_name: "Cybereason Sliver Undated"
    url: "https://www.cybereason.com/blog/sliver-c2-leveraged-by-many-threat-actors"
  - source_name: "Bishop Fox Sliver Framework August 2019"
    url: "https://labs.bishopfox.com/tech-blog/sliver"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "Sliver"
platforms:
  - "Windows"
  - "Linux"
  - "macOS"
techniques:
  - "T1001.002"
  - "T1003.001"
  - "T1016"
  - "T1027"
  - "T1027.004"
  - "T1027.013"
  - "T1041"
  - "T1049"
  - "T1055"
  - "T1059.001"
  - "T1071"
  - "T1071.001"
  - "T1071.004"
  - "T1083"
  - "T1090.001"
  - "T1105"
  - "T1113"
  - "T1132.001"
  - "T1134"
  - "T1548.002"
  - "T1558.001"
  - "T1573.001"
  - "T1573.002"
---

[[kb/mitre/tools/sliver_s0633|Sliver]] is an open source, cross-platform, red team command and control (C2) framework written in Golang. [[kb/mitre/tools/sliver_s0633|Sliver]] includes its own package manager, "armory," for staging and downloading additional tools and payloads to the primary C2 framework.([Bishop Fox Sliver Framework August 2019](https://labs.bishopfox.com/tech-blog/sliver))([Cybereason Sliver Undated](https://www.cybereason.com/blog/sliver-c2-leveraged-by-many-threat-actors))

- [[ws/mitre/tools/sliver_s0633-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1001.002-steganography|T1001.002 Steganography]]
- [[kb/mitre/techniques/T1003.001-lsass-memory|T1003.001 LSASS Memory]]
- [[kb/mitre/techniques/T1016-system-network-configuration-discovery|T1016 System Network Configuration Discovery]]
- [[kb/mitre/techniques/T1027-obfuscated-files-or-information|T1027 Obfuscated Files or Information]]
  - [[kb/mitre/techniques/T1027.004-compile-after-delivery|T1027.004 Compile After Delivery]]
  - [[kb/mitre/techniques/T1027.013-encrypted-encoded-file|T1027.013 Encrypted/Encoded File]]
- [[kb/mitre/techniques/T1041-exfiltration-over-c2-channel|T1041 Exfiltration Over C2 Channel]]
- [[kb/mitre/techniques/T1049-system-network-connections-discovery|T1049 System Network Connections Discovery]]
- [[kb/mitre/techniques/T1055-process-injection|T1055 Process Injection]]
- [[kb/mitre/techniques/T1059.001-powershell|T1059.001 PowerShell]]
- [[kb/mitre/techniques/T1071-application-layer-protocol|T1071 Application Layer Protocol]]
  - [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
  - [[kb/mitre/techniques/T1071.004-dns|T1071.004 DNS]]
- [[kb/mitre/techniques/T1083-file-and-directory-discovery|T1083 File and Directory Discovery]]
- [[kb/mitre/techniques/T1090.001-internal-proxy|T1090.001 Internal Proxy]]
- [[kb/mitre/techniques/T1105-ingress-tool-transfer|T1105 Ingress Tool Transfer]]
- [[kb/mitre/techniques/T1113-screen-capture|T1113 Screen Capture]]
- [[kb/mitre/techniques/T1132.001-standard-encoding|T1132.001 Standard Encoding]]
- [[kb/mitre/techniques/T1134-access-token-manipulation|T1134 Access Token Manipulation]]
- [[kb/mitre/techniques/T1548.002-bypass-user-account-control|T1548.002 Bypass User Account Control]]
- [[kb/mitre/techniques/T1558.001-golden-ticket|T1558.001 Golden Ticket]]
- [[kb/mitre/techniques/T1573.001-symmetric-cryptography|T1573.001 Symmetric Cryptography]]
- [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|T1573.002 Asymmetric Cryptography]]

## References

- [Cybereason Sliver Undated](https://www.cybereason.com/blog/sliver-c2-leveraged-by-many-threat-actors)
- [Bishop Fox Sliver Framework August 2019](https://labs.bishopfox.com/tech-blog/sliver)
