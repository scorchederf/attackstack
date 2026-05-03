---
title: "Subvert Trust Controls"
mitre_id: "T1553"
type: "technique"
stix_id: "attack-pattern--b83e166d-13d7-4b52-8677-dff90c548fd7"
created: "2020-02-05T14:54:07.588Z"
modified: "2026-04-16T20:07:53.101Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1553"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1553"
    url: "https://attack.mitre.org/techniques/T1553"
  - source_name: "SpectorOps Subverting Trust Sept 2017"
    url: "https://specterops.io/assets/resources/SpecterOps_Subverting_Trust_in_Windows.pdf"
  - source_name: "Securelist Digital Certificates"
    url: "https://securelist.com/why-you-shouldnt-completely-trust-files-signed-with-digital-certificates/68593/"
  - source_name: "Symantec Digital Certificates"
    url: "http://www.symantec.com/connect/blogs/how-attackers-steal-private-keys-digital-certificates"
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
  - "Linux"
  - "macOS"
  - "Windows"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0032"
  - "DC0039"
  - "DC0059"
  - "DC0063"
  - "DC0064"
tools:
  - "S0160"
  - "S0527"
  - "S9003"
  - "S0262"
---

Adversaries may undermine security controls that will either warn users of untrusted activity or prevent execution of untrusted programs. Operating systems and security products may contain mechanisms to identify programs or websites as possessing some level of trust. Examples of such features would include a program being allowed to run because it is signed by a valid code signing certificate, a program prompting the user with a warning because it has an attribute set from being downloaded from the Internet, or getting an indication that you are about to connect to an untrusted site.

Adversaries may attempt to subvert these trust mechanisms. The method adversaries use will depend on the specific mechanism they seek to subvert. Adversaries may conduct [[kb/mitre/techniques/T1222-file-and-directory-permissions-modification|File and Directory Permissions Modification]] or [[kb/mitre/techniques/T1112-modify-registry|Modify Registry]] in support of subverting these controls.([SpectorOps Subverting Trust Sept 2017](https://specterops.io/assets/resources/SpecterOps_Subverting_Trust_in_Windows.pdf)) Adversaries may also create or steal code signing certificates to acquire trust on target systems.([Securelist Digital Certificates](https://securelist.com/why-you-shouldnt-completely-trust-files-signed-with-digital-certificates/68593/))([Symantec Digital Certificates](http://www.symantec.com/connect/blogs/how-attackers-steal-private-keys-digital-certificates)) 

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1553-subvert-trust-controls|T1553 Subvert Trust Controls]]

- [[ws/mitre/techniques/T1553-subvert-trust-controls-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/certutil_s0160|certutil (S0160)]]
- [[kb/mitre/tools/cspy_downloader_s0527|CSPY Downloader (S0527)]]
- [[kb/mitre/tools/evilginx2_s9003|evilginx2 (S9003)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]

## Detection

- [DET0452 Detect Subversion of Trust Controls via Certificate, Registry, and Attribute Manipulation](https://attack.mitre.org/detectionstrategies/DET0452)

## Data Components

- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0059-file-metadata|DC0059 File Metadata]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]

## References

- [SpectorOps Subverting Trust Sept 2017](https://specterops.io/assets/resources/SpecterOps_Subverting_Trust_in_Windows.pdf)
- [Securelist Digital Certificates](https://securelist.com/why-you-shouldnt-completely-trust-files-signed-with-digital-certificates/68593/)
- [Symantec Digital Certificates](http://www.symantec.com/connect/blogs/how-attackers-steal-private-keys-digital-certificates)
