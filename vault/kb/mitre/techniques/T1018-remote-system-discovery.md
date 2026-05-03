---
title: "Remote System Discovery"
mitre_id: "T1018"
type: "technique"
stix_id: "attack-pattern--e358d692-23c0-4a31-9eb6-ecc13a8d7735"
created: "2017-05-31T21:30:28.187Z"
modified: "2025-10-24T17:49:31.319Z"
version: "3.6"
domains:
  - "enterprise-attack"
contributors:
  - "Daniel Stepanic, Elastic"
  - "RedHuntLabs, @redhuntlabs"
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1018"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1018"
    url: "https://attack.mitre.org/techniques/T1018"
  - source_name: "CISA AR21-126A FIVEHANDS May 2021"
    url: "https://us-cert.cisa.gov/ncas/analysis-reports/ar21-126a"
  - source_name: "Elastic - Koadiac Detection with EQL"
    url: "https://www.elastic.co/security-labs/embracing-offensive-tooling-building-detections-against-koadic-using-eql"
  - source_name: "US-CERT-TA18-106A"
    url: "https://www.us-cert.gov/ncas/alerts/TA18-106A"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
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
  - "DC0055"
  - "DC0064"
  - "DC0082"
tools:
  - "S0552"
  - "S0099"
  - "S0521"
  - "S0488"
  - "S0590"
  - "S0039"
  - "S0359"
  - "S0097"
  - "S0684"
  - "S0692"
---

Adversaries may attempt to get a listing of other systems by IP address, hostname, or other logical identifier on a network that may be used for Lateral Movement from the current system. Functionality could exist within remote access tools to enable this, but utilities available on the operating system could also be used such as  [[kb/mitre/tools/ping_s0097|Ping]], `net view` using [[kb/mitre/tools/net_s0039|Net]], or, on ESXi servers, `esxcli network diag ping`.

Adversaries may also analyze data from local host files (ex: `C:\Windows\System32\Drivers\etc\hosts` or `/etc/hosts`) or other passive means (such as local [[kb/mitre/tools/arp_s0099|Arp]] cache entries) in order to discover the presence of remote systems in an environment.

Adversaries may also target discovery of network infrastructure as well as leverage [[kb/mitre/techniques/T1059.008-network-device-cli|Network Device CLI]] commands on network devices to gather detailed information about systems within a network (e.g. `show cdp neighbors`, `show arp`).([US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A))([CISA AR21-126A FIVEHANDS May 2021](https://us-cert.cisa.gov/ncas/analysis-reports/ar21-126a))  


**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1018-remote-system-discovery|T1018 Remote System Discovery]]

- [[ws/mitre/techniques/T1018-remote-system-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/adfind_s0552|AdFind (S0552)]]
- [[kb/mitre/tools/arp_s0099|Arp (S0099)]]
- [[kb/mitre/tools/bloodhound_s0521|BloodHound (S0521)]]
- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/nbtscan_s0590|NBTscan (S0590)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/nltest_s0359|Nltest (S0359)]]
- [[kb/mitre/tools/ping_s0097|Ping (S0097)]]
- [[kb/mitre/tools/roadtools_s0684|ROADTools (S0684)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0574 Detection Strategy for Remote System Enumeration Behavior](https://attack.mitre.org/detectionstrategies/DET0574)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [CISA AR21-126A FIVEHANDS May 2021](https://us-cert.cisa.gov/ncas/analysis-reports/ar21-126a)
- [US-CERT-TA18-106A](https://www.us-cert.gov/ncas/alerts/TA18-106A)
