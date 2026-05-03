---
title: "Stage Capabilities"
mitre_id: "T1608"
type: "technique"
stix_id: "attack-pattern--84771bc3-f6a0-403e-b144-01af70e5fda0"
created: "2021-03-17T20:04:09.331Z"
modified: "2025-10-24T17:49:03.444Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1608"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1608"
    url: "https://attack.mitre.org/techniques/T1608"
  - source_name: "Volexity Ocean Lotus November 2020"
    url: "https://www.volexity.com/blog/2020/11/06/oceanlotus-extending-cyber-espionage-operations-through-fake-websites/"
  - source_name: "Netskope GCP Redirection"
    url: "https://www.netskope.com/blog/targeted-attacks-abusing-google-cloud-platform-open-redirection"
  - source_name: "Netskope Cloud Phishing"
    url: "https://www.netskope.com/blog/a-big-catch-cloud-phishing-from-google-app-engine-and-azure-app-service"
  - source_name: "ATT ScanBox"
    url: "https://cybersecurity.att.com/blogs/labs-research/scanbox-a-reconnaissance-framework-used-on-watering-hole-attacks"
  - source_name: "DigiCert Install SSL Cert"
    url: "https://www.digicert.com/kb/ssl-certificate-installation.htm"
  - source_name: "Gallagher 2015"
    url: "http://arstechnica.com/security/2015/08/newly-discovered-chinese-hacking-group-hacked-100-websites-to-use-as-watering-holes/"
  - source_name: "Malwarebytes Heroku Skimmers"
    url: "https://www.malwarebytes.com/blog/news/2019/12/theres-an-app-for-that-web-skimmers-found-on-paas-heroku"
  - source_name: "Dragos Heroku Watering Hole"
    url: "https://www.dragos.com/blog/industry-news/a-new-water-watering-hole/"
  - source_name: "FireEye CFR Watering Hole 2012"
    url: "https://web.archive.org/web/20201024230407/https://www.fireeye.com/blog/threat-research/2012/12/council-foreign-relations-water-hole-attack-details.html"
  - source_name: "Malwarebytes Silent Librarian October 2020"
    url: "https://blog.malwarebytes.com/malwarebytes-news/2020/10/silent-librarian-apt-phishing-attack/"
  - source_name: "Proofpoint TA407 September 2019"
    url: "https://www.proofpoint.com/us/threat-insight/post/threat-actor-profile-ta407-silent-librarian"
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
  - "DC0104"
tools: []
---

