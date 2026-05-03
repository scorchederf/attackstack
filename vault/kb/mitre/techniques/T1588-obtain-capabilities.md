---
title: "Obtain Capabilities"
mitre_id: "T1588"
type: "technique"
stix_id: "attack-pattern--ce0687a0-e692-4b77-964a-0784a8e54ff1"
created: "2020-10-01T01:56:24.776Z"
modified: "2025-10-24T17:49:24.545Z"
version: "1.1"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1588"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1588"
    url: "https://attack.mitre.org/techniques/T1588"
  - source_name: "PegasusCitizenLab"
    url: "https://citizenlab.ca/2016/08/million-dollar-dissident-iphone-zero-day-nso-group-uae/"
  - source_name: "FireEyeSupplyChain"
    url: "https://www.mandiant.com/resources/supply-chain-analysis-from-quartermaster-to-sunshop"
  - source_name: "DiginotarCompromise"
    url: "https://threatpost.com/final-report-diginotar-hack-shows-total-compromise-ca-servers-103112/77170/"
  - source_name: "Recorded Future Beacon Certificates"
    url: "https://www.recordedfuture.com/research/cobalt-strike-servers"
  - source_name: "Splunk Kovar Certificates 2017"
    url: "https://www.splunk.com/en_us/blog/security/tall-tales-of-hunting-with-tls-ssl-certificates.html"
  - source_name: "Analyzing CS Dec 2020"
    url: "https://www.randhome.io/blog/2020/12/20/analyzing-cobalt-strike-for-fun-and-profit/"
  - source_name: "NationsBuying"
    url: "https://www.nytimes.com/2013/07/14/world/europe/nations-buying-as-hackers-sell-computer-flaws.html"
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
  - "DC0093"
  - "DC0104"
tools: []
---

Adversaries may buy and/or steal capabilities that can be used during targeting. Rather than developing their own capabilities in-house, adversaries may purchase, freely download, or steal them. Activities may include the acquisition of malware, software (including licenses), exploits, certificates, and information relating to vulnerabilities. Adversaries may obtain capabilities to support their operations throughout numerous phases of the adversary lifecycle.

In addition to downloading free malware, software, and exploits from the internet, adversaries may purchase these capabilities from third-party entities. Third-party entities can include technology companies that specialize in malware and exploits, criminal marketplaces, or from individuals.([NationsBuying](https://www.nytimes.com/2013/07/14/world/europe/nations-buying-as-hackers-sell-computer-flaws.html))([PegasusCitizenLab](https://citizenlab.ca/2016/08/million-dollar-dissident-iphone-zero-day-nso-group-uae/))

In addition to purchasing capabilities, adversaries may steal capabilities from third-party entities (including other adversaries). This can include stealing software licenses, malware, SSL/TLS and code-signing certificates, or raiding closed databases of vulnerabilities or exploits.([DiginotarCompromise](https://threatpost.com/final-report-diginotar-hack-shows-total-compromise-ca-servers-103112/77170/))

**Tactics:** [[kb/mitre/tactics/TA0042-resource-development|TA0042 Resource Development]]  
**Technique:** [[kb/mitre/techniques/T1588-obtain-capabilities|T1588 Obtain Capabilities]]

- [[ws/mitre/techniques/T1588-obtain-capabilities-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0850 Detection of Obtain Capabilities](https://attack.mitre.org/detectionstrategies/DET0850)

## Data Components

- [[kb/mitre/data-components/DC0003-malware-metadata|DC0003 Malware Metadata]]
- [[kb/mitre/data-components/DC0011-malware-content|DC0011 Malware Content]]
- [[kb/mitre/data-components/DC0093-certificate-registration|DC0093 Certificate Registration]]
- [[kb/mitre/data-components/DC0104-response-content|DC0104 Response Content]]

## References

- [PegasusCitizenLab](https://citizenlab.ca/2016/08/million-dollar-dissident-iphone-zero-day-nso-group-uae/)
- [DiginotarCompromise](https://threatpost.com/final-report-diginotar-hack-shows-total-compromise-ca-servers-103112/77170/)
- [NationsBuying](https://www.nytimes.com/2013/07/14/world/europe/nations-buying-as-hackers-sell-computer-flaws.html)
