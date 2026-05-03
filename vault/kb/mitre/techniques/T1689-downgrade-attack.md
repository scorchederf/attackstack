---
title: "Downgrade Attack"
mitre_id: "T1689"
type: "technique"
stix_id: "attack-pattern--30904c16-39f9-41c6-b01a-500eb8878442"
created: "2026-04-14T22:53:28.276Z"
modified: "2026-04-22T15:44:42.756Z"
version: "1.0"
domains:
  - "enterprise-attack"
contributors:
  - "Arad Inbar, Fidelis Security"
  - "Daniel Feichter, @VirtualAllocEx, Infosec Tirol"
  - "Mayuresh Dani, Qualys"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1689"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1689"
    url: "https://attack.mitre.org/techniques/T1689"
  - source_name: "SafeBreach"
    url: "https://www.safebreach.com/blog/downgrade-attacks-using-windows-updates/"
  - source_name: "CrowdStrike Downgrade attack 2"
    url: "https://www.crowdstrike.com/en-us/cybersecurity-101/cyberattacks/downgrade-attack/"
  - source_name: "Targeted SSL Stripping Attacks Are Real"
    url: "https://blog.checkpoint.com/research/targeted-ssl-stripping-attacks-are-real/amp/"
  - source_name: "CrowdStrike downgrade attack"
    url: "https://www.crowdstrike.com/en-us/blog/how-falcon-complete-stopped-a-big-game-hunting-ransomware-attack/"
  - source_name: "att_def_ps_logging"
    url: "https://nsfocusglobal.com/attack-and-defense-around-powershell-event-logging/"
  - source_name: "Google Cloud downgrade attack"
    url: "https://cloud.google.com/blog/topics/threat-intelligence/bring-your-own-land-novel-red-teaming-technique/"
  - source_name: "Praetorian TLS Downgrade Attack 2014"
    url: "https://www.praetorian.com/blog/man-in-the-middle-tls-ssl-protocol-downgrade-attack/"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "macOS"
  - "Windows"
  - "Linux"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0034"
  - "DC0063"
  - "DC0064"
tools:
  - "S0692"
---

Adversaries may downgrade or use a version of system features that may be outdated, vulnerable, and/or does not support updated security controls. Downgrade attacks typically take advantage of a system’s backward compatibility to force it into less secure modes of operation.

Adversaries may downgrade and use various less-secure versions of features of a system, such as [[kb/mitre/techniques/T1059-command-and-scripting-interpreter|Command and Scripting Interpreter]] or even network protocols that can be abused to enable [[kb/mitre/techniques/T1557-adversary-in-the-middle|Adversary-in-the-Middle]] or [[kb/mitre/techniques/T1040-network-sniffing|Network Sniffing]].([Praetorian TLS Downgrade Attack 2014](https://www.praetorian.com/blog/man-in-the-middle-tls-ssl-protocol-downgrade-attack/)) For example, [[kb/mitre/techniques/T1059.001-powershell|PowerShell]] versions 5+ includes Script Block Logging (SBL), which can record executed script content. However, adversaries may attempt to execute a previous version of PowerShell that does not support SBL with the intent to impair defenses while running malicious scripts that may have otherwise been detected.([CrowdStrike downgrade attack](https://www.crowdstrike.com/en-us/blog/how-falcon-complete-stopped-a-big-game-hunting-ransomware-attack/))([Google Cloud downgrade attack](https://cloud.google.com/blog/topics/threat-intelligence/bring-your-own-land-novel-red-teaming-technique/))([att_def_ps_logging](https://nsfocusglobal.com/attack-and-defense-around-powershell-event-logging/))

Adversaries may similarly target network traffic to downgrade from an encrypted HTTPS connection to an unsecured HTTP connection that exposes network data in clear text.([Targeted SSL Stripping Attacks Are Real](https://blog.checkpoint.com/research/targeted-ssl-stripping-attacks-are-real/amp/))([CrowdStrike Downgrade attack 2](https://www.crowdstrike.com/en-us/cybersecurity-101/cyberattacks/downgrade-attack/)) On Windows systems, adversaries may downgrade the boot manager to a vulnerable version that bypasses Secure Boot, granting the ability to disable various operating system security mechanisms.([SafeBreach](https://www.safebreach.com/blog/downgrade-attacks-using-windows-updates/))

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1689-downgrade-attack|T1689 Downgrade Attack]]

- [[ws/mitre/techniques/T1689-downgrade-attack-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]

## Detection

- [DET0350 Detecting Downgrade Attacks](https://attack.mitre.org/detectionstrategies/DET0350)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0034-process-metadata|DC0034 Process Metadata]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [SafeBreach](https://www.safebreach.com/blog/downgrade-attacks-using-windows-updates/)
- [CrowdStrike Downgrade attack 2](https://www.crowdstrike.com/en-us/cybersecurity-101/cyberattacks/downgrade-attack/)
- [Targeted SSL Stripping Attacks Are Real](https://blog.checkpoint.com/research/targeted-ssl-stripping-attacks-are-real/amp/)
- [CrowdStrike downgrade attack](https://www.crowdstrike.com/en-us/blog/how-falcon-complete-stopped-a-big-game-hunting-ransomware-attack/)
- [att_def_ps_logging](https://nsfocusglobal.com/attack-and-defense-around-powershell-event-logging/)
- [Google Cloud downgrade attack](https://cloud.google.com/blog/topics/threat-intelligence/bring-your-own-land-novel-red-teaming-technique/)
- [Praetorian TLS Downgrade Attack 2014](https://www.praetorian.com/blog/man-in-the-middle-tls-ssl-protocol-downgrade-attack/)