Adversaries may upload, install, or otherwise set up capabilities that can be used during targeting. To support their operations, an adversary may need to take capabilities they developed ([[kb/mitre/techniques/T1587-develop-capabilities|Develop Capabilities]]) or obtained ([[kb/mitre/techniques/T1588-obtain-capabilities|Obtain Capabilities]]) and stage them on infrastructure under their control. These capabilities may be staged on infrastructure that was previously purchased/rented by the adversary ([[kb/mitre/techniques/T1583-acquire-infrastructure|Acquire Infrastructure]]) or was otherwise compromised by them ([[kb/mitre/techniques/T1584-compromise-infrastructure|Compromise Infrastructure]]). Capabilities may also be staged on web services, such as GitHub or Pastebin, or on Platform-as-a-Service (PaaS) offerings that enable users to easily provision applications.([Volexity Ocean Lotus November 2020](https://www.volexity.com/blog/2020/11/06/oceanlotus-extending-cyber-espionage-operations-through-fake-websites/))([Dragos Heroku Watering Hole](https://www.dragos.com/blog/industry-news/a-new-water-watering-hole/))([Malwarebytes Heroku Skimmers](https://www.malwarebytes.com/blog/news/2019/12/theres-an-app-for-that-web-skimmers-found-on-paas-heroku))([Netskope GCP Redirection](https://www.netskope.com/blog/targeted-attacks-abusing-google-cloud-platform-open-redirection))([Netskope Cloud Phishing](https://www.netskope.com/blog/a-big-catch-cloud-phishing-from-google-app-engine-and-azure-app-service))

Staging of capabilities can aid the adversary in a number of initial access and post-compromise behaviors, including (but not limited to):

* Staging web resources necessary to conduct [[kb/mitre/techniques/T1189-drive-by-compromise|Drive-by Compromise]] when a user browses to a site.([FireEye CFR Watering Hole 2012](https://web.archive.org/web/20201024230407/https://www.fireeye.com/blog/threat-research/2012/12/council-foreign-relations-water-hole-attack-details.html))([Gallagher 2015](http://arstechnica.com/security/2015/08/newly-discovered-chinese-hacking-group-hacked-100-websites-to-use-as-watering-holes/))([ATT ScanBox](https://cybersecurity.att.com/blogs/labs-research/scanbox-a-reconnaissance-framework-used-on-watering-hole-attacks))
* Staging web resources for a link target to be used with spearphishing.([Malwarebytes Silent Librarian October 2020](https://blog.malwarebytes.com/malwarebytes-news/2020/10/silent-librarian-apt-phishing-attack/))([Proofpoint TA407 September 2019](https://www.proofpoint.com/us/threat-insight/post/threat-actor-profile-ta407-silent-librarian))
* Uploading malware or tools to a location accessible to a victim network to enable [[kb/mitre/techniques/T1105-ingress-tool-transfer|Ingress Tool Transfer]].([Volexity Ocean Lotus November 2020](https://www.volexity.com/blog/2020/11/06/oceanlotus-extending-cyber-espionage-operations-through-fake-websites/))
* Installing a previously acquired SSL/TLS certificate to use to encrypt command and control traffic (ex: [[kb/mitre/techniques/T1573.002-asymmetric-cryptography|Asymmetric Cryptography]] with [[kb/mitre/techniques/T1071.001-web-protocols|Web Protocols]]).([DigiCert Install SSL Cert](https://www.digicert.com/kb/ssl-certificate-installation.htm))

**Tactics:** [[kb/mitre/tactics/TA0042-resource-development|TA0042 Resource Development]]  
**Technique:** [[kb/mitre/techniques/T1608-stage-capabilities|T1608 Stage Capabilities]]

- [[ws/mitre/techniques/T1608-stage-capabilities-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0839 Detection of Stage Capabilities](https://attack.mitre.org/detectionstrategies/DET0839)

## Data Components

- [[kb/mitre/data-components/DC0104-response-content|DC0104 Response Content]]

## References

- [Volexity Ocean Lotus November 2020](https://www.volexity.com/blog/2020/11/06/oceanlotus-extending-cyber-espionage-operations-through-fake-websites/)
- [Netskope GCP Redirection](https://www.netskope.com/blog/targeted-attacks-abusing-google-cloud-platform-open-redirection)
- [Netskope Cloud Phishing](https://www.netskope.com/blog/a-big-catch-cloud-phishing-from-google-app-engine-and-azure-app-service)
- [ATT ScanBox](https://cybersecurity.att.com/blogs/labs-research/scanbox-a-reconnaissance-framework-used-on-watering-hole-attacks)
- [DigiCert Install SSL Cert](https://www.digicert.com/kb/ssl-certificate-installation.htm)
- [Gallagher 2015](http://arstechnica.com/security/2015/08/newly-discovered-chinese-hacking-group-hacked-100-websites-to-use-as-watering-holes/)
- [Malwarebytes Heroku Skimmers](https://www.malwarebytes.com/blog/news/2019/12/theres-an-app-for-that-web-skimmers-found-on-paas-heroku)
- [Dragos Heroku Watering Hole](https://www.dragos.com/blog/industry-news/a-new-water-watering-hole/)
- [FireEye CFR Watering Hole 2012](https://web.archive.org/web/20201024230407/https://www.fireeye.com/blog/threat-research/2012/12/council-foreign-relations-water-hole-attack-details.html)
- [Malwarebytes Silent Librarian October 2020](https://blog.malwarebytes.com/malwarebytes-news/2020/10/silent-librarian-apt-phishing-attack/)
- [Proofpoint TA407 September 2019](https://www.proofpoint.com/us/threat-insight/post/threat-actor-profile-ta407-silent-librarian)
