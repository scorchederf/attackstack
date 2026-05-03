---
title: "Gather Victim Host Information"
mitre_id: "T1592"
type: "technique"
stix_id: "attack-pattern--09312b1a-c3c6-4b45-9844-3ccc78e5d82f"
created: "2020-10-02T16:39:33.966Z"
modified: "2025-10-24T17:48:21.583Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors:
  - "Sam Seabrook, Duke Energy"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1592"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1592"
    url: "https://attack.mitre.org/techniques/T1592"
  - source_name: "ATT ScanBox"
    url: "https://cybersecurity.att.com/blogs/labs-research/scanbox-a-reconnaissance-framework-used-on-watering-hole-attacks"
  - source_name: "TrellixQakbot"
    url: "https://www.trellix.com/blogs/research/qakbot-evolves-to-onenote-malware-distribution/"
  - source_name: "ThreatConnect Infrastructure Dec 2020"
    url: "https://threatconnect.com/blog/infrastructure-research-hunting/"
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
data_components:
  - "DC0104"
tools: []
---

Adversaries may gather information about the victim's hosts that can be used during targeting. Information about hosts may include a variety of details, including administrative data (ex: name, assigned IP, functionality, etc.) as well as specifics regarding its configuration (ex: operating system, language, etc.).

Adversaries may gather this information in various ways, such as direct collection actions via [[kb/mitre/techniques/T1595-active-scanning|Active Scanning]] or [[kb/mitre/techniques/T1598-phishing-for-information|Phishing for Information]]. Adversaries may also compromise sites then include malicious content designed to collect host information from visitors.([ATT ScanBox](https://cybersecurity.att.com/blogs/labs-research/scanbox-a-reconnaissance-framework-used-on-watering-hole-attacks)) Information about hosts may also be exposed to adversaries via online or other accessible data sets (ex: [[kb/mitre/techniques/T1593.001-social-media|Social Media]] or [[kb/mitre/techniques/T1594-search-victim-owned-websites|Search Victim-Owned Websites]]). Gathering this information may reveal opportunities for other forms of reconnaissance (ex: [[kb/mitre/techniques/T1593-search-open-websites-domains|Search Open Websites/Domains]] or [[kb/mitre/techniques/T1596-search-open-technical-databases|Search Open Technical Databases]]), establishing operational resources (ex: [[kb/mitre/techniques/T1587-develop-capabilities|Develop Capabilities]] or [[kb/mitre/techniques/T1588-obtain-capabilities|Obtain Capabilities]]), and/or initial access (ex: [[kb/mitre/techniques/T1195-supply-chain-compromise|Supply Chain Compromise]] or [[kb/mitre/techniques/T1133-external-remote-services|External Remote Services]]).

Adversaries may also gather victim host information via User-Agent HTTP headers, which are sent to a server to identify the application, operating system, vendor, and/or version of the requesting user agent. This can be used to inform the adversary’s follow-on action. For example, adversaries may check user agents for the requesting operating system, then only serve malware for target operating systems while ignoring others.([TrellixQakbot](https://www.trellix.com/blogs/research/qakbot-evolves-to-onenote-malware-distribution/))

**Tactics:** [[kb/mitre/tactics/TA0043-reconnaissance|TA0043 Reconnaissance]]  
**Technique:** [[kb/mitre/techniques/T1592-gather-victim-host-information|T1592 Gather Victim Host Information]]

- [[ws/mitre/techniques/T1592-gather-victim-host-information-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0826 Detection of Gather Victim Host Information](https://attack.mitre.org/detectionstrategies/DET0826)

## Data Components

- [[kb/mitre/data-components/DC0104-response-content|DC0104 Response Content]]

## References

- [ATT ScanBox](https://cybersecurity.att.com/blogs/labs-research/scanbox-a-reconnaissance-framework-used-on-watering-hole-attacks)
- [TrellixQakbot](https://www.trellix.com/blogs/research/qakbot-evolves-to-onenote-malware-distribution/)
