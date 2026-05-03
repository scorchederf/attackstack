---
title: "Network Sniffing"
mitre_id: "T1040"
type: "technique"
stix_id: "attack-pattern--3257eb21-f9a7-4430-8de1-d8b6e288f529"
created: "2017-05-31T21:30:41.399Z"
modified: "2025-10-24T17:48:36.910Z"
version: "1.7"
domains:
  - "enterprise-attack"
contributors:
  - "Oleg Kolesnikov, Securonix"
  - "Tiago Faria, 3CORESec"
  - "Austin Clark, @c2defense"
  - "Itamar Mizrahi, Cymptom"
  - "Eliraz Levi, Hunters"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1040"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1040"
    url: "https://attack.mitre.org/techniques/T1040"
  - source_name: "AWS Traffic Mirroring"
    url: "https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-how-it-works.html"
  - source_name: "capture_embedded_packet_on_software"
    url: "https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-embedded-packet-capture/116045-productconfig-epc-00.html"
  - source_name: "GCP Packet Mirroring"
    url: "https://cloud.google.com/vpc/docs/packet-mirroring"
  - source_name: "SpecterOps AWS Traffic Mirroring"
    url: "https://posts.specterops.io/through-the-looking-glass-part-1-f539ae308512"
  - source_name: "Azure Virtual Network TAP"
    url: "https://docs.microsoft.com/en-us/azure/virtual-network/virtual-network-tap-overview"
  - source_name: "Rhino Security Labs AWS VPC Traffic Mirroring"
    url: "https://rhinosecuritylabs.com/aws/abusing-vpc-traffic-mirroring-in-aws/"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/credential-access"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
  - "TA0007"
platforms:
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0032"
  - "DC0060"
  - "DC0064"
  - "DC0069"
  - "DC0085"
tools:
  - "S0363"
  - "S0357"
  - "S0590"
  - "S0378"
  - "S0174"
---

Adversaries may passively sniff network traffic to capture information about an environment, including authentication material passed over the network. Network sniffing refers to using the network interface on a system to monitor or capture information sent over a wired or wireless connection. An adversary may place a network interface into promiscuous mode to passively access data in transit over the network, or use span ports to capture a larger amount of data.

Data captured via this technique may include user credentials, especially those sent over an insecure, unencrypted protocol. Techniques for name service resolution poisoning, such as [[kb/mitre/techniques/T1557.001-name-resolution-poisoning-and-smb-relay|Name Resolution Poisoning and SMB Relay]], can also be used to capture credentials to websites, proxies, and internal systems by redirecting traffic to an adversary.

Network sniffing may reveal configuration details, such as running services, version numbers, and other network characteristics (e.g. IP addresses, hostnames, VLAN IDs) necessary for subsequent [[kb/mitre/tactics/TA0008-lateral-movement|Lateral Movement]] and/or [[kb/mitre/tactics/TA0005-stealth|Stealth]] activities. Adversaries may likely also utilize network sniffing during [[kb/mitre/techniques/T1557-adversary-in-the-middle|Adversary-in-the-Middle]] (AiTM) to passively gain additional knowledge about the environment.

In cloud-based environments, adversaries may still be able to use traffic mirroring services to sniff network traffic from virtual machines. For example, AWS Traffic Mirroring, GCP Packet Mirroring, and Azure vTap allow users to define specified instances to collect traffic from and specified targets to send collected traffic to.([AWS Traffic Mirroring](https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-how-it-works.html))([GCP Packet Mirroring](https://cloud.google.com/vpc/docs/packet-mirroring))([Azure Virtual Network TAP](https://docs.microsoft.com/en-us/azure/virtual-network/virtual-network-tap-overview)) Often, much of this traffic will be in cleartext due to the use of TLS termination at the load balancer level to reduce the strain of encrypting and decrypting traffic.([Rhino Security Labs AWS VPC Traffic Mirroring](https://rhinosecuritylabs.com/aws/abusing-vpc-traffic-mirroring-in-aws/))([SpecterOps AWS Traffic Mirroring](https://posts.specterops.io/through-the-looking-glass-part-1-f539ae308512)) The adversary can then use exfiltration techniques such as Transfer Data to Cloud Account in order to access the sniffed traffic.([Rhino Security Labs AWS VPC Traffic Mirroring](https://rhinosecuritylabs.com/aws/abusing-vpc-traffic-mirroring-in-aws/))

On network devices, adversaries may perform network captures using [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] commands such as `monitor capture`.([US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A))([capture_embedded_packet_on_software](https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-embedded-packet-capture/116045-productconfig-epc-00.html))

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]], [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1040-network-sniffing|T1040 Network Sniffing]]

- [[ws/mitre/techniques/T1040-network-sniffing-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/impacket_s0357|Impacket (S0357)]]
- [[kb/mitre/tools/nbtscan_s0590|NBTscan (S0590)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/responder_s0174|Responder (S0174)]]

## Detection

- [DET0314 Detection Strategy for Network Sniffing Across Platforms](https://attack.mitre.org/detectionstrategies/DET0314)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0060-service-creation|DC0060 Service Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0069-cloud-service-modification|DC0069 Cloud Service Modification]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [AWS Traffic Mirroring](https://docs.aws.amazon.com/vpc/latest/mirroring/traffic-mirroring-how-it-works.html)
- [capture_embedded_packet_on_software](https://www.cisco.com/c/en/us/support/docs/ios-nx-os-software/ios-embedded-packet-capture/116045-productconfig-epc-00.html)
- [GCP Packet Mirroring](https://cloud.google.com/vpc/docs/packet-mirroring)
- [SpecterOps AWS Traffic Mirroring](https://posts.specterops.io/through-the-looking-glass-part-1-f539ae308512)
- [Azure Virtual Network TAP](https://docs.microsoft.com/en-us/azure/virtual-network/virtual-network-tap-overview)
- [Rhino Security Labs AWS VPC Traffic Mirroring](https://rhinosecuritylabs.com/aws/abusing-vpc-traffic-mirroring-in-aws/)
- [US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)
