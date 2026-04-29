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
data_sources: []
data_components: []
tools:
  - "S0108"
---

Adversaries may disable or modify host-based or network firewalls to impair defensive mechanisms and enable further action. Once an adversary has gathered sufficient privileges, they can tamper with firewall services, policies, or rule sets to remove restrictions on inbound or outbound traffic. For example, this may include turning off firewall profiles, altering existing rules to permit previously blocked ports or protocols, or adding new rules that create covert communication paths (e.g., adding a new firewall rule for a well-known protocol (such as RDP) using a non-traditional and potentially less securitized port.(Citation: change_rdp_port_conti)

Adversaries may disable or modify firewalls using different behaviors, depending on the platform. For example, in ESXi, firewall rules may be modified directly via the esxcli (e.g., via esxcli network firewall set) or via the vCenter user interface.(Citation: Broadcom ESXi Firewall)(Citation: Trellix Rnasomhouse 2024)

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1686-disable-or-modify-system-firewall|T1686 Disable or Modify System Firewall]]

- [[ws/mitre/techniques/T1686-disable-or-modify-system-firewall-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/netsh_s0108|netsh (S0108)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1686](https://attack.mitre.org/techniques/T1686)
- [Broadcom ESXi Firewall](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/7-0/add-allowed-ip-addresses-for-an-esxi-host-by-using-the-vmware-host-client.html)
- [Trellix Rnasomhouse 2024](https://www.trellix.com/en-au/blogs/research/ransomhouse-am-see/)
- [change_rdp_port_conti](https://x.com/TheDFIRReport/status/1498657772254240768)
