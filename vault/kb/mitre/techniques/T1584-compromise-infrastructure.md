---
title: "Compromise Infrastructure"
mitre_id: "T1584"
type: "technique"
stix_id: "attack-pattern--7e3beebd-8bfe-4e7b-a892-e44ab06a75f9"
created: "2020-10-01T00:36:30.759Z"
modified: "2025-10-24T17:49:01.181Z"
version: "1.6"
domains:
  - "enterprise-attack"
contributors:
  - "Jeremy Galloway"
  - "Shailesh Tiwary (Indian Army)"
  - "Menachem Goldstein"
  - "Cian Heasley"
  - "Rouven Bissinger (SySS GmbH)"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1584"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1584"
    url: "https://attack.mitre.org/techniques/T1584"
  - source_name: "amnesty_nso_pegasus"
    url: "https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/"
  - source_name: "Sysdig Proxyjacking"
    url: "https://sysdig.com/blog/proxyjacking-attackers-log4j-exploited/"
  - source_name: "FireEye DNS Hijack 2019"
    url: "https://www.fireeye.com/blog/threat-research/2019/01/global-dns-hijacking-campaign-dns-record-manipulation-at-scale.html"
  - source_name: "ICANNDomainNameHijacking"
    url: "https://www.icann.org/en/ssac/registration-services/documents/sac-007-domain-name-hijacking-incidents-threats-risks-and-remediation-12-07-2005-en"
  - source_name: "Koczwara Beacon Hunting Sep 2021"
    url: "https://michaelkoczwara.medium.com/cobalt-strike-c2-hunting-with-shodan-c448d501a6e2"
  - source_name: "Nearest Neighbor Volexity"
    url: "https://www.volexity.com/blog/2024/11/22/the-nearest-neighbor-attack-how-a-russian-apt-weaponized-nearby-wi-fi-networks-for-covert-access/"
  - source_name: "Mandiant APT1"
    url: "https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf"
  - source_name: "Talos DNSpionage Nov 2018"
    url: "https://blog.talosintelligence.com/2018/11/dnspionage-campaign-targets-middle-east.html"
  - source_name: "NSA NCSC Turla OilRig"
    url: "https://media.defense.gov/2019/Oct/18/2002197242/-1/-1/0/NSA_CSA_Turla_20191021%20ver%204%20-%20nsa.gov.pdf"
  - source_name: "Mandiant SCANdalous Jul 2020"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/scandalous-external-detection-using-network-scan-data-and-automation/"
  - source_name: "ThreatConnect Infrastructure Dec 2020"
    url: "https://threatconnect.com/blog/infrastructure-research-hunting/"
  - source_name: "FireEye EPS Awakens Part 2"
    url: "https://web.archive.org/web/20151226205946/https://www.fireeye.com/blog/threat-research/2015/12/the-eps-awakens-part-two.html"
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

