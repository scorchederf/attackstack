---
title: "Weaken Encryption"
mitre_id: "T1600"
type: "technique"
stix_id: "attack-pattern--1f9012ef-1e10-4e48-915e-e03563435fe8"
created: "2020-10-19T18:47:08.759Z"
modified: "2026-04-16T20:07:53.046Z"
version: "2.0"
domains:
  - "enterprise-attack"
contributors: []
source: "MITRE ATT&CK Enterprise"
source_url: "https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
mitre_url: "https://attack.mitre.org/techniques/T1600"
external_references:
  - source_name: "mitre-attack"
    external_id: "T1600"
    url: "https://attack.mitre.org/techniques/T1600"
  - source_name: "Cisco Synful Knock Evolution"
    url: "https://blogs.cisco.com/security/evolution-of-attacks-on-cisco-ios-devices"
  - source_name: "Cisco Blog Legacy Device Attacks"
    url: "https://community.cisco.com/t5/security-blogs/attackers-continue-to-target-legacy-devices/ba-p/4169954"
generated_by: "attackstack build.py"
tags:
  - "mitre/attack"
  - "mitre/technique"
  - "os/network-devices"
  - "tactic/defense-impairment"
is_subtechnique: false
parent_technique: ""
tactics:
  - "TA0112"
platforms:
  - "Network Devices"
x_mitre_impact_type: []
data_sources: []
data_components:
  - "DC0016"
  - "DC0061"
  - "DC0085"
tools: []
---

Adversaries may compromise a network device’s encryption capability in order to bypass encryption that would otherwise protect data communications.([Cisco Synful Knock Evolution](https://blogs.cisco.com/security/evolution-of-attacks-on-cisco-ios-devices))

Encryption can be used to protect transmitted network traffic to maintain its confidentiality (protect against unauthorized disclosure) and integrity (protect against unauthorized changes). Encryption ciphers are used to convert a plaintext message to ciphertext and can be computationally intensive to decipher without the associated decryption key. Typically, longer keys increase the cost of cryptanalysis, or decryption without the key.

Adversaries can compromise and manipulate devices that perform encryption of network traffic. For example, through behaviors such as [[kb/mitre/techniques/T1601-modify-system-image|Modify System Image]], [[kb/mitre/techniques/T1600.001-reduce-key-space|Reduce Key Space]], and [[kb/mitre/techniques/T1600.002-disable-crypto-hardware|Disable Crypto Hardware]], an adversary can negatively effect and/or eliminate a device’s ability to securely encrypt network traffic. This poses a greater risk of unauthorized disclosure and may help facilitate data manipulation, Credential Access, or Collection efforts.([Cisco Blog Legacy Device Attacks](https://community.cisco.com/t5/security-blogs/attackers-continue-to-target-legacy-devices/ba-p/4169954))

**Tactics:** [[kb/mitre/tactics/TA0112-defense-impairment|TA0112 Defense Impairment]]  
**Technique:** [[kb/mitre/techniques/T1600-weaken-encryption|T1600 Weaken Encryption]]

- [[ws/mitre/techniques/T1600-weaken-encryption-note|Note does not exist, click to create]]

## Tools

None.

## Detection

- [DET0339 Detection Strategy for Weaken Encryption on Network Devices](https://attack.mitre.org/detectionstrategies/DET0339)

## Data Components

- [[kb/mitre/data-components/DC0016-module-load|DC0016 Module Load]]
- [[kb/mitre/data-components/DC0061-file-modification|DC0061 File Modification]]
- [[kb/mitre/data-components/DC0085-network-traffic-content|DC0085 Network Traffic Content]]

## References

- [Cisco Synful Knock Evolution](https://blogs.cisco.com/security/evolution-of-attacks-on-cisco-ios-devices)
- [Cisco Blog Legacy Device Attacks](https://community.cisco.com/t5/security-blogs/attackers-continue-to-target-legacy-devices/ba-p/4169954)
