---
title: "ngrok"
mitre_id: "S0508"
type: "tool"
stix_id: "tool--2f7f03bb-f367-4a5a-ad9b-310a12a48906"
created: "2023-09-14T18:56:34.771Z"
modified: "2025-10-16T19:37:56.911Z"
version: "1.4"
domains:
  - "enterprise-attack"
contributors:
  - "Janantha Marasinghe"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/software/S0508"
external_references:
  - source_name: "mitre-attack"
    external_id: "S0508"
    url: "https://attack.mitre.org/software/S0508"
  - source_name: "Zdnet Ngrok September 2018"
    url: "https://www.zdnet.com/article/sly-malware-author-hides-cryptomining-botnet-behind-ever-shifting-proxy-service/"
  - source_name: "Cyware Ngrok May 2019"
    url: "https://cyware.com/news/cyber-attackers-leverage-tunneling-service-to-drop-lokibot-onto-victims-systems-6f610e44"
  - source_name: "MalwareBytes LazyScripter Feb 2021"
    url: "https://web.archive.org/web/20211003035156/https://www.malwarebytes.com/resources/files/2021/02/lazyscripter.pdf"
  - source_name: "FireEye Maze May 2020"
    url: "https://www.fireeye.com/blog/threat-research/2020/05/tactics-techniques-procedures-associated-with-maze-ransomware-incidents.html"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/tool"
  - "os/windows"
aliases:
  - "ngrok"
platforms:
  - "Windows"
techniques:
  - "T1090"
  - "T1102"
  - "T1567"
  - "T1568.002"
  - "T1572"
---

[[kb/mitre/tools/ngrok_s0508|ngrok]] is a legitimate reverse proxy tool that can create a secure tunnel to servers located behind firewalls or on local machines that do not have a public IP. [[kb/mitre/tools/ngrok_s0508|ngrok]] has been leveraged by threat actors in several campaigns including use for lateral movement and data exfiltration.([Zdnet Ngrok September 2018](https://www.zdnet.com/article/sly-malware-author-hides-cryptomining-botnet-behind-ever-shifting-proxy-service/))([FireEye Maze May 2020](https://www.fireeye.com/blog/threat-research/2020/05/tactics-techniques-procedures-associated-with-maze-ransomware-incidents.html))([Cyware Ngrok May 2019](https://cyware.com/news/cyber-attackers-leverage-tunneling-service-to-drop-lokibot-onto-victims-systems-6f610e44))([MalwareBytes LazyScripter Feb 2021](https://web.archive.org/web/20211003035156/https://www.malwarebytes.com/resources/files/2021/02/lazyscripter.pdf))

- [[ws/mitre/tools/ngrok_s0508-note|Note does not exist, click to create]]

## Techniques

- [[kb/mitre/techniques/T1090-proxy|T1090 Proxy]]
- [[kb/mitre/techniques/T1102-web-service|T1102 Web Service]]
- [[kb/mitre/techniques/T1567-exfiltration-over-web-service|T1567 Exfiltration Over Web Service]]
- [[kb/mitre/techniques/T1568.002-domain-generation-algorithms|T1568.002 Domain Generation Algorithms]]
- [[kb/mitre/techniques/T1572-protocol-tunneling|T1572 Protocol Tunneling]]

## References

- [Zdnet Ngrok September 2018](https://www.zdnet.com/article/sly-malware-author-hides-cryptomining-botnet-behind-ever-shifting-proxy-service/)
- [Cyware Ngrok May 2019](https://cyware.com/news/cyber-attackers-leverage-tunneling-service-to-drop-lokibot-onto-victims-systems-6f610e44)
- [MalwareBytes LazyScripter Feb 2021](https://web.archive.org/web/20211003035156/https://www.malwarebytes.com/resources/files/2021/02/lazyscripter.pdf)
- [FireEye Maze May 2020](https://www.fireeye.com/blog/threat-research/2020/05/tactics-techniques-procedures-associated-with-maze-ransomware-incidents.html)
