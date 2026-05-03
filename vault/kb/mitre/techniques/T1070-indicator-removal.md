---
title: "Indicator Removal"
mitre_id: "T1070"
type: "technique"
stix_id: "attack-pattern--799ace7f-e227-4411-baa0-8868704f2a69"
created: "2017-05-31T21:30:55.892Z"
modified: "2026-04-15T15:10:02.929Z"
version: "3.0"
domains:
  - "enterprise-attack"
contributors:
  - "Brad Geesaman, @bradgeesaman"
  - "Ed Williams, Trustwave, SpiderLabs"
  - "Blake Strom, Microsoft 365 Defender"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1070"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1070"
    url: "https://attack.mitre.org/techniques/T1070"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/esxi"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/office-suite"
  - "os/windows"
  - "tactic/stealth"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0005"
platforms:
  - "Containers"
  - "ESXi"
  - "Linux"
  - "macOS"
  - "Network Devices"
  - "Office Suite"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0012"
  - "DC0038"
  - "DC0040"
  - "DC0059"
  - "DC0061"
  - "DC0063"
tools:
  - "S0106"
  - "S0527"
  - "S0695"
  - "S0363"
  - "S0434"
  - "S0500"
  - "S0039"
  - "S1050"
  - "S0332"
  - "S0195"
  - "S0692"
---

Adversaries may selectively delete or modify artifacts generated to reduce indications of their presence and blend in with legitimate activity. Rather than broadly removing evidence, adversaries may target specific artifacts that appear anomalous or are likely to draw scrutiny, while leaving sufficient data intact to maintain the appearance of normal system behavior.

Artifacts such as command histories, log entries, or file metadata may be altered in ways that align with expected user or system activity. Location, format, and type of artifact (such as command or login history) are often platform-specific, allowing adversaries to tailor modifications that minimize suspicion.

These actions may not prevent detection entirely but can delay recognition of malicious activity or reduce the fidelity of alerts by making events appear benign or consistent with routine operations. Additionally, selectively removed or modified artifacts may still be recoverable through deeper forensic analysis, though their absence or alteration can complicate timeline reconstruction and attribution.

**Tactics:** [[kb/mitre/tactics/TA0005-stealth|TA0005 Stealth]]  
**Technique:** [[kb/mitre/techniques/T1070-indicator-removal|T1070 Indicator Removal]]

- [[ws/mitre/techniques/T1070-indicator-removal-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/cmd_s0106|cmd (S0106)]]
- [[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader (S0527)]]
- [[kb/mitre/tools/donut_s0695|Donut (S0695)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/imminent_monitor_s0434|Imminent Monitor (S0434)]]
- [[kb/mitre/tools/mcmd_s0500|MCMD (S0500)]]
- [[kb/mitre/tools/net_s0039|Net (S0039)]]
- [[kb/mitre/tools/pcshare_s1050|PcShare (S1050)]]
- [[kb/mitre/tools/remcos_s0332|Remcos (S0332)]]
- [[kb/mitre/tools/sdelete_s0195|SDelete (S0195)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0184 Behavioral Detection of Indicator Removal Across Platforms](https://attack.mitre.org/detectionstrategies/DET0184)

## Data Components

- [[kb/mitre/data-components/DC0012-scheduled-job-modification|DC0012 Scheduled Job Modification]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0040-file-deletion|DC0040 File Deletion]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]

## References

None.
