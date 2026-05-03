---
title: "Network Boundary Bridging"
mitre_id: "T1599"
type: "technique"
stix_id: "attack-pattern--b8017880-4b1e-42de-ad10-ae7ac6705166"
created: "2020-10-19T16:08:29.817Z"
modified: "2026-04-16T20:07:53.048Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1599"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1599"
    url: "https://attack.mitre.org/techniques/T1599"
  - source_name: "Kaspersky ThreatNeedle Feb 2021"
    url: "https://securelist.com/lazarus-threatneedle/100803/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/network-devices"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "Network Devices"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0078"
  - "DC0085"
tools: []
---

Adversaries may bridge network boundaries by compromising perimeter network devices or internal devices responsible for network segmentation. Breaching these devices may enable an adversary to bypass restrictions on traffic routing that otherwise separate trusted and untrusted networks.

Devices such as routers and firewalls can be used to create boundaries between trusted and untrusted networks.  They achieve this by restricting traffic types to enforce organizational policy in an attempt to reduce the risk inherent in such connections.  Restriction of traffic can be achieved by prohibiting IP addresses, layer 4 protocol ports, or through deep packet inspection to identify applications.  To participate with the rest of the network, these devices can be directly addressable or transparent, but their mode of operation has no bearing on how the adversary can bypass them when compromised.

When an adversary takes control of such a boundary device, they can bypass its policy enforcement to pass normally prohibited traffic across the trust boundary between the two separated networks without hinderance.  By achieving sufficient rights on the device, an adversary can reconfigure the device to allow the traffic they want, allowing them to then further achieve goals such as command and control via [[kb/mitre/techniques/T1090.003-multi-hop-proxy|Multi-hop Proxy]] or exfiltration of data via [[kb/mitre/techniques/T1020.001-traffic-duplication|Traffic Duplication]]. Adversaries may also target internal devices responsible for network segmentation and abuse these in conjunction with [[kb/mitre/techniques/T1090.001-internal-proxy|Internal Proxy]] to achieve the same goals.([Kaspersky ThreatNeedle Feb 2021](https://securelist.com/lazarus-threatneedle/100803/))  In the cases where a border device separates two separate organizations, the adversary can also facilitate lateral movement into new victim environments.

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1599-network-boundary-bridging|T1599 Network Boundary Bridging]]

- [[ws/mitre/techniques/T1599-network-boundary-bridging-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0006 Detection Strategy for Network Boundary Bridging](https://attack.mitre.org/detectionstrategies/DET0006)

## Data Components

- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Kaspersky ThreatNeedle Feb 2021](https://securelist.com/lazarus-threatneedle/100803/)
