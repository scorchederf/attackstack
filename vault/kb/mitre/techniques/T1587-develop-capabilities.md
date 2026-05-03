---
title: "Develop Capabilities"
mitre_id: "T1587"
type: "technique"
stix_id: "attack-pattern--edadea33-549c-4ed1-9783-8f5a5853cbdf"
created: "2020-10-01T01:30:00.877Z"
modified: "2025-10-24T17:49:34.675Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1587"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1587"
    url: "https://attack.mitre.org/techniques/T1587"
  - source_name: "Kaspersky Sofacy"
    url: "https://securelist.com/sofacy-apt-hits-high-profile-targets-with-updated-toolset/72924/"
  - source_name: "Splunk Kovar Certificates 2017"
    url: "https://www.splunk.com/en_us/blog/security/tall-tales-of-hunting-with-tls-ssl-certificates.html"
  - source_name: "Mandiant APT1"
    url: "https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf"
  - source_name: "Talos Promethium June 2020"
    url: "https://blog.talosintelligence.com/2020/06/promethium-extends-with-strongpity3.html"
  - source_name: "Bitdefender StrongPity June 2020"
    url: "https://www.bitdefender.com/files/News/CaseStudies/study/353/Bitdefender-Whitepaper-StrongPity-APT.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/resource-development"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0042"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0003"
  - "DC0011"
  - "DC0104"
tools: []
---

Adversaries may build capabilities that can be used during targeting. Rather than purchasing, freely downloading, or stealing capabilities, adversaries may develop their own capabilities in-house. This is the process of identifying development requirements and building solutions such as malware, exploits, and self-signed certificates. Adversaries may develop capabilities to support their operations throughout numerous phases of the adversary lifecycle.([Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf))([Kaspersky Sofacy](https://securelist.com/sofacy-apt-hits-high-profile-targets-with-updated-toolset/72924/))([Bitdefender StrongPity June 2020](https://www.bitdefender.com/files/News/CaseStudies/study/353/Bitdefender-Whitepaper-StrongPity-APT.pdf))([Talos Promethium June 2020](https://blog.talosintelligence.com/2020/06/promethium-extends-with-strongpity3.html))

As with legitimate development efforts, different skill sets may be required for developing capabilities. The skills needed may be located in-house, or may need to be contracted out. Use of a contractor may be considered an extension of that adversary's development capabilities, provided the adversary plays a role in shaping requirements and maintains a degree of exclusivity to the capability.

**Tactics:** [[kb/mitre/tactics/TA0042-resource-development|TA0042 Resource Development]]  
**Technique:** [[kb/mitre/techniques/T1587-develop-capabilities|T1587 Develop Capabilities]]

- [[ws/mitre/techniques/T1587-develop-capabilities-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0853 Detection of Develop Capabilities](https://attack.mitre.org/detectionstrategies/DET0853)

## Data Components

- [[kb/mitre/data-components/DC0003-malware-metadata|DC0003 Malware Metadata]]
- [[kb/mitre/data-components/DC0011-malware-content|DC0011 Malware Content]]
- [[kb/mitre/data-components/DC0104-response-content|DC0104 Response Content]]

## References

- [Kaspersky Sofacy](https://securelist.com/sofacy-apt-hits-high-profile-targets-with-updated-toolset/72924/)
- [Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf)
- [Talos Promethium June 2020](https://blog.talosintelligence.com/2020/06/promethium-extends-with-strongpity3.html)
- [Bitdefender StrongPity June 2020](https://www.bitdefender.com/files/News/CaseStudies/study/353/Bitdefender-Whitepaper-StrongPity-APT.pdf)
