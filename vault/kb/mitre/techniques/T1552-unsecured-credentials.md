---
title: "Unsecured Credentials"
mitre_id: "T1552"
type: "technique"
stix_id: "attack-pattern--435dfb86-2697-4867-85b5-2fef496c0517"
created: "2020-02-04T12:47:23.631Z"
modified: "2025-10-24T17:48:42.785Z"
version: "1.5"
domains:
  - "enterprise-attack"
contributors:
  - "Austin Clark, @c2defense"
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1552"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1552"
    url: "https://attack.mitre.org/techniques/T1552"
  - source_name: "Brining MimiKatz to Unix"
    url: "https://labs.portcullis.co.uk/download/eu-18-Wadhwa-Brown-Where-2-worlds-collide-Bringing-Mimikatz-et-al-to-UNIX.pdf"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/containers"
  - "os/iaas"
  - "os/identity-provider"
  - "os/linux"
  - "os/mac"
  - "os/network-devices"
  - "os/office-suite"
  - "os/saas"
  - "os/windows"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
platforms:
  - "Windows"
  - "SaaS"
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Containers"
  - "Network Devices"
  - "Office Suite"
  - "Identity Provider"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0002"
  - "DC0032"
  - "DC0038"
  - "DC0039"
  - "DC0055"
  - "DC0063"
  - "DC0064"
  - "DC0070"
  - "DC0085"
tools:
  - "S0677"
  - "S0363"
  - "S0349"
  - "S0002"
  - "S1131"
  - "S1091"
  - "S0683"
  - "S0378"
  - "S0194"
  - "S0192"
  - "S0262"
  - "S0075"
  - "S0692"
  - "S9009"
---

Adversaries may search compromised systems to find and obtain insecurely stored credentials. These credentials can be stored and/or misplaced in many locations on a system, including plaintext files (e.g. [[kb/mitre/techniques/T1552.003-shell-history|Shell History]]), operating system or application-specific repositories (e.g. [[kb/mitre/techniques/T1552.002-credentials-in-registry|Credentials in Registry]]),  or other specialized files/artifacts (e.g. [[kb/mitre/techniques/T1552.004-private-keys|Private Keys]]).([Brining MimiKatz to Unix](https://labs.portcullis.co.uk/download/eu-18-Wadhwa-Brown-Where-2-worlds-collide-Bringing-Mimikatz-et-al-to-UNIX.pdf))

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1552-unsecured-credentials|T1552 Unsecured Credentials]]

- [[ws/mitre/techniques/T1552-unsecured-credentials-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/aadinternals_s0677|AADInternals (S0677)]]
- [[kb/mitre/tools/empire_s0363|Empire (S0363)]]
- [[kb/mitre/tools/lazagne_s0349|LaZagne (S0349)]]
- [[kb/mitre/tools/mimikatz_s0002|Mimikatz (S0002)]]
- [[kb/mitre/tools/nppspy_s1131|NPPSPY (S1131)]]
- [[kb/mitre/tools/pacu_s1091|Pacu (S1091)]]
- [[kb/mitre/tools/peirates_s0683|Peirates (S0683)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/powersploit_s0194|PowerSploit (S0194)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]
- [[kb/mitre/tools/reg_s0075|Reg (S0075)]]
- [[kb/mitre/tools/silenttrinity_s0692|SILENTTRINITY (S0692)]]
- [[kb/mitre/tools/trufflehog_s9009|TruffleHog (S9009)]]

## Detection

- [DET0412 Detect Access or Search for Unsecured Credentials Across Platforms](https://attack.mitre.org/detectionstrategies/DET0412)

## Data Components

- [[kb/mitre/data-components/DC0002-user-account-authentication|DC0002 User Account Authentication]]
- [[kb/mitre/data-components/DC0032-process-creation|DC0032 Process Creation]]
- [[kb/mitre/data-components/DC0038-application-log-content|DC0038 Application Log Content]]
- [[kb/mitre/data-components/DC0039-file-creation|DC0039 File Creation]]
- [[kb/mitre/data-components/DC0055-file-access|DC0055 File Access]]
- [[kb/mitre/data-components/DC0063-windows-registry-key-modification|DC0063 Windows Registry Key Modification]]
- [[kb/mitre/data-components/DC0064-command-execution|DC0064 Command Execution]]
- [[kb/mitre/data-components/DC0070-cloud-service-metadata|DC0070 Cloud Service Metadata]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Brining MimiKatz to Unix](https://labs.portcullis.co.uk/download/eu-18-Wadhwa-Brown-Where-2-worlds-collide-Bringing-Mimikatz-et-al-to-UNIX.pdf)
