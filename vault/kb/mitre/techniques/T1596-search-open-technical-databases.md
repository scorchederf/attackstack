---
title: "Search Open Technical Databases"
mitre_id: "T1596"
type: "technique"
stix_id: "attack-pattern--55fc4df0-b42c-479a-b860-7a6761bcaad0"
created: "2020-10-02T16:56:05.810Z"
modified: "2025-10-24T17:48:48.734Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1596"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1596"
    url: "https://attack.mitre.org/techniques/T1596"
  - source_name: "Circl Passive DNS"
    url: "https://www.circl.lu/services/passive-dns/"
  - source_name: "DNS Dumpster"
    url: "https://dnsdumpster.com/"
  - source_name: "Medium SSL Cert"
    url: "https://medium.com/@menakajain/export-download-ssl-certificate-from-server-site-url-bcfc41ea46a2"
  - source_name: "WHOIS"
    url: "https://who.is/"
  - source_name: "Shodan"
    url: "https://shodan.io"
  - source_name: "SSLShopper Lookup"
    url: "https://www.sslshopper.com/ssl-checker.html"
  - source_name: "DigitalShadows CDN"
    url: "https://www.digitalshadows.com/blog-and-research/content-delivery-networks-cdns-can-leave-you-exposed-how-you-might-be-affected-and-what-you-can-do-about-it/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/pre"
  - "tactic/reconnaissance"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0043"
platforms:
  - "PRE"
x_mitre_impact_type: []
data_sources: []
data_components: []
tools: []
---

Adversaries may search freely available technical databases for information about victims that can be used during targeting. Information about victims may be available in online databases and repositories, such as registrations of domains/certificates as well as public collections of network data/artifacts gathered from traffic and/or scans.([WHOIS](https://who.is/))([DNS Dumpster](https://dnsdumpster.com/))([Circl Passive DNS](https://www.circl.lu/services/passive-dns/))([Medium SSL Cert](https://medium.com/@menakajain/export-download-ssl-certificate-from-server-site-url-bcfc41ea46a2))([SSLShopper Lookup](https://www.sslshopper.com/ssl-checker.html))([DigitalShadows CDN](https://www.digitalshadows.com/blog-and-research/content-delivery-networks-cdns-can-leave-you-exposed-how-you-might-be-affected-and-what-you-can-do-about-it/))([Shodan](https://shodan.io))

Adversaries may search in different open databases depending on what information they seek to gather. Information from these sources may reveal opportunities for other forms of reconnaissance (ex: [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]] or [[kb/mitre/techniques/T1593-search-open-websites-domains|Search Open Websites/Domains]]), establishing operational resources (ex: [[kb/mitre/techniques/T1583-acquire-infrastructure|Acquire Infrastructure]] or [[kb/mitre/techniques/T1584-compromise-infrastructure|Compromise Infrastructure]]), and/or initial access (ex: [[kb/mitre/techniques/T1133-external-remote-services|External Remote Services]] or [[kb/mitre/techniques/T1199-trusted-relationship|Trusted Relationship]]).

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1596-search-open-technical-databases|T1596 Search Open Technical Databases]]

- [[ws/mitre/techniques/T1596-search-open-technical-databases-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0860 Detection of Search Open Technical Databases](https://attack.mitre.org/detectionstrategies/DET0860)



## References

- [Circl Passive DNS](https://www.circl.lu/services/passive-dns/)
- [DNS Dumpster](https://dnsdumpster.com/)
- [Medium SSL Cert](https://medium.com/@menakajain/export-download-ssl-certificate-from-server-site-url-bcfc41ea46a2)
- [WHOIS](https://who.is/)
- [Shodan](https://shodan.io)
- [SSLShopper Lookup](https://www.sslshopper.com/ssl-checker.html)
- [DigitalShadows CDN](https://www.digitalshadows.com/blog-and-research/content-delivery-networks-cdns-can-leave-you-exposed-how-you-might-be-affected-and-what-you-can-do-about-it/)
