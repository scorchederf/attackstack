---
title: "Wi-Fi Networks"
mitre_id: "T1669"
type: "technique"
stix_id: "attack-pattern--fde016f6-211a-41c8-a4ab-301f1e419c62"
created: "2025-02-25T15:49:33.963Z"
modified: "2025-04-15T19:59:24.690Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Cian Heasley"
  - "Menachem Goldstein"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1669"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1669"
    url: "https://attack.mitre.org/techniques/T1669"
  - source_name: "Nearest Neighbor Volexity"
    url: "https://www.volexity.com/blog/2024/11/22/the-nearest-neighbor-attack-how-a-russian-apt-weaponized-nearby-wi-fi-networks-for-covert-access/"
  - source_name: "DOJ GRU Charges 2018"
    url: "https://www.justice.gov/archives/opa/pr/us-charges-russian-gru-officers-international-hacking-and-related-influence-and"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/initial-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0001"
platforms:
  - "Linux"
  - "Network Devices"
  - "Windows"
  - "macOS"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0051"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools: []
---

Adversaries may gain initial access to target systems by connecting to wireless networks. They may accomplish this by exploiting open Wi-Fi networks used by target devices or by accessing secured Wi-Fi networks — requiring [[kb/mitre/techniques/T1078-valid-accounts|Valid Accounts]] — belonging to a target organization.([DOJ GRU Charges 2018](https://www.justice.gov/archives/opa/pr/us-charges-russian-gru-officers-international-hacking-and-related-influence-and))([Nearest Neighbor Volexity](https://www.volexity.com/blog/2024/11/22/the-nearest-neighbor-attack-how-a-russian-apt-weaponized-nearby-wi-fi-networks-for-covert-access/)) Establishing a connection to a Wi-Fi access point requires a certain level of proximity to both discover and maintain a stable network connection. 

Adversaries may establish a wireless connection through various methods, such as by physically positioning themselves near a Wi-Fi network to conduct close access operations. To bypass the need for physical proximity, adversaries may attempt to remotely compromise nearby third-party systems that have both wired and wireless network connections available (i.e., dual-homed systems). These third-party compromised devices can then serve as a bridge to connect to a target’s Wi-Fi network.([Nearest Neighbor Volexity](https://www.volexity.com/blog/2024/11/22/the-nearest-neighbor-attack-how-a-russian-apt-weaponized-nearby-wi-fi-networks-for-covert-access/))

Once an initial wireless connection is achieved, adversaries may leverage this access for follow-on activities in the victim network or further targeting of specific devices on the network. Adversaries may perform [[kb/mitre/techniques/T1040-network-sniffing|Network Sniffing]] or [[kb/mitre/techniques/T1557-adversary-in-the-middle|Adversary-in-the-Middle]] activities for [[kb/mitre/tactics/TA0006-credential-access|Credential Access]] or [[kb/mitre/tactics/TA0007-discovery|Discovery]].

**Tactics:** [[kb/mitre/tactics/TA0001-initial-access|TA0001 Initial Access]]  
**Technique:** [[kb/mitre/techniques/T1669-wi-fi-networks|T1669 Wi-Fi Networks]]

- [[ws/mitre/techniques/T1669-wi-fi-networks-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0536 Detection Strategy for Wi-Fi Networks](https://attack.mitre.org/detectionstrategies/DET0536)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0051-firewall-rule-modification|DC0051 Firewall Rule Modification]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Nearest Neighbor Volexity](https://www.volexity.com/blog/2024/11/22/the-nearest-neighbor-attack-how-a-russian-apt-weaponized-nearby-wi-fi-networks-for-covert-access/)
- [DOJ GRU Charges 2018](https://www.justice.gov/archives/opa/pr/us-charges-russian-gru-officers-international-hacking-and-related-influence-and)
