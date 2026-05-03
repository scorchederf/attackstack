---
title: "Network Share Discovery"
mitre_id: "T1135"
type: "technique"
stix_id: "attack-pattern--3489cfc5-640f-4bb3-a103-9137b97de79f"
created: "2017-12-14T16:46:06.044Z"
modified: "2025-10-24T17:48:37.475Z"
version: "3.2"
domains:
  - "enterprise-attack"
contributors:
  - "Praetorian"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1135"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1135"
    url: "https://attack.mitre.org/techniques/T1135"
  - source_name: "TechNet Shared Folder"
    url: "https://technet.microsoft.com/library/cc770880.aspx"
  - source_name: "Wikipedia Shared Resource"
    url: "https://en.wikipedia.org/wiki/Shared_resource"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/discovery"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0007"
platforms:
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0021"
  - "DC0032"
  - "DC0048"
  - "DC0064"
  - "DC0078"
  - "DC0082"
tools:
  - "S0488"
  - "S0363"
  - "S0250"
  - "S0039"
  - "S0192"
  - "S0692"
---

Adversaries may look for folders and drives shared on remote systems as a means of identifying sources of information to gather as a precursor for Collection and to identify potential systems of interest for Lateral Movement. Networks often contain shared network drives and folders that enable users to access file directories on various systems across a network. 

File sharing over a Windows network occurs over the SMB protocol. ([Wikipedia Shared Resource](https://en.wikipedia.org/wiki/Shared_resource)) ([TechNet Shared Folder](https://technet.microsoft.com/library/cc770880.aspx)) [[kb/mitre/tools/net_s0039|Net]] can be used to query a remote system for available shared drives using the `net view \\\\remotesystem` command. It can also be used to query shared drives on the local system using `net share`. For macOS, the `sharing -l` command lists all shared points used for smb services.

**Tactics:** [[kb/mitre/tactics/TA0007-discovery|TA0007 Discovery]]  
**Technique:** [[kb/mitre/techniques/T1135-network-share-discovery|T1135 Network Share Discovery]]

- [[ws/mitre/techniques/T1135-network-share-discovery-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/crackmapexec_s0488|CrackMapExec (S0488)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/koadic_s0250|Koadic (S0250)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0182 Behavior-chain detection for T1135 Network Share Discovery across Windows, Linux, and macOS](https://attack.mitre.org/detectionstrategies/DET0182)

## Data Components

- [[kb/mitre/data-components/DC0021-os-api-execution|DC0021 OS API Execution]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0048-named-pipe-metadata|DC0048 Named Pipe Metadata]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0078-network-traffic-flow|DC0078 Network Traffic Flow]]
- [[kb/mitre/data-components/DC0082-network-connection-creation|DC0082 Network Connection Creation]]

## References

- [TechNet Shared Folder](https://technet.microsoft.com/library/cc770880.aspx)
- [Wikipedia Shared Resource](https://en.wikipedia.org/wiki/Shared_resource)
