---
title: "Acquire Infrastructure"
mitre_id: "T1583"
type: "technique"
stix_id: "attack-pattern--0458aab9-ad42-4eac-9e22-706a95bafee2"
created: "2020-09-30T16:37:40.271Z"
modified: "2025-10-24T17:48:20.468Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Shailesh Tiwary (Indian Army)"
  - "Menachem Goldstein"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1583"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1583"
    url: "https://attack.mitre.org/techniques/T1583"
  - source_name: "amnesty_nso_pegasus"
    url: "https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/"
  - source_name: "Mandiant APT29 Microsoft 365 2022"
    url: "https://www.mandiant.com/resources/blog/apt29-continues-targeting-microsoft"
  - source_name: "FBI Proxies Credential Stuffing"
    url: "https://www.ic3.gov/Media/News/2022/220818.pdf"
  - source_name: "Free Trial PurpleUrchin"
    url: "https://unit42.paloaltonetworks.com/purpleurchin-steals-cloud-resources/"
  - source_name: "Koczwara Beacon Hunting Sep 2021"
    url: "https://michaelkoczwara.medium.com/cobalt-strike-c2-hunting-with-shodan-c448d501a6e2"
  - source_name: "TrendmicroHideoutsLease"
    url: "https://documents.trendmicro.com/assets/wp/wp-criminal-hideouts-for-lease.pdf"
  - source_name: "Mandiant SCANdalous Jul 2020"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/scandalous-external-detection-using-network-scan-data-and-automation/"
  - source_name: "ThreatConnect Infrastructure Dec 2020"
    url: "https://threatconnect.com/blog/infrastructure-research-hunting/"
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
  - "DC0096"
  - "DC0101"
  - "DC0103"
  - "DC0104"
  - "DC0106"
tools: []
---

Adversaries may buy, lease, rent, or obtain infrastructure that can be used during targeting. A wide variety of infrastructure exists for hosting and orchestrating adversary operations. Infrastructure solutions include physical or cloud servers, domains, and third-party web services.([TrendmicroHideoutsLease](https://documents.trendmicro.com/assets/wp/wp-criminal-hideouts-for-lease.pdf)) Some infrastructure providers offer free trial periods, enabling infrastructure acquisition at limited to no cost.([Free Trial PurpleUrchin](https://unit42.paloaltonetworks.com/purpleurchin-steals-cloud-resources/)) Additionally, botnets are available for rent or purchase.

Use of these infrastructure solutions allows adversaries to stage, launch, and execute operations. Solutions may help adversary operations blend in with traffic that is seen as normal, such as contacting third-party web services or acquiring infrastructure to support [[kb/mitre/techniques/T1090-proxy|Proxy]], including from residential proxy services.([amnesty_nso_pegasus](https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/))([FBI Proxies Credential Stuffing](https://www.ic3.gov/Media/News/2022/220818.pdf))([Mandiant APT29 Microsoft 365 2022](https://www.mandiant.com/resources/blog/apt29-continues-targeting-microsoft)) Depending on the implementation, adversaries may use infrastructure that makes it difficult to physically tie back to them as well as utilize infrastructure that can be rapidly provisioned, modified, and shut down.

**Tactics:** [[kb/mitre/tactics/TA0042-resource-development|TA0042 Resource Development]]  
**Technique:** [[kb/mitre/techniques/T1583-acquire-infrastructure|T1583 Acquire Infrastructure]]

- [[ws/mitre/techniques/T1583-acquire-infrastructure-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0895 Detection of Acquire Infrastructure](https://attack.mitre.org/detectionstrategies/DET0895)

## Data Components

- [[kb/mitre/data-components/DC0096-passive-dns|DC0096 Passive DNS]]
- [[kb/mitre/data-components/DC0101-domain-registration|DC0101 Domain Registration]]
- [[kb/mitre/data-components/DC0103-active-dns|DC0103 Active DNS]]
- [[kb/mitre/data-components/DC0104-response-content|DC0104 Response Content]]
- [[kb/mitre/data-components/DC0106-response-metadata|DC0106 Response Metadata]]

## References

- [amnesty_nso_pegasus](https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/)
- [Mandiant APT29 Microsoft 365 2022](https://www.mandiant.com/resources/blog/apt29-continues-targeting-microsoft)
- [FBI Proxies Credential Stuffing](https://www.ic3.gov/Media/News/2022/220818.pdf)
- [Free Trial PurpleUrchin](https://unit42.paloaltonetworks.com/purpleurchin-steals-cloud-resources/)
- [TrendmicroHideoutsLease](https://documents.trendmicro.com/assets/wp/wp-criminal-hideouts-for-lease.pdf)
