---
title: "Mythic"
mitre_id: "S0699"
type: "tool"
stix_id: "tool--d505fc8b-2e64-46eb-96d6-9ef7ffca5b66"
created: "2022-03-26T01:38:12.966Z"
modified: "2025-04-16T20:38:56.653Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Cody Thomas, SpecterOps"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0699"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0699"
    url: "https://attack.mitre.org/software/S0699"
  - source_name: "RecordedFuture 2021 Ad Infra"
    url: "https://go.recordedfuture.com/hubfs/reports/cta-2022-0118.pdf"
  - source_name: "Mythic Github"
    url: "https://github.com/its-a-feature/Mythic"
  - source_name: "Mythic SpecterOps"
    url: "https://posts.specterops.io/a-change-of-mythic-proportions-21debeb03617"
  - source_name: "Mythc Documentation"
    url: "https://docs.mythic-c2.net/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/linux"
  - "os/mac"
  - "os/windows"
aliases:
  - "Mythic"
platforms:
  - "Windows"
  - "Linux"
  - "macOS"
techniques:
  - "T1008"
  - "T1030"
  - "T1071.001"
  - "T1071.002"
  - "T1071.004"
  - "T1090.001"
  - "T1090.002"
  - "T1090.004"
  - "T1095"
  - "T1119"
  - "T1132"
  - "T1572"
  - "T1573.002"
---

[[kb/mitre/tools/mythic_s0699|Mythic]] is an open source, cross-platform post-exploitation/command and control platform. [[kb/mitre/tools/mythic_s0699|Mythic]] is designed to "plug-n-play" with various agents and communication channels.([Mythic Github](https://github.com/its-a-feature/Mythic))([Mythic SpecterOps](https://posts.specterops.io/a-change-of-mythic-proportions-21debeb03617))([Mythc Documentation](https://docs.mythic-c2.net/)) Deployed [[kb/mitre/tools/mythic_s0699|Mythic]] C2 servers have been observed as part of potentially malicious infrastructure.([RecordedFuture 2021 Ad Infra](https://go.recordedfuture.com/hubfs/reports/cta-2022-0118.pdf))

- [[ws/mitre/tools/mythic_s0699-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1008-fallback-channels|T1008 Fallback Channels]]
- [[kb/mitre/techniques/T1030-data-transfer-size-limits|T1030 Data Transfer Size Limits]]
- [[kb/mitre/techniques/T1071.001-web-protocols|T1071.001 Web Protocols]]
- [[kb/mitre/techniques/T1071.002-file-transfer-protocols|T1071.002 File Transfer Protocols]]
- [[kb/mitre/techniques/T1071.004-dns|T1071.004 DNS]]
- [[kb/mitre/techniques/T1090.001-internal-proxy|T1090.001 Internal Proxy]]
- [[kb/mitre/techniques/T1090.002-external-proxy|T1090.002 External Proxy]]
- [[kb/mitre/techniques/T1090.004-domain-fronting|T1090.004 Domain Fronting]]
- [[kb/mitre/techniques/T1095-non-application-layer-protocol|T1095 Non-Application Layer Protocol]]
- [[kb/mitre/techniques/T1119-automated-collection|T1119 Automated Collection]]
- [[kb/mitre/techniques/T1132-data-encoding|T1132 Data Encoding]]
- [[kb/mitre/techniques/T1572-protocol-tunneling|T1572 Protocol Tunneling]]
- [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|T1573.002 Asymmetric Cryptography]]

## References

- [RecordedFuture 2021 Ad Infra](https://go.recordedfuture.com/hubfs/reports/cta-2022-0118.pdf)
- [Mythic Github](https://github.com/its-a-feature/Mythic)
- [Mythic SpecterOps](https://posts.specterops.io/a-change-of-mythic-proportions-21debeb03617)
- [Mythc Documentation](https://docs.mythic-c2.net/)
