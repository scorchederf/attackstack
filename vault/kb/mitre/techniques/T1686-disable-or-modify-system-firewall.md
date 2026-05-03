---
title: "Disable or Modify System Firewall"
mitre_id: "T1686"
type: "technique"
stix_id: "attack-pattern--eec096b8-c207-43df-b6c1-11523861e452"
created: "2026-04-14T22:53:27.275Z"
modified: "2026-04-22T15:36:31.474Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1686"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1686"
    url: "https://attack.mitre.org/techniques/T1686"
  - source_name: "Broadcom ESXi Firewall"
    url: "https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/7-0/add-allowed-ip-addresses-for-an-esxi-host-by-using-the-vmware-host-client.html"
  - source_name: "Trellix Rnasomhouse 2024"
    url: "https://www.trellix.com/en-au/blogs/research/ransomhouse-am-see/"
  - source_name: "change_rdp_port_conti"
    url: "https://x.com/TheDFIRReport/status/1498657772254240768"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0051"
  - "DC0063"
  - "DC0064"
tools:
  - "S0108"
  - "S1091"
---

Adversaries may disable or modify host-based or network firewalls to impair defensive mechanisms and enable further action. Once an adversary has gathered sufficient privileges, they can tamper with firewall services, policies, or rule sets to remove restrictions on inbound or outbound traffic. For example, this may include turning off firewall profiles, altering existing rules to permit previously blocked ports or protocols, or adding new rules that create covert communication paths (e.g., adding a new firewall rule for a well-known protocol (such as RDP) using a non-traditional and potentially less securitized port.([change_rdp_port_conti](https://x.com/TheDFIRReport/status/1498657772254240768))

Adversaries may disable or modify firewalls using different behaviors, depending on the platform. For example, in ESXi, firewall rules may be modified directly via the esxcli (e.g., via esxcli network firewall set) or via the vCenter user interface.([Broadcom ESXi Firewall](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/7-0/add-allowed-ip-addresses-for-an-esxi-host-by-using-the-vmware-host-client.html))([Trellix Rnasomhouse 2024](https://www.trellix.com/en-au/blogs/research/ransomhouse-am-see/))

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1686-disable-or-modify-system-firewall|T1686 Disable or Modify System Firewall]]

- [[ws/mitre/techniques/T1686-disable-or-modify-system-firewall-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/netsh_s0108|netsh (S0108)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]

## Detection

- [DET0145 Detection of Disabled or Modified System Firewalls across OS Platforms.](https://attack.mitre.org/detectionstrategies/DET0145)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0051-firewall-rule-modification|DC0051 Firewall Rule Modification]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [Broadcom ESXi Firewall](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/7-0/add-allowed-ip-addresses-for-an-esxi-host-by-using-the-vmware-host-client.html)
- [Trellix Rnasomhouse 2024](https://www.trellix.com/en-au/blogs/research/ransomhouse-am-see/)
- [change_rdp_port_conti](https://x.com/TheDFIRReport/status/1498657772254240768)