Adversaries may compromise third-party infrastructure that can be used during targeting. Infrastructure solutions include physical or cloud servers, domains, network devices, and third-party web and DNS services. Instead of buying, leasing, or renting infrastructure an adversary may compromise infrastructure and use it during other phases of the adversary lifecycle.([Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf))([ICANNDomainNameHijacking](https://www.icann.org/en/ssac/registration-services/documents/sac-007-domain-name-hijacking-incidents-threats-risks-and-remediation-12-07-2005-en))([Talos DNSpionage Nov 2018](https://blog.talosintelligence.com/2018/11/dnspionage-campaign-targets-middle-east.html))([FireEye EPS Awakens Part 2](https://web.archive.org/web/20151226205946/https://www.fireeye.com/blog/threat-research/2015/12/the-eps-awakens-part-two.html)) Additionally, adversaries may compromise numerous machines to form a botnet they can leverage.

Use of compromised infrastructure allows adversaries to stage, launch, and execute operations. Compromised infrastructure can help adversary operations blend in with traffic that is seen as normal, such as contact with high reputation or trusted sites. For example, adversaries may leverage compromised infrastructure (potentially also in conjunction with [[kb/mitre/techniques/T1588.004-digital-certificates|Digital Certificates]]) to further blend in and support staged information gathering and/or [[kb/mitre/techniques/T1566-phishing|Phishing]] campaigns.([FireEye DNS Hijack 2019](https://www.fireeye.com/blog/threat-research/2019/01/global-dns-hijacking-campaign-dns-record-manipulation-at-scale.html)) Adversaries may also compromise numerous machines to support [[kb/mitre/techniques/T1090-proxy|Proxy]] and/or proxyware services or to form a botnet.([amnesty_nso_pegasus](https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/))([Sysdig Proxyjacking](https://sysdig.com/blog/proxyjacking-attackers-log4j-exploited/)) Additionally, adversaries may compromise infrastructure residing in close proximity to a target in order to gain [[kb/mitre/tactics/TA0001-initial-access|Initial Access]] via [[kb/mitre/techniques/T1669-wi-fi-networks|Wi-Fi Networks]].([Nearest Neighbor Volexity](https://www.volexity.com/blog/2024/11/22/the-nearest-neighbor-attack-how-a-russian-apt-weaponized-nearby-wi-fi-networks-for-covert-access/))

By using compromised infrastructure, adversaries may enable follow-on malicious operations. Prior to targeting, adversaries may also compromise the infrastructure of other adversaries.([NSA NCSC Turla OilRig](https://media.defense.gov/2019/Oct/18/2002197242/-1/-1/0/NSA_CSA_Turla_20191021%20ver%204%20-%20nsa.gov.pdf))

**Tactics:** [[kb/mitre/tactics/TA0042-resource-development|TA0042 Resource Development]]  
**Technique:** [[kb/mitre/techniques/T1584-compromise-infrastructure|T1584 Compromise Infrastructure]]

- [[ws/mitre/techniques/T1584-compromise-infrastructure-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0885 Detection of Compromise Infrastructure](https://attack.mitre.org/detectionstrategies/DET0885)

## Data Components

- [[kb/mitre/data-components/DC0096-passive-dns|DC0096 Passive DNS]]
- [[kb/mitre/data-components/DC0101-domain-registration|DC0101 Domain Registration]]
- [[kb/mitre/data-components/DC0103-active-dns|DC0103 Active DNS]]
- [[kb/mitre/data-components/DC0104-response-content|DC0104 Response Content]]
- [[kb/mitre/data-components/DC0106-response-metadata|DC0106 Response Metadata]]

## References

- [amnesty_nso_pegasus](https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/)
- [Sysdig Proxyjacking](https://sysdig.com/blog/proxyjacking-attackers-log4j-exploited/)
- [FireEye DNS Hijack 2019](https://www.fireeye.com/blog/threat-research/2019/01/global-dns-hijacking-campaign-dns-record-manipulation-at-scale.html)
- [ICANNDomainNameHijacking](https://www.icann.org/en/ssac/registration-services/documents/sac-007-domain-name-hijacking-incidents-threats-risks-and-remediation-12-07-2005-en)
- [Nearest Neighbor Volexity](https://www.volexity.com/blog/2024/11/22/the-nearest-neighbor-attack-how-a-russian-apt-weaponized-nearby-wi-fi-networks-for-covert-access/)
- [Mandiant APT1](https://www.fireeye.com/content/dam/fireeye-www/services/pdfs/mandiant-apt1-report.pdf)
- [Talos DNSpionage Nov 2018](https://blog.talosintelligence.com/2018/11/dnspionage-campaign-targets-middle-east.html)
- [NSA NCSC Turla OilRig](https://media.defense.gov/2019/Oct/18/2002197242/-1/-1/0/NSA_CSA_Turla_20191021%20ver%204%20-%20nsa.gov.pdf)
- [FireEye EPS Awakens Part 2](https://web.archive.org/web/20151226205946/https://www.fireeye.com/blog/threat-research/2015/12/the-eps-awakens-part-two.html)
