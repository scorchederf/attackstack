---
title: "Traffic Signaling"
mitre_id: "T1205"
type: "technique"
stix_id: "attack-pattern--451a9977-d255-43c9-b431-66de80130c8c"
created: "2018-04-18T17:59:24.739Z"
modified: "2026-04-15T22:44:32.591Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Josh Day, Gigamon"
  - "Tony Lee"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1205"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1205"
    url: "https://attack.mitre.org/techniques/T1205"
  - source_name: "Bleeping Computer - Ryuk WoL"
    url: "https://www.bleepingcomputer.com/news/security/ryuk-ransomware-uses-wake-on-lan-to-encrypt-offline-devices/"
  - source_name: "AMD Magic Packet"
    url: "https://www.amd.com/system/files/TechDocs/20213.pdf"
  - source_name: "Mandiant - Synful Knock"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/synful-knock-acis/"
  - source_name: "Cisco Synful Knock Evolution"
    url: "https://blogs.cisco.com/security/evolution-of-attacks-on-cisco-ios-devices"
  - source_name: "Hartrell cd00r 2002"
    url: "https://www.giac.org/paper/gcih/342/handle-cd00r-invisible-backdoor/103631"
  - source_name: "Cisco Blog Legacy Device Attacks"
    url: "https://community.cisco.com/t5/security-blogs/attackers-continue-to-target-legacy-devices/ba-p/4169954"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/command-and-control"
  - "tactic/persistence"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0003"
  - "TA0005"
  - "TA0011"
platforms:
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0064"
  - "DC0078"
  - "DC0082"
  - "DC0085"
tools: []
---

Adversaries may use traffic signaling to hide open ports or other malicious functionality used for persistence or command and control. Traffic signaling involves the use of a magic value or sequence that must be sent to a system to trigger a special response, such as opening a closed port or executing a malicious task. This may take the form of sending a series of packets with certain characteristics before a port will be opened that the adversary can use for command and control. Usually this series of packets consists of attempted connections to a predefined sequence of closed ports (i.e. [[kb/mitre/techniques/T1205.001-port-knocking|Port Knocking]]), but can involve unusual flags, specific strings, or other unique characteristics. After the sequence is completed, opening a port may be accomplished by the host-based firewall, but could also be implemented by custom software.

Adversaries may also communicate with an already open port, but the service listening on that port will only respond to commands or trigger other malicious functionality if passed the appropriate magic value(s).

The observation of the signal packets to trigger the communication can be conducted through different methods. One means, originally implemented by Cd00r ([Hartrell cd00r 2002](https://www.giac.org/paper/gcih/342/handle-cd00r-invisible-backdoor/103631)), is to use the libpcap libraries to sniff for the packets in question. Another method leverages raw sockets, which enables the malware to use ports that are already open for use by other programs.

On network devices, adversaries may use crafted packets to enable [[kb/mitre/techniques/T1556.004-network-device-authentication|Network Device Authentication]] for standard services offered by the device such as telnet.  Such signaling may also be used to open a closed service port such as telnet, or to trigger module modification of malware implants on the device, adding, removing, or changing malicious capabilities.  Adversaries may use crafted packets to attempt to connect to one or more (open or closed) ports, but may also attempt to connect to a router interface, broadcast, and network address IP on the same port in order to achieve their goals and objectives.([Cisco Synful Knock Evolution](https://blogs.cisco.com/security/evolution-of-attacks-on-cisco-ios-devices))([Mandiant - Synful Knock](https://cloud.google.com/blog/topics/threat-intelligence/synful-knock-acis/))([Cisco Blog Legacy Device Attacks](https://community.cisco.com/t5/security-blogs/attackers-continue-to-target-legacy-devices/ba-p/4169954))  To enable this traffic signaling on embedded devices, adversaries must first achieve and leverage [[kb/mitre/techniques/T1601.001-patch-system-image|Patch System Image]] due to the monolithic nature of the architecture.

Adversaries may also use the Wake-on-LAN feature to turn on powered off systems. Wake-on-LAN is a hardware feature that allows a powered down system to be powered on, or woken up, by sending a magic packet to it. Once the system is powered on, it may become a target for lateral movement.([Bleeping Computer - Ryuk WoL](https://www.bleepingcomputer.com/news/security/ryuk-ransomware-uses-wake-on-lan-to-encrypt-offline-devices/))([AMD Magic Packet](https://www.amd.com/system/files/TechDocs/20213.pdf))

**Tactics:** [[kb/mitre/tactics/TA0003-persistence|TA0003 Persistence]], [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]], [[kb/mitre/tactics/TA0011-command-and-control|TA0011 Command and Control]]  
**Technique:** [[kb/mitre/techniques/T1205-traffic-signaling|T1205 Traffic Signaling]]

- [[ws/mitre/techniques/T1205-traffic-signaling-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0524 Traffic Signaling (Port-knock / magic-packet → firewall or service activation) – T1205](https://attack.mitre.org/detectionstrategies/DET0524)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Bleeping Computer - Ryuk WoL](https://www.bleepingcomputer.com/news/security/ryuk-ransomware-uses-wake-on-lan-to-encrypt-offline-devices/)
- [AMD Magic Packet](https://www.amd.com/system/files/TechDocs/20213.pdf)
- [Mandiant - Synful Knock](https://cloud.google.com/blog/topics/threat-intelligence/synful-knock-acis/)
- [Cisco Synful Knock Evolution](https://blogs.cisco.com/security/evolution-of-attacks-on-cisco-ios-devices)
- [Hartrell cd00r 2002](https://www.giac.org/paper/gcih/342/handle-cd00r-invisible-backdoor/103631)
- [Cisco Blog Legacy Device Attacks](https://community.cisco.com/t5/security-blogs/attackers-continue-to-target-legacy-devices/ba-p/4169954)
