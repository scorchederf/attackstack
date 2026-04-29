---
title: "Credentials from Password Stores"
mitre_id: "T1555"
type: "technique"
stix_id: "attack-pattern--3fc9b85a-2862-4363-a64d-d692e3ffbee0"
created: "2020-02-11T18:48:28.456Z"
modified: "2025-10-24T17:48:41.974Z"
version: "1.2"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1555"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/iaas"
  - "os/linux"
  - "os/mac"
  - "os/windows"
  - "tactic/credential-access"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0006"
platforms:
  - "IaaS"
  - "Linux"
  - "macOS"
  - "Windows"
data_sources: []
data_components: []
tools:
  - "S0349"
  - "S0002"
  - "S0378"
  - "S0192"
  - "S0262"
---

Adversaries may search for common password storage locations to obtain user credentials.(Citation: F-Secure The Dukes) Passwords are stored in several places on a system, depending on the operating system or application holding the credentials. There are also specific applications and services that store passwords to make them easier for users to manage and maintain, such as password managers and cloud secrets vaults. Once credentials are obtained, they can be used to perform lateral movement and access restricted information.

**Tactics:** [[kb/mitre/tactics/TA0006-credential-access|TA0006 Credential Access]]  
**Technique:** [[kb/mitre/techniques/T1555-credentials-from-password-stores|T1555 Credentials from Password Stores]]

- [[ws/mitre/techniques/T1555-credentials-from-password-stores-note|Note does not exist, click to create]]

## Tools

- [[kb/mitre/tools/lazagne_s0349|LaZagne (S0349)]]
- [[kb/mitre/tools/mimikatz_s0002|Mimikatz (S0002)]]
- [[kb/mitre/tools/poshc2_s0378|PoshC2 (S0378)]]
- [[kb/mitre/tools/pupy_s0192|Pupy (S0192)]]
- [[kb/mitre/tools/quasarrat_s0262|QuasarRAT (S0262)]]

## Detection

No MITRE detection guidance provided.

## Data Components

None.

## References

- [mitre-attack T1555](https://attack.mitre.org/techniques/T1555)
- [F-Secure The Dukes](https://www.f-secure.com/documents/996508/1030745/dukes_whitepaper.pdf)
